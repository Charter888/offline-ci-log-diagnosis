"""Development regression tests, not a held-out evaluation or user study."""

import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.analyser import LogLine, analyse, format_report, format_triage_report


def bash_executable():
    if os.name == "nt":
        git_bash = Path("C:/Program Files/Git/bin/bash.exe")
        if git_bash.is_file():
            return str(git_bash)
    return shutil.which("bash")


BASH = bash_executable()


def records(*texts, section="test"):
    """Give a small development log an explicit section and terminal status."""
    values = [LogLine(1, f"section_start:1:{section}", "section_start", section)]
    values.extend(LogLine(i, text) for i, text in enumerate(texts, 2))
    values.append(LogLine(len(values) + 1, f"section_end:2:{section}", "section_end", section))
    values.append(LogLine(len(values) + 1, "ERROR: Job failed: exit code 1"))
    return values


def traceback(exception):
    return [
        "Traceback (most recent call last):",
        '  File "report.py", line 19, in run',
        "    run_operation()",
        exception,
    ]


def normalise(path):
    process = subprocess.run(
        [BASH, str(ROOT / "scripts/normalise_log.sh"), str(path)],
        capture_output=True,
        timeout=30,
    )
    if process.returncode:
        raise AssertionError(process.stderr.decode("utf-8", errors="replace"))
    result = []
    for line in process.stdout.decode("utf-8").split("\n"):
        if not line:
            continue
        number, kind, section, text = line.split("\t", 3)
        result.append(LogLine(int(number), text, kind, section))
    return result


