"""Black-box development checks for the proposed Bash-to-Python entry point.

These are familiar OBS-002 inputs, not held-out accuracy or efficiency results.
Missing implementation is explicitly skipped unless TRIAGE_REQUIRE_ANALYSER=1.
"""

import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
ENTRYPOINT = ROOT / "scripts/triage.sh"
DEVELOPMENT_LOGS = ROOT / "docs/evidence/obs-002/raw"
ANSI = re.compile(r"\x1b\[[0-?]*[ -/]*[@-~]")
FIELDS = ("Outcome", "Category", "Stage", "Command", "Next check")
BASH = shutil.which("bash") or "bash"
if os.name == "nt":
    git_bash = Path("C:/Program Files/Git/bin/bash.exe")
    if git_bash.is_file():
        BASH = str(git_bash)


class TriageAcceptanceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not ENTRYPOINT.is_file():
            message = "Pending analyser implementation: scripts/triage.sh is absent"
            if os.environ.get("TRIAGE_REQUIRE_ANALYSER") == "1":
                raise AssertionError(message)
            raise unittest.SkipTest(message)

    def setUp(self):
        workspace = tempfile.TemporaryDirectory(prefix="triage acceptance ")
        self.addCleanup(workspace.cleanup)
        self.workspace = Path(workspace.name)

    def invoke(self, path):
        before = path.read_bytes() if path.is_file() else None
        environment = os.environ.copy()
        environment["TRIAGE_PYTHON"] = sys.executable
        process = subprocess.run(
            # Use an explicit executable so Windows does not choose system32's
            # WSL launcher ahead of the selected Git Bash.
            [BASH, str(ENTRYPOINT), str(path)],
            cwd=self.workspace,
            env=environment,
            capture_output=True,
            timeout=15,
        )
        # Preserve CR bytes so display-control leakage cannot be hidden by
        # subprocess universal-newline conversion.
        process.stdout = process.stdout.decode("utf-8")
        process.stderr = process.stderr.decode("utf-8")
        if before is not None:
            self.assertTrue(path.is_file(), "The analyser removed its input")
            self.assertEqual(path.read_bytes(), before, "The analyser changed its input")
        return process

    def analyse(self, raw, name="record 01.log"):
        path = self.workspace / name
        path.write_bytes(raw)
        process = self.invoke(path)
        self.assertEqual(process.returncode, 0, process.stdout + process.stderr)
        self.assertNotIn("\x1b", process.stdout)
        self.assertNotIn("\r", process.stdout)
        fields = {}
        for field in FIELDS:
            matches = re.findall(rf"^{re.escape(field)}: (.+)$", process.stdout, re.MULTILINE)
            self.assertEqual(len(matches), 1, f"Expected one {field} field:\n{process.stdout}")
            fields[field] = matches[0]
        self.assertEqual(process.stdout.splitlines().count("Evidence:"), 1)
        evidence = [
            (int(number), content)
            for number, content in re.findall(r"^L([1-9][0-9]*): (.*)$", process.stdout, re.MULTILINE)
        ]
        self.assertTrue(evidence, "The report must cite original evidence")
        numbers = [number for number, _ in evidence]
        self.assertEqual(numbers, sorted(set(numbers)), "Evidence must be ordered and unique")
        # Do not use splitlines(): it counts CR display boundaries as new lines.
        source = [ANSI.sub("", line.decode("utf-8")).removesuffix("\r").rsplit("\r", 1)[-1]
                  for line in raw.split(b"\n")]
        for number, content in evidence:
            self.assertLessEqual(number, len(source))
            self.assertEqual(content, source[number - 1], f"Invalid original reference L{number}")
        return fields, evidence, source

    def assert_missing_input(self, raw, name="record 01.log"):
        fields, evidence, source = self.analyse(raw, name)
        self.assertEqual(fields["Outcome"], "failed")
        self.assertEqual(fields["Category"], "file_or_configuration")
        self.assertEqual(fields["Stage"], "test")
        self.assertEqual(fields["Command"], "python -m unittest discover -s tests -v")
        start = source.index("Traceback (most recent call last):")
        end = next(i for i in range(start, len(source)) if source[i].startswith("FileNotFoundError:"))
        traceback = [(i + 1, source[i]) for i in range(start, end + 1) if source[i]]
        position = evidence.index(traceback[0])
        self.assertEqual(evidence[position:position + len(traceback)], traceback)
        for text in ["test", "$ python -m unittest discover -s tests -v", "ERROR: Job failed: exit code 1"]:
            self.assertIn((source.index(text) + 1, text), evidence)
        return fields, evidence

    def test_missing_input_groups_traceback_and_keeps_context(self):
        self.assert_missing_input((DEVELOPMENT_LOGS / "missing_input.log").read_bytes())

    def test_followup_output_preserves_missing_input_diagnosis_and_references(self):
        raw = (DEVELOPMENT_LOGS / "missing_input.log").read_bytes()
        lines = raw.split(b"\n")
        exception = next(i for i, line in enumerate(lines) if line.startswith(b"FileNotFoundError:"))
        lines.insert(exception + 1, b"Report generation skipped.")
        # This development variant shifts later references by one LF line.
        # The contract requires correct diagnosis and a complete traceback.
        # Whether to omit the follow-up from Evidence awaits team review.
        self.assert_missing_input(b"\n".join(lines))

    def test_ansi_and_cr_keep_original_lf_references(self):
        raw = (DEVELOPMENT_LOGS / "missing_input.log").read_bytes()
        # A display update contains a CR but remains one original LF line.
        prefix = b"INFO: progress\rINFO: ready\nINFO: development formatting variant\n"
        decorated = b"\n".join(b"\x1b[32m" + line + b"\x1b[0m" for line in raw.split(b"\n"))
        self.assert_missing_input(prefix + decorated)

    def test_filenames_do_not_choose_the_diagnosis(self):
        raw = (DEVELOPMENT_LOGS / "missing_input.log").read_bytes()
        first = self.assert_missing_input(raw, "healthy.log")
        second = self.assert_missing_input(raw, "unknown_failure.log")
        self.assertEqual(first, second)

    def test_healthy_info_error_is_not_a_failure(self):
        fields, evidence, source = self.analyse((DEVELOPMENT_LOGS / "healthy.log").read_bytes())
        self.assertEqual(fields["Outcome"], "success")
        self.assertEqual(fields["Category"], "success")
        self.assertEqual(fields["Stage"], "test")
        self.assertEqual(fields["Command"], "python -m unittest discover -s tests -v")
        for text in ["test", "OK", "Job succeeded"]:
            self.assertIn((source.index(text) + 1, text), evidence)
        for index, text in enumerate(source, 1):
            if text.startswith("Ran ") or text.startswith("test_"):
                self.assertIn((index, text), evidence)

    def test_generic_failure_keeps_cause_unknown(self):
        fields, evidence, source = self.analyse((DEVELOPMENT_LOGS / "unknown_failure.log").read_bytes())
        self.assertEqual(fields["Outcome"], "failed")
        self.assertEqual(fields["Category"], "unknown")
        self.assertEqual(fields["Stage"], "test")
        self.assertEqual(fields["Command"], "unknown")
        text = "ERROR: Job failed: exit code 7"
        self.assertIn((source.index(text) + 1, text), evidence)

    def test_unknown_failure_without_recognised_stage_evidence_stays_conservative(self):
        raw = (DEVELOPMENT_LOGS / "unknown_failure.log").read_bytes()
        note = b"Command exited with status 7 without diagnostic details."
        self.assertEqual(raw.count(note), 1)
        # Test-authored changes to a familiar log, not new scenario executions.
        variants = {
            "note removed": raw.replace(note + b"\n", b"", 1),
            "note reworded": raw.replace(note, b"script returned 7", 1),
        }
        for name, variant in variants.items():
            with self.subTest(variant=name):
                fields, evidence, source = self.analyse(variant)
                self.assertEqual(fields["Outcome"], "failed")
                self.assertEqual(fields["Category"], "unknown")
                self.assertEqual(fields["Stage"], "unknown")
                self.assertEqual(fields["Command"], "unknown")
                status = "ERROR: Job failed: exit code 7"
                self.assertIn((source.index(status) + 1, status), evidence)

    def assert_input_error(self, path):
        process = self.invoke(path)
        self.assertEqual(process.returncode, 2, process.stdout + process.stderr)
        self.assertTrue(process.stderr.strip(), "An input error needs an explanation")
        self.assertIsNone(re.search(r"^(Outcome|Category):", process.stdout, re.MULTILINE))

    def test_missing_log_is_an_input_error(self):
        self.assert_input_error(self.workspace / "absent log.log")

    def test_directory_is_an_input_error(self):
        self.assert_input_error(self.workspace)

    def test_empty_log_is_an_input_error(self):
        path = self.workspace / "empty log.log"
        path.write_bytes(b"")
        self.assert_input_error(path)
