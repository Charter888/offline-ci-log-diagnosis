"""Development regressions for reviewed diagnosis and report failures."""

import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.analyser import LogLine, analyse, format_triage_report


def log_lines(*texts):
    return [LogLine(number, text) for number, text in enumerate(texts, 1)]


def traceback(exception):
    return [
        "Traceback (most recent call last):",
        '  File "report.py", line 19, in run',
        "    run_operation()",
        exception,
    ]


def failed_log(command, *output):
    return log_lines(f"$ {command}", *output, "ERROR: Job failed: exit code 1")


def failure_with_cleanup(*cleanup_output):
    test_output = [
        "$ python -m unittest discover -s tests -v",
        *traceback("FileNotFoundError: missing.csv"),
        "FAILED (errors=1)",
    ]
    entries = [
        ("section_start:1:test", "section_start", "test"),
        *((text, "line", "") for text in test_output),
        ("section_end:2:test", "section_end", "test"),
        ("section_start:3:cleanup", "section_start", "cleanup"),
        *((text, "line", "") for text in cleanup_output),
        ("section_end:4:cleanup", "section_end", "cleanup"),
        ("ERROR: Job failed: exit code 1", "line", ""),
    ]
    return [LogLine(number, text, kind, section)
            for number, (text, kind, section) in enumerate(entries, 1)]