class AnalyserTests(unittest.TestCase):
    def test_four_supported_categories(self):
        examples = [
            (
                "dependency_installation",
                records("$ python -m pip install package", "ERROR: No matching distribution found for package", section="install"),
            ),
            (
                "import_failure",
                records("$ python -m unittest discover -s tests -v", *traceback("ModuleNotFoundError: No module named 'report_format'"), "FAILED (errors=1)"),
            ),
            (
                "test_assertion",
                records("$ python -m unittest discover -s tests -v", *traceback("AssertionError: '13.00' != '99.00'"), "FAILED (failures=1)"),
            ),
            (
                "file_or_configuration",
                records("$ python -m unittest discover -s tests -v", *traceback("FileNotFoundError: [Errno 2] No such file or directory: 'items.csv'"), "FAILED (errors=1)"),
            ),
        ]
        for expected, log in examples:
            with self.subTest(category=expected):
                diagnosis = analyse(log)
                self.assertEqual(diagnosis.category, expected)
                self.assertEqual(diagnosis.status, "failure")
                self.assertIn("python", diagnosis.command)
                self.assertEqual(diagnosis.section, "install" if expected == "dependency_installation" else "test")
                self.assertTrue(diagnosis.next_checks)
                self.assertTrue(diagnosis.evidence)

    def test_import_error_in_pip_build_uses_install_context(self):
        diagnosis = analyse(records(
            "$ python -m pip install .",
            "Getting requirements to build wheel ... error",
            *traceback("ModuleNotFoundError: No module named 'build_helper'"),
            "error: subprocess-exited-with-error",
            section="install",
        ))
        self.assertEqual(diagnosis.category, "dependency_installation")

    def test_echoed_pip_text_does_not_establish_install_command(self):
        diagnosis = analyse(records(
            '$ echo "python -m pip install package"',
            *traceback("ModuleNotFoundError: No module named 'report_format'"),
        ))
        self.assertEqual(diagnosis.category, "import_failure")

    def test_quoted_python_executable_path_supports_pip_build_context(self):
        diagnosis = analyse(records(
            '$ "/opt/Build Tools/python3.12" -m pip install .',
            *traceback("ModuleNotFoundError: No module named 'build_helper'"),
            "error: subprocess-exited-with-error",
            section="install",
        ))
        self.assertEqual(diagnosis.category, "dependency_installation")

    def test_quoted_python_exe_path_supports_unittest_assertion_context(self):
        diagnosis = analyse(records(
            '$ "C:/Program Files/Python312/python.exe" -m unittest discover -s tests -v',
            *traceback("AssertionError: 13 != 99"),
            section="verify",
        ))
        self.assertEqual(diagnosis.category, "test_assertion")

    def test_unittest_import_wrapper_and_traceback_are_one_failure(self):
        log = records(
            "$ python -m unittest discover -s tests -v",
            "ERROR: test_report (unittest.loader._FailedTest.test_report)",
            "ImportError: Failed to import test module: test_report",
            *traceback("ModuleNotFoundError: No module named 'report_format'"),
            "FAILED (errors=1)",
        )
        diagnosis = analyse(log)
        self.assertEqual(diagnosis.category, "import_failure")
        evidence = "\n".join(line.text for line in diagnosis.evidence)
        self.assertIn("Traceback (most recent call last):", evidence)
        self.assertIn('File "report.py"', evidence)
        self.assertIn("    run_operation()", evidence)
        self.assertIn("ModuleNotFoundError", evidence)
        numbers = [line.number for line in diagnosis.evidence]
        self.assertEqual(numbers, sorted(set(numbers)))

    def test_informational_error_keyword_is_not_failure(self):
        diagnosis = analyse([
            LogLine(1, "INFO: ERROR is a searchable word; this line does not indicate a failure."),
            LogLine(2, "$ python -m unittest discover -s tests -v"),
            LogLine(3, "Ran 1 test in 0.001s"),
            LogLine(4, "OK"),
            LogLine(5, "Job succeeded"),
        ])
        self.assertEqual(diagnosis.category, "success")
        self.assertEqual(diagnosis.status, "success")

    def test_repeated_failure_summaries_do_not_add_causes(self):
        diagnosis = analyse(records(
            "$ python -m unittest discover -s tests -v",
            *traceback("AssertionError: 13 != 99"),
            "FAILED (failures=1)",
            "FAILED (failures=1)",
        ))
        self.assertEqual(diagnosis.category, "test_assertion")

    def test_success_status_conflicting_with_error_evidence_is_unknown(self):
        log = records("$ python -m unittest discover -s tests -v", *traceback("AssertionError: 13 != 99"))
        log[-1] = LogLine(log[-1].number, "Job succeeded")
        diagnosis = analyse(log)
        self.assertEqual(diagnosis.category, "unknown")
        self.assertNotEqual(diagnosis.status, "success")
        self.assertTrue(diagnosis.limitations)
        self.assertTrue(any("AssertionError" in line.text for line in diagnosis.evidence))

    def test_unsupported_exception_is_unknown_even_in_test_section(self):
        diagnosis = analyse(records(
            "$ python -m unittest discover -s tests -v",
            *traceback("ValueError: unsupported data conversion"),
            "FAILED (errors=1)",
        ))
        self.assertEqual(diagnosis.category, "unknown")
        self.assertEqual(diagnosis.status, "failure")
        self.assertTrue(diagnosis.limitations)
        self.assertTrue(any("ValueError" in line.text for line in diagnosis.evidence))

    def test_assertion_in_test_named_section_requires_unittest_evidence(self):
        diagnosis = analyse(records(
            "$ python report.py",
            *traceback("AssertionError: internal application invariant"),
            section="test",
        ))
        self.assertEqual(diagnosis.category, "unknown")
        self.assertTrue(diagnosis.limitations)

    def test_unittest_failure_evidence_supports_script_invocation(self):
        diagnosis = analyse(records(
            "$ python tests/test_report.py",
            "FAIL: test_total (__main__.ReportTests.test_total)",
            *traceback("AssertionError: 13 != 99"),
            "Ran 1 test in 0.001s",
            "FAILED (failures=1)",
            section="verify",
        ))
        self.assertEqual(diagnosis.category, "test_assertion")
        self.assertEqual(diagnosis.section, "verify")

    def test_same_category_independent_tracebacks_need_no_summary_to_be_ambiguous(self):
        diagnosis = analyse(records(
            "$ python -m unittest discover -s tests -v",
            *traceback("FileNotFoundError: first.csv"),
            "",
            *traceback("FileNotFoundError: second.csv"),
        ))
        self.assertEqual(diagnosis.category, "unknown")
        self.assertTrue(diagnosis.limitations)
        evidence = "\n".join(line.text for line in diagnosis.evidence)
        self.assertIn("first.csv", evidence)
        self.assertIn("second.csv", evidence)

    def test_chained_exceptions_form_one_primary_failure(self):
        for chain_link in [
            "During handling of the above exception, another exception occurred:",
            "The above exception was the direct cause of the following exception:",
        ]:
            with self.subTest(chain_link=chain_link):
                diagnosis = analyse(records(
                    "$ python -m unittest discover -s tests -v",
                    *traceback("ModuleNotFoundError: No module named 'inner_helper'"),
                    "",
                    chain_link,
                    "",
                    *traceback("ImportError: application module could not be imported"),
                    "FAILED (errors=1)",
                ))
                self.assertEqual(diagnosis.category, "import_failure")
                evidence = "\n".join(line.text for line in diagnosis.evidence)
                self.assertIn("inner_helper", evidence)
                self.assertIn("application module could not be imported", evidence)
                self.assertIn(chain_link, evidence)

    def test_multiline_traceback_and_repeated_import_wrapper_are_grouped(self):
        wrapper = "ImportError: Failed to import test module: test_report"
        diagnosis = analyse(records(
            "$ python -m unittest discover -s tests -v",
            wrapper,
            wrapper,
            "Traceback (most recent call last):",
            '  File "report.py", line 19, in run',
            "    result = call(",
            "        input_path,",
            "        configuration,",
            "    )",
            "    ^",
            "ModuleNotFoundError: No module named 'report_format'",
            "FAILED (errors=1)",
        ))
        self.assertEqual(diagnosis.category, "import_failure")
        evidence = "\n".join(line.text for line in diagnosis.evidence)
        for text in ["        input_path,", "        configuration,", "    )", "    ^", "ModuleNotFoundError"]:
            self.assertIn(text, evidence)
        numbers = [line.number for line in diagnosis.evidence]
        self.assertEqual(numbers, sorted(set(numbers)))

    def test_success_before_later_command_output_is_not_final_job_status(self):
        diagnosis = analyse([
            LogLine(1, "Job succeeded"),
            LogLine(2, "$ python report.py"),
            LogLine(3, "Started another operation; result not captured"),
        ])
        self.assertEqual(diagnosis.category, "unknown")
        self.assertNotEqual(diagnosis.status, "success")
        self.assertTrue(diagnosis.limitations)

    def test_indented_pip_subprocess_traceback_uses_install_context(self):
        diagnosis = analyse(records(
            "$ python -m pip install .",
            "  Traceback (most recent call last):",
            '    File "build_backend.py", line 19, in build',
            "      import build_helper",
            "  ModuleNotFoundError: No module named 'build_helper'",
            "  error: subprocess-exited-with-error",
            section="install",
        ))
        self.assertEqual(diagnosis.category, "dependency_installation")
        evidence = "\n".join(line.text for line in diagnosis.evidence)
        self.assertIn("  ModuleNotFoundError: No module named 'build_helper'", evidence)
        self.assertIn("  error: subprocess-exited-with-error", evidence)

    def test_unsupported_generic_error_prevents_forced_assertion_diagnosis(self):
        diagnosis = analyse(records(
            "$ python -m unittest discover -s tests -v",
            "ERROR: database connection failed",
            *traceback("AssertionError: 13 != 99"),
            "FAILED (failures=1)",
        ))
        self.assertEqual(diagnosis.category, "unknown")
        self.assertTrue(diagnosis.limitations)
        self.assertTrue(any(line.text == "ERROR: database connection failed" for line in diagnosis.evidence))

    def test_assertion_diff_plus_line_is_evidence_and_not_a_command(self):
        diagnosis = analyse(records(
            "$ python -m unittest discover -s tests -v",
            *traceback("AssertionError: {'total': '13.00'} != {'total': '99.00'}"),
            "- {'total': '13.00'}",
            "+ {'total': '99.00'}",
            "FAILED (failures=1)",
        ))
        self.assertEqual(diagnosis.category, "test_assertion")
        self.assertEqual(diagnosis.command, "python -m unittest discover -s tests -v")
        self.assertTrue(any(line.text == "+ {'total': '99.00'}" for line in diagnosis.evidence))

    def test_second_command_summary_does_not_borrow_first_command_cause(self):
        diagnosis = analyse(records(
            "$ python -m unittest tests.test_input -v",
            *traceback("FileNotFoundError: missing.csv"),
            "FAILED (errors=1)",
            "$ python -m unittest tests.test_other -v",
            "Ran 1 test in 0.001s",
            "FAILED (errors=1)",
        ))
        self.assertEqual(diagnosis.category, "unknown")
        self.assertTrue(diagnosis.limitations)

    def test_conflicting_independent_failure_signals_are_unknown(self):
        for other in ["ModuleNotFoundError: No module named 'other'", "FileNotFoundError: [Errno 2] No such file: 'second.csv'"]:
            with self.subTest(other=other):
                diagnosis = analyse(records(
                    "$ python -m unittest discover -s tests -v",
                    *traceback("FileNotFoundError: [Errno 2] No such file: 'first.csv'"),
                    "",
                    *traceback(other),
                    "FAILED (errors=2)",
                ))
                self.assertEqual(diagnosis.category, "unknown")
                self.assertTrue(diagnosis.limitations)

    def test_generic_failure_does_not_invent_cause(self):
        diagnosis = analyse(records("Command exited with status 7 without diagnostic details."))
        self.assertEqual(diagnosis.category, "unknown")
        self.assertTrue(diagnosis.next_checks)

    def test_truncated_log_does_not_claim_complete_diagnosis(self):
        log = records("$ python -m unittest discover -s tests -v", *traceback("FileNotFoundError: missing.csv"))
        diagnosis = analyse(log[:-2])
        self.assertEqual(diagnosis.category, "unknown")
        self.assertTrue(diagnosis.limitations)

    def test_markers_alone_do_not_establish_success_or_exit_status(self):
        diagnosis = analyse([
            LogLine(1, "section_start:1:test", "section_start", "test"),
            LogLine(2, "section_end:2:test", "section_end", "test"),
        ])
        self.assertEqual(diagnosis.category, "unknown")
        self.assertNotEqual(diagnosis.status, "success")

    def test_malformed_marker_does_not_supply_invented_section(self):
        diagnosis = analyse([
            LogLine(1, "section_start:invalid:install", "malformed_marker"),
            LogLine(2, "$ python -m unittest discover -s tests -v"),
            *[LogLine(i, text) for i, text in enumerate(traceback("ModuleNotFoundError: No module named 'report_format'"), 3)],
            LogLine(7, "ERROR: Job failed: exit code 1"),
        ])
        self.assertNotEqual(diagnosis.section, "install")
        self.assertTrue(diagnosis.limitations)

    def test_report_contains_original_evidence_references(self):
        log = records("$ python -m unittest discover -s tests -v", *traceback("FileNotFoundError: missing.csv"))
        diagnosis = analyse(log)
        report = format_report(diagnosis, "neutral log.txt")
        self.assertIn("neutral log.txt", report)
        self.assertIn("FileNotFoundError", report)
        exception_line = next(line.number for line in log if line.text.startswith("FileNotFoundError"))
        self.assertIn(f"L{exception_line}", report)