class ReviewRegressionTests(unittest.TestCase):
    def test_timeout_next_check_targets_call_site_and_response_without_classifying_cause(self):
        diagnosis = analyse(failed_log(
            "python scripts/poll_health.py",
            *traceback("TimeoutError: response was not received within 2 seconds"),
        ))
        checks = " ".join(diagnosis.next_checks)
        self.assertEqual(diagnosis.category, "unknown")
        self.assertEqual(diagnosis.status, "failure")
        for detail in ["call site", "timeout", "responsiveness"]:
            self.assertIn(detail, checks)

    def test_import_name_next_check_targets_actual_definitions_and_exports(self):
        diagnosis = analyse(failed_log(
            "python -m unittest discover -v",
            *traceback("ImportError: cannot import name 'calculate_fee' from 'billing' (billing.py)"),
            "FAILED (errors=1)",
        ))
        self.assertEqual(diagnosis.category, "import_failure")
        checks = " ".join(diagnosis.next_checks)
        for detail in ["import statement", "definitions", "exports", "circular imports"]:
            self.assertIn(detail, checks)

    def test_sparse_exit_137_requests_termination_records_without_assuming_oom(self):
        diagnosis = analyse(log_lines("Starting checksum verification", "ERROR: Job failed: exit code 137"))
        self.assertEqual(diagnosis.category, "unknown")
        self.assertIsNone(diagnosis.section)
        self.assertIsNone(diagnosis.command)
        checks = " ".join(diagnosis.next_checks)
        for detail in ["termination records", "resource limits", "does not prove", "command echo", "detailed command output"]:
            self.assertIn(detail, checks)

    def test_unknown_requests_command_details_without_assuming_truncation_or_multiple_causes(self):
        diagnosis = analyse(log_lines("Command exited with status 19", "ERROR: Job failed: exit code 19"))
        checks = " ".join(diagnosis.next_checks)
        self.assertIn("detailed command output", checks)
        self.assertNotIn("complete log", checks)
        self.assertNotIn("each independent failure", checks)
        self.assertNotIn("termination records", checks)

    def test_echoed_messages_do_not_trigger_specific_next_checks(self):
        for message in ["TimeoutError: response delayed",
                        "ImportError: cannot import name 'x' from 'y'",
                        "ERROR: Job failed: exit code 137"]:
            with self.subTest(message=message):
                # The echoed job-status text itself can make the existing
                # classifier conservative; it must not create a 137-specific fix.
                diagnosis = analyse(log_lines(
                    f'$ echo "{message}"', message,
                    "ERROR: Job failed: exit code 19",
                ))
                checks = " ".join(diagnosis.next_checks)
                self.assertNotIn("responsiveness", checks)
                self.assertNotIn("definitions", checks)
                self.assertNotIn("termination records", checks)

    def test_stale_or_conflicting_timeout_does_not_drive_next_check(self):
        for output in [["$ python final_check.py", "Command exited with status 9"],
                       ["FATAL: independent filesystem fault"]]:
            with self.subTest(output=output):
                diagnosis = analyse(failed_log(
                    "python preliminary_probe.py",
                    *traceback("TimeoutError: preliminary response delayed"),
                    *output,
                ))
                self.assertEqual(diagnosis.category, "unknown")
                self.assertNotIn("responsiveness", " ".join(diagnosis.next_checks))

    def test_pip_import_name_error_keeps_installation_next_checks(self):
        diagnosis = analyse(failed_log(
            "python -m pip install .",
            *traceback("ImportError: cannot import name 'builder' from 'backend'"),
            "error: subprocess-exited-with-error",
        ))
        self.assertEqual(diagnosis.category, "dependency_installation")
        self.assertNotIn("exports", " ".join(diagnosis.next_checks))

    def test_incomplete_exception_chain_does_not_select_an_earlier_timeout(self):
        diagnosis = analyse(failed_log(
            "python probe.py",
            *traceback("TimeoutError: initial response delayed"),
            "The above exception was the direct cause of the following exception:",
            "Traceback (most recent call last):",
            '  File "wrapper.py", line 8, in main',
            "    check_response()",
        ))
        self.assertEqual(diagnosis.category, "unknown")
        self.assertNotIn("responsiveness", " ".join(diagnosis.next_checks))

    def test_failure_evidence_includes_unittest_header_and_count(self):
        diagnosis = analyse(failed_log(
            "python -m unittest discover -v",
            "FAIL: test_balance (tests.test_account.AccountTests)",
            *traceback("AssertionError: 42 != 43"),
            "Ran 3 tests in 0.014s",
            "FAILED (failures=1)",
        ))
        evidence = [line.text for line in diagnosis.evidence]
        self.assertIn("FAIL: test_balance (tests.test_account.AccountTests)", evidence)
        self.assertIn("Ran 3 tests in 0.014s", evidence)
        self.assertEqual(diagnosis.category, "test_assertion")

    def test_success_evidence_covers_tests_without_copying_progress_noise(self):
        diagnosis = analyse(log_lines(
            "$ python -m unittest discover -v",
            "INFO: warmup completed",
            "test_fee (tests.test_account.AccountTests) ... ok",
            "test_credit (tests.test_account.AccountTests) ... ok",
            "Ran 2 tests in 0.003s",
            "OK",
            "Job succeeded",
        ))
        evidence = [line.text for line in diagnosis.evidence]
        for text in ["test_fee (tests.test_account.AccountTests) ... ok",
                     "test_credit (tests.test_account.AccountTests) ... ok",
                     "Ran 2 tests in 0.003s"]:
            self.assertIn(text, evidence)
        self.assertNotIn("INFO: warmup completed", evidence)
        self.assertEqual(diagnosis.category, "success")

    def test_pip_source_evidence_stays_in_failing_command(self):
        diagnosis = analyse(log_lines(
            "$ python -m pip install initial",
            "Looking in links: ./unrelated-cache",
            "$ python -m pip install final",
            "Looking in indexes: https://packages.example.invalid/simple",
            "Looking in links: ./offline-cache",
            "ERROR: No matching distribution found for final",
            "ERROR: Job failed: exit code 1",
        ))
        evidence = [line.text for line in diagnosis.evidence]
        self.assertIn("Looking in indexes: https://packages.example.invalid/simple", evidence)
        self.assertIn("Looking in links: ./offline-cache", evidence)
        self.assertNotIn("Looking in links: ./unrelated-cache", evidence)
        self.assertEqual(diagnosis.category, "dependency_installation")

    def test_echoed_test_or_pip_metadata_is_not_supporting_evidence(self):
        diagnosis = analyse(log_lines(
            '$ echo "Ran 99 tests in 0.001s"',
            "Ran 99 tests in 0.001s",
            '$ echo "Looking in links: ./irrelevant"',
            "Looking in links: ./irrelevant",
            "Job succeeded",
        ))
        evidence = [line.text for line in diagnosis.evidence]
        self.assertNotIn("Ran 99 tests in 0.001s", evidence)
        self.assertNotIn("Looking in links: ./irrelevant", evidence)

    def test_sparse_unknown_retains_provenance_and_recent_activity_without_guessing_stage(self):
        entries = [
            ("LOG_ORIGIN=local_reproduction", "line", ""),
            ("Section markers are simulated; process status is captured locally.", "line", ""),
            ("section_start:1:verify", "section_start", "verify"),
            ("Starting archive checksum scan", "line", ""),
            ("section_end:2:verify", "section_end", "verify"),
            ("section_start:3:cleanup", "section_start", "cleanup"),
            ("Workspace removed", "line", ""),
            ("section_end:4:cleanup", "section_end", "cleanup"),
            ("ERROR: Job failed: exit code 137", "line", ""),
        ]
        log = [LogLine(i, text, kind, section)
               for i, (text, kind, section) in enumerate(entries, 1)]
        diagnosis = analyse(log)
        for index in [0, 1, 2, 3]:
            self.assertIn(log[index], diagnosis.evidence)
        self.assertEqual(diagnosis.category, "unknown")
        self.assertIsNone(diagnosis.section)
        self.assertIsNone(diagnosis.command)
        numbers = [line.number for line in diagnosis.evidence]
        self.assertEqual(numbers, sorted(set(numbers)))

    def test_failure_stage_evidence_does_not_include_unrelated_cleanup(self):
        log = failure_with_cleanup("Workspace removed")
        diagnosis = analyse(log)
        self.assertIn(log[0], diagnosis.evidence)
        self.assertNotIn(next(line for line in log if line.section == "cleanup"
                              and line.kind == "section_start"), diagnosis.evidence)

    def test_same_named_sections_do_not_share_test_evidence(self):
        entries = [
            ("section_start:1:verify", "section_start", "verify"),
            ("$ python -m unittest discover -v", "line", ""),
            ("test_old (tests.test_old.OldTests) ... ok", "line", ""),
            ("Ran 1 test in 0.001s", "line", ""),
            ("OK", "line", ""),
            ("section_end:2:verify", "section_end", "verify"),
            ("section_start:3:verify", "section_start", "verify"),
            ("$ python -m unittest discover -v", "line", ""),
            *((text, "line", "") for text in traceback("AssertionError: 3 != 4")),
            ("Ran 1 test in 0.002s", "line", ""),
            ("FAILED (failures=1)", "line", ""),
            ("section_end:4:verify", "section_end", "verify"),
            ("ERROR: Job failed: exit code 1", "line", ""),
        ]
        log = [LogLine(i, text, kind, section)
               for i, (text, kind, section) in enumerate(entries, 1)]
        diagnosis = analyse(log)
        self.assertNotIn(log[0], diagnosis.evidence)
        self.assertNotIn(log[2], diagnosis.evidence)
        self.assertIn(log[6], diagnosis.evidence)
        self.assertIn(next(line for line in log if line.text == "Ran 1 test in 0.002s"),
                      diagnosis.evidence)
        self.assertEqual(diagnosis.category, "test_assertion")

    def test_echoed_pip_error_is_not_a_failure(self):
        diagnosis = analyse(log_lines(
            '$ echo "ERROR: No matching distribution found for example"',
            "ERROR: No matching distribution found for example",
            "Job succeeded",
        ))
        self.assertEqual(diagnosis.status, "success")
        self.assertEqual(diagnosis.category, "success")
        self.assertEqual(diagnosis.limitations, [])

    def test_compound_echo_command_does_not_hide_a_pip_error(self):
        diagnosis = analyse(failed_log(
            'echo "Preparing"; python -m pip install example',
            "ERROR: No matching distribution found for example",
        ))
        self.assertEqual(diagnosis.status, "failure")
        self.assertEqual(diagnosis.category, "dependency_installation")

    def test_attached_shell_operators_do_not_establish_pip_failure(self):
        for installer in ["pip install package", "python -m pip install package"]:
            for operator in [";", "&&", "||", "|", "&"]:
                with self.subTest(installer=installer, operator=operator):
                    command = f"{installer}{operator} python -m unittest discover -s tests -v"
                    diagnosis = analyse(failed_log(
                        command,
                        *traceback("FileNotFoundError: missing.csv"),
                    ))
                    self.assertEqual(diagnosis.category, "file_or_configuration")
                    self.assertEqual(diagnosis.command, command)

    def test_quoted_shell_characters_remain_pip_arguments(self):
        for requirement in [
            "'package[extra]; python_version<\"3.13\"'",
            "\"package; python_version<'3.13'\"",
            "'package&literal'",
        ]:
            with self.subTest(requirement=requirement):
                diagnosis = analyse(failed_log(
                    f"python -m pip install {requirement}",
                    *traceback("ModuleNotFoundError: No module named 'build_backend'"),
                ))
                self.assertEqual(diagnosis.category, "dependency_installation")

    def test_independent_error_after_traceback_remains_a_conflicting_signal(self):
        for error in [
            "ERROR: database connection failed",
            "ConnectionError: database connection failed",
            "FileNotFoundError: second.csv",
        ]:
            for separator in [[], [""]]:
                with self.subTest(error=error, separator=separator):
                    diagnosis = analyse(failed_log(
                        "python -m unittest discover -s tests -v",
                        *traceback("FileNotFoundError: missing.csv"),
                        *separator,
                        error,
                    ))
                    self.assertEqual(diagnosis.category, "unknown")
                    evidence = [line.text for line in diagnosis.evidence]
                    self.assertIn("FileNotFoundError: missing.csv", evidence)
                    self.assertIn(error, evidence)
                    self.assertTrue(diagnosis.limitations)

    def test_incomplete_second_chained_traceback_is_unknown(self):
        for command in ["python -m unittest discover -s tests -v", "python -m pip install package"]:
            for chain in [
                "During handling of the above exception, another exception occurred:",
                "The above exception was the direct cause of the following exception:",
            ]:
                with self.subTest(command=command, chain=chain):
                    diagnosis = analyse(failed_log(
                        command,
                        *traceback("FileNotFoundError: missing.csv"),
                        "",
                        chain,
                        "",
                        "Traceback (most recent call last):",
                        '  File "wrapper.py", line 8, in main',
                        "    run_operation()",
                    ))
                    self.assertEqual(diagnosis.category, "unknown")
                    self.assertRegex(" ".join(diagnosis.limitations).lower(), r"incomplete|truncat")
                    self.assertIn(chain, [line.text for line in diagnosis.evidence])

    def test_unfinished_exception_chain_link_is_unknown(self):
        diagnosis = analyse(failed_log(
            "python -m unittest discover -s tests -v",
            *traceback("FileNotFoundError: missing.csv"),
            "",
            "During handling of the above exception, another exception occurred:",
        ))
        self.assertEqual(diagnosis.category, "unknown")
        self.assertRegex(" ".join(diagnosis.limitations).lower(), r"incomplete|truncat")

    def test_earlier_failure_does_not_establish_unfinished_later_outcome(self):
        diagnosis = analyse(log_lines(
            "$ python -m unittest discover -s tests -v",
            *traceback("FileNotFoundError: missing.csv"),
            "ERROR: Job failed: exit code 1",
            "$ python next_check.py",
            "INFO: next check started",
        ))
        self.assertEqual(diagnosis.status, "unknown")
        self.assertEqual(diagnosis.category, "unknown")
        self.assertIn("Outcome: unknown\n", format_triage_report(diagnosis, "neutral.log"))

    def test_failure_at_end_still_establishes_failed_outcome(self):
        diagnosis = analyse(failed_log(
            "python -m unittest discover -s tests -v",
            *traceback("FileNotFoundError: missing.csv"),
        ))
        self.assertEqual(diagnosis.status, "failure")
        self.assertEqual(diagnosis.category, "file_or_configuration")
        self.assertIn("Outcome: failed\n", format_triage_report(diagnosis, "neutral.log"))

    def test_later_command_failure_does_not_borrow_an_earlier_error(self):
        lines = log_lines(
            "$ python optional_check.py || true",
            *traceback("FileNotFoundError: optional.csv"),
            "$ python final_check.py",
            "ERROR: Job failed: exit code 7",
        )
        diagnosis = analyse(lines)
        self.assertEqual(diagnosis.status, "failure")
        self.assertEqual(diagnosis.category, "unknown")
        self.assertIsNone(diagnosis.command)
        evidence = [line.text for line in diagnosis.evidence]
        self.assertIn("$ python optional_check.py || true", evidence)
        self.assertIn("$ python final_check.py", evidence)


    def test_confirmed_successful_cleanup_preserves_failure_context(self):
        for status in ["Command exited with status 0", "Command exited with status 0."]:
            with self.subTest(status=status):
                lines = failure_with_cleanup(
                    "$ python cleanup.py", "Cleanup completed.", status,
                )
                diagnosis = analyse(lines)
                self.assertEqual(diagnosis.status, "failure")
                self.assertEqual(diagnosis.category, "file_or_configuration")
                self.assertEqual(diagnosis.section, "test")
                self.assertEqual(diagnosis.command, "python -m unittest discover -s tests -v")
                self.assertEqual(diagnosis.limitations, [])
                for line in lines:
                    if line.text in {"$ python cleanup.py", status}:
                        self.assertIn(line, diagnosis.evidence)

    def test_cleanup_completion_text_does_not_establish_success(self):
        for output in [
            ["$ python cleanup.py", "Cleanup completed."],
            ['$ echo "Command exited with status 0."', "Command exited with status 0."],
        ]:
            with self.subTest(output=output):
                diagnosis = analyse(failure_with_cleanup(*output))
                self.assertEqual(diagnosis.status, "failure")
                self.assertEqual(diagnosis.category, "unknown")
                self.assertIsNone(diagnosis.section)
                self.assertIsNone(diagnosis.command)

    def test_zero_status_requires_a_simple_cleanup_command(self):
        cases = [
            ('echo "Command exited with status 0."; bash -c \'exit 7\'', "unknown"),
            ('echo "Command exited with status 0." && bash -c \'exit 7\'', "unknown"),
            ('python cleanup.py --label "ready; done"', "file_or_configuration"),
        ]
        for command, category in cases:
            with self.subTest(command=command):
                diagnosis = analyse(failure_with_cleanup(
                    f"$ {command}", "Command exited with status 0.",
                ))
                self.assertEqual(diagnosis.status, "failure")
                self.assertEqual(diagnosis.category, category)
                self.assertEqual(diagnosis.section, "test" if category != "unknown" else None)
                self.assertEqual(diagnosis.command,
                                 "python -m unittest discover -s tests -v" if category != "unknown" else None)

    def test_failed_or_conflicting_cleanup_statuses_remain_unknown(self):
        for statuses in [
            ["Command exited with status 7."],
            ["Command exited with status 0.", "Command exited with status 7."],
            ["Command exited with status 7.", "Command exited with status 0."],
        ]:
            with self.subTest(statuses=statuses):
                diagnosis = analyse(failure_with_cleanup("$ python cleanup.py", *statuses))
                self.assertEqual(diagnosis.status, "failure")
                self.assertEqual(diagnosis.category, "unknown")
                self.assertIsNone(diagnosis.command)

    def test_success_for_one_later_command_does_not_cover_another(self):
        for output in [
            ["$ python cleanup.py", "Command exited with status 0.", "$ python final_check.py"],
            ["$ python final_check.py", "$ python cleanup.py", "Command exited with status 0."],
        ]:
            with self.subTest(output=output):
                diagnosis = analyse(failure_with_cleanup(*output))
                self.assertEqual(diagnosis.status, "failure")
                self.assertEqual(diagnosis.category, "unknown")
                self.assertIsNone(diagnosis.command)

    def test_status_from_another_section_does_not_confirm_cleanup(self):
        lines = failure_with_cleanup("$ python cleanup.py", "Cleanup completed.")
        lines = lines[:-1] + [
            LogLine(0, "section_start:5:other", "section_start", "other"),
            LogLine(0, "Command exited with status 0."),
            LogLine(0, "section_end:6:other", "section_end", "other"),
            lines[-1],
        ]
        lines = [LogLine(number, line.text, line.kind, line.section)
                 for number, line in enumerate(lines, 1)]
        diagnosis = analyse(lines)
        self.assertEqual(diagnosis.category, "unknown")
        self.assertIsNone(diagnosis.command)

    def test_zero_exit_does_not_hide_an_independent_cleanup_error(self):
        diagnosis = analyse(failure_with_cleanup(
            "$ python cleanup.py",
            "ConnectionError: cleanup service unavailable",
            "Command exited with status 0.",
        ))
        self.assertEqual(diagnosis.category, "unknown")
        self.assertIn("ConnectionError: cleanup service unavailable",
                      [line.text for line in diagnosis.evidence])