class ReportFormatTests(unittest.TestCase):
    def test_triage_contract_and_legacy_report_keep_distinct_schemas(self):
        log = records(
            "$ python -m unittest discover -s tests -v",
            *traceback("FileNotFoundError: missing.csv"),
            "FAILED (errors=1)",
        )
        diagnosis = analyse(log)
        report = format_triage_report(diagnosis, "neutral.log")
        for field in [
            "Outcome: failed",
            "Category: file_or_configuration",
            "Stage: test",
            "Command: python -m unittest discover -s tests -v",
            "Evidence:",
        ]:
            self.assertEqual(report.splitlines().count(field), 1)
        self.assertEqual(sum(line.startswith("Next check: ") for line in report.splitlines()), 1)
        self.assertNotIn("\r", report)
        self.assertNotIn("\x1b", report)
        for line in diagnosis.evidence:
            self.assertIn(f"L{line.number}: {line.text}", report.splitlines())

        legacy = format_report(diagnosis, "neutral.log")
        self.assertIn("Status: failure\n", legacy)
        self.assertIn("Category: file_or_configuration (File or configuration problem)\n", legacy)
        self.assertIn("Section: test\n", legacy)
        self.assertIn("Evidence (original LF-delimited log lines):\n", legacy)
        self.assertIn("Next checks:\n", legacy)
        self.assertNotIn("Outcome:", legacy)
        self.assertNotIn("Status:", report)

    def test_triage_distinguishes_failed_unknown_cause_from_unknown_outcome(self):
        failed = analyse([LogLine(1, "ERROR: Job failed: exit code 7")])
        report = format_triage_report(failed, "neutral.log")
        self.assertIn("Outcome: failed\n", report)
        self.assertIn("Category: unknown\n", report)
        self.assertIn("Stage: unknown\n", report)
        self.assertIn("Command: unknown\n", report)
        self.assertIn("L1: ERROR: Job failed: exit code 7\n", report)

        incomplete = analyse([LogLine(1, "INFO: command output is incomplete")])
        report = format_triage_report(incomplete, "neutral.log")
        self.assertIn("Outcome: unknown\n", report)
        self.assertIn("Category: unknown\n", report)


@unittest.skipUnless(BASH, "Bash is required for log normalisation")
class NormalisationTests(unittest.TestCase):
    def test_healthy_report_retains_passing_operation_and_evidence(self):
        path = ROOT / "docs/evidence/obs-002/raw/healthy.log"
        lines = normalise(path)
        diagnosis = analyse(lines)
        self.assertEqual(diagnosis.category, "success")
        self.assertEqual(diagnosis.section, "test")
        self.assertEqual(diagnosis.command, "python -m unittest discover -s tests -v")
        for text in ["OK", "Job succeeded"]:
            source = next(line for line in lines if line.text == text)
            self.assertIn(source, diagnosis.evidence)

    def test_archived_development_logs_are_diagnosed_from_log_only(self):
        expected = {
            "healthy": "success",
            "dependency_failure": "dependency_installation",
            "missing_module": "import_failure",
            "missing_input": "file_or_configuration",
            "test_failure": "test_assertion",
            "unknown_failure": "unknown",
        }
        for name, category in expected.items():
            with self.subTest(log=name):
                path = ROOT / "docs/evidence/obs-002/raw" / f"{name}.log"
                before = path.read_bytes()
                normalised = normalise(path)
                diagnosis = analyse(normalised)
                self.assertEqual(diagnosis.category, category)
                self.assertEqual(path.read_bytes(), before)
                lines = before.split(b"\n")
                original_records = {line.number: line for line in normalised}
                for evidence in diagnosis.evidence:
                    self.assertGreaterEqual(evidence.number, 1)
                    self.assertLessEqual(evidence.number, len(lines))
                    self.assertEqual(evidence, original_records[evidence.number])

    def test_ansi_cr_tabs_blank_lines_and_unterminated_line_keep_mapping(self):
        raw = (
            b"\x1b[0Ksection_start:1:test[collapsed=true]\r\x1b[0KTest stage\n"
            b"\n"
            b"$ python -m unittest\r\n"
            b"progress 1\rprogress 2\n"
            b"\x1b[31mAssertionError: bad\tvalue\x1b[0m\n"
            b"\x1b[0Ksection_end:2:test\r\x1b[0K\n"
            b"ERROR: Job failed: exit code 1"
        )
        with tempfile.TemporaryDirectory(prefix="analyser test ") as directory:
            path = Path(directory) / "-input with spaces.log"
            path.write_bytes(raw)
            lines = normalise(path)
            self.assertEqual(path.read_bytes(), raw)
        self.assertEqual([line.number for line in lines], list(range(1, 8)))
        self.assertEqual(lines[0].kind, "section_start")
        self.assertEqual(lines[0].section, "test")
        self.assertEqual(lines[0].text, "Test stage")
        self.assertEqual(lines[1].text, "")
        self.assertEqual(lines[2].text, "$ python -m unittest")
        self.assertEqual(lines[3].text, "progress 2")
        self.assertEqual(lines[4].text, "AssertionError: bad\tvalue")
        self.assertEqual(lines[5].kind, "section_end")
        self.assertEqual(lines[5].text, "section_end:2:test")
        self.assertEqual(lines[6].text, "ERROR: Job failed: exit code 1")

    def test_malformed_section_marker_is_flagged(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "log.txt"
            path.write_bytes(b"section_start:bad:test\nJob succeeded\n")
            lines = normalise(path)
        self.assertEqual(lines[0].kind, "malformed_marker")


class RecordsCliTests(unittest.TestCase):
    def run_cli(self, path):
        return subprocess.run(
            [sys.executable, str(ROOT / "src/analyser.py"), "--records", str(path), "--source", "neutral.log"],
            capture_output=True,
            text=True,
            timeout=15,
        )

    def test_exit_codes_distinguish_success_diagnosis_and_invalid_input(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "records.tsv"
            for content, expected in [
                ("1\tline\t\tJob succeeded\n", 0),
                ("1\tline\t\tERROR: Job failed: exit code 7\n", 1),
                ("", 2),
                ("this is not a numbered record\n", 2),
            ]:
                with self.subTest(content=content):
                    path.write_text(content, encoding="utf-8")
                    process = self.run_cli(path)
                    self.assertEqual(process.returncode, expected, process.stdout + process.stderr)
                    if expected == 2:
                        self.assertEqual(process.stdout, "")
                        self.assertTrue(process.stderr)

    def test_binary_and_non_utf8_records_are_invalid_input(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "records.tsv"
            for content in [b"1\tline\t\tJob\x00 succeeded\n", b"1\tline\t\t\xff\n"]:
                with self.subTest(content=content):
                    path.write_bytes(content)
                    process = self.run_cli(path)
                    self.assertEqual(process.returncode, 2, process.stdout + process.stderr)
                    self.assertEqual(process.stdout, "")
                    self.assertNotIn("Traceback", process.stderr)

    def test_non_file_and_missing_records_are_invalid_input(self):
        with tempfile.TemporaryDirectory() as directory:
            for path in [Path(directory), Path(directory) / "missing.tsv"]:
                with self.subTest(path=path):
                    process = self.run_cli(path)
                    self.assertEqual(process.returncode, 2, process.stdout + process.stderr)
                    self.assertEqual(process.stdout, "")
                    self.assertNotIn("Traceback", process.stderr)


@unittest.skipUnless(BASH and sys.version_info[:2] == (3, 12), "The public Bash entry point requires Python 3.12")
class BashCliTests(unittest.TestCase):
    def run_cli(self, path, cwd):
        environment = os.environ.copy()
        environment["TRIAGE_PYTHON"] = sys.executable
        return subprocess.run(
            [BASH, str(ROOT / "scripts/analyse.sh"), str(path)],
            capture_output=True,
            text=True,
            env=environment,
            cwd=cwd,
            timeout=30,
        )

    def test_public_pipeline_ignores_filename_and_preserves_source(self):
        with tempfile.TemporaryDirectory(prefix="analyser CLI ") as directory:
            path = Path(directory) / "missing_module.log"
            raw = b"INFO: ERROR is an informational keyword\nJob succeeded\n"
            path.write_bytes(raw)
            process = self.run_cli(path, directory)
            self.assertEqual(process.returncode, 0, process.stdout + process.stderr)
            self.assertTrue(process.stdout)
            self.assertEqual(path.read_bytes(), raw)
            path.write_bytes(b"ERROR: Job failed: exit code 7\n")
            process = self.run_cli(path, directory)
            self.assertEqual(process.returncode, 1, process.stdout + process.stderr)
            self.assertTrue(process.stdout)

    def test_invalid_log_input_is_not_reported_as_diagnosed_failure(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "input.log"
            paths = [Path(directory), Path(directory) / "missing.log"]
            for content in [b"", b"Job\x00 succeeded\n", b"\xff\n"]:
                path.write_bytes(content)
                process = self.run_cli(path, directory)
                self.assertEqual(process.returncode, 2, process.stdout + process.stderr)
                self.assertEqual(process.stdout, "")
            for invalid_path in paths:
                process = self.run_cli(invalid_path, directory)
                self.assertEqual(process.returncode, 2, process.stdout + process.stderr)
                self.assertEqual(process.stdout, "")


if __name__ == "__main__":
    unittest.main()