def bash_executable():
    if os.name == "nt":
        git_bash = Path("C:/Program Files/Git/bin/bash.exe")
        if git_bash.is_file():
            return str(git_bash)
    return shutil.which("bash")


BASH = bash_executable()


@unittest.skipUnless(BASH and sys.version_info[:2] == (3, 12), "The public Bash entry points require Python 3.12")
class ReviewCliRegressionTests(unittest.TestCase):
    def test_targeted_next_checks_through_both_public_entry_points(self):
        cases = [
            (failed_log("python poll_health.py", *traceback("TimeoutError: response delayed")),
             "unknown", "responsiveness"),
            (failed_log("python -m unittest discover -v",
                        *traceback("ImportError: cannot import name 'calculate_fee' from 'billing'"),
                        "FAILED (errors=1)"), "import_failure", "exports"),
            (log_lines("Starting checksum verification", "ERROR: Job failed: exit code 137"),
             "unknown", "termination records"),
        ]
        environment = os.environ.copy()
        environment["TRIAGE_PYTHON"] = sys.executable
        with tempfile.TemporaryDirectory(prefix="next check regression ") as directory:
            path = Path(directory) / "neutral input.log"
            for lines, category, expected in cases:
                raw = ("\n".join(line.text for line in lines) + "\n").encode("utf-8")
                path.write_bytes(raw)
                for entry in ["triage", "analyse"]:
                    with self.subTest(category=category, expected=expected, entry=entry):
                        process = subprocess.run(
                            [BASH, str(ROOT / "scripts" / f"{entry}.sh"), str(path)],
                            cwd=directory, env=environment, capture_output=True, timeout=30,
                        )
                        report = process.stdout.decode("utf-8")
                        self.assertEqual(process.returncode, 0 if entry == "triage" else 1,
                                         report + process.stderr.decode("utf-8"))
                        self.assertIn(f"Category: {category}", report)
                        self.assertIn(expected, report)
                        self.assertEqual(path.read_bytes(), raw)

    def test_cleanup_outcomes_through_both_public_entry_points(self):
        cases = [
            ("confirmed cleanup", ["$ python cleanup.py", "Cleanup completed.",
                                   "Command exited with status 0."], "file_or_configuration"),
            ("compound echoed zero", ['$ echo "Command exited with status 0."; bash -c \'exit 7\'',
                                      "Command exited with status 0."], "unknown"),
            ("conditional echoed zero", ['$ echo "Command exited with status 0." && bash -c \'exit 7\'',
                                         "Command exited with status 0."], "unknown"),
            ("quoted punctuation", ['$ python cleanup.py --label "ready; done"',
                                    "Command exited with status 0."], "file_or_configuration"),
            ("unconfirmed cleanup", ["$ python cleanup.py", "Cleanup completed."], "unknown"),
            ("failed cleanup", ["$ python cleanup.py", "Command exited with status 7."], "unknown"),
            ("conflicting cleanup statuses", ["$ python cleanup.py", "Command exited with status 7.",
                                              "Command exited with status 0."], "unknown"),
            ("another unresolved command", ["$ python cleanup.py", "Command exited with status 0.",
                                            "$ python final_check.py"], "unknown"),
        ]
        environment = os.environ.copy()
        environment["TRIAGE_PYTHON"] = sys.executable
        with tempfile.TemporaryDirectory(prefix="cleanup regression ") as directory:
            path = Path(directory) / "neutral input.log"
            for name, output, category in cases:
                raw = ("\n".join(line.text for line in failure_with_cleanup(*output)) + "\n").encode("utf-8")
                path.write_bytes(raw)
                for entry in ["triage", "analyse"]:
                    with self.subTest(case=name, entry=entry):
                        process = subprocess.run(
                            [BASH, str(ROOT / "scripts" / f"{entry}.sh"), str(path)],
                            cwd=directory, env=environment, capture_output=True, timeout=30,
                        )
                        report = process.stdout.decode("utf-8")
                        self.assertEqual(process.returncode, 0 if entry == "triage" else 1,
                                         report + process.stderr.decode("utf-8"))
                        self.assertIn(f"Category: {category}", report)
                        if entry == "triage":
                            self.assertIn("Outcome: failed\n", report)
                            stage_label, unknown = "Stage", "unknown"
                        else:
                            self.assertIn("Status: failure\n", report)
                            stage_label, unknown = "Section", "not established"
                        expected_stage = "test" if category == "file_or_configuration" else unknown
                        expected_command = ("python -m unittest discover -s tests -v"
                                            if category == "file_or_configuration" else unknown)
                        self.assertIn(f"{stage_label}: {expected_stage}\n", report)
                        self.assertIn(f"Command: {expected_command}\n", report)
                        self.assertEqual(path.read_bytes(), raw)

    def test_review_findings_through_both_public_entry_points(self):
        cases = [
            (
                "echoed pip error",
                log_lines(
                    '$ echo "ERROR: No matching distribution found for example"',
                    "ERROR: No matching distribution found for example",
                    "Job succeeded",
                ),
                "success",
                "success",
            ),
            (
                "later command failure",
                log_lines(
                    "$ python optional_check.py || true",
                    *traceback("FileNotFoundError: optional.csv"),
                    "$ python final_check.py",
                    "Command exited with status 7 without diagnostic details.",
                    "ERROR: Job failed: exit code 7",
                ),
                "unknown",
                "failed",
            ),
            (
                "compound command",
                failed_log(
                    "pip install package; python -m unittest discover -s tests -v",
                    *traceback("FileNotFoundError: missing.csv"),
                ),
                "file_or_configuration",
                "failed",
            ),
            (
                "independent error",
                failed_log(
                    "python -m unittest discover -s tests -v",
                    *traceback("FileNotFoundError: missing.csv"),
                    "ERROR: database connection failed",
                ),
                "unknown",
                "failed",
            ),
            (
                "incomplete chain",
                failed_log(
                    "python -m unittest discover -s tests -v",
                    *traceback("FileNotFoundError: missing.csv"),
                    "",
                    "The above exception was the direct cause of the following exception:",
                    "",
                    "Traceback (most recent call last):",
                    '  File "wrapper.py", line 8, in main',
                    "    run_operation()",
                ),
                "unknown",
                "failed",
            ),
            (
                "unfinished later operation",
                log_lines(
                    "$ python -m unittest discover -s tests -v",
                    *traceback("FileNotFoundError: missing.csv"),
                    "ERROR: Job failed: exit code 1",
                    "$ python next_check.py",
                    "INFO: next check started",
                ),
                "unknown",
                "unknown",
            ),
        ]
        environment = os.environ.copy()
        environment["TRIAGE_PYTHON"] = sys.executable
        with tempfile.TemporaryDirectory(prefix="review regression ") as directory:
            path = Path(directory) / "neutral input.log"
            for name, lines, category, outcome in cases:
                raw = ("\n".join(line.text for line in lines) + "\n").encode("utf-8")
                path.write_bytes(raw)
                for entry in ["triage", "analyse"]:
                    with self.subTest(case=name, entry=entry):
                        process = subprocess.run(
                            [BASH, str(ROOT / "scripts" / f"{entry}.sh"), str(path)],
                            cwd=directory,
                            env=environment,
                            capture_output=True,
                            timeout=30,
                        )
                        output = process.stdout.decode("utf-8")
                        expected_exit = 0 if entry == "triage" or outcome == "success" else 1
                        self.assertEqual(process.returncode, expected_exit,
                                         output + process.stderr.decode("utf-8"))
                        self.assertIn(f"Category: {category}", output)
                        if entry == "triage":
                            self.assertIn(f"Outcome: {outcome}\n", output)
                        else:
                            status = "failure" if outcome == "failed" else outcome
                            self.assertIn(f"Status: {status}\n", output)
                        self.assertEqual(path.read_bytes(), raw)


if __name__ == "__main__":
    unittest.main()
