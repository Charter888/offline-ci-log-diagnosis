"""Checks for the one-shot held-out evaluation runner, using neutral synthetic logs."""

import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


def bash_executable():
    if os.name == "nt":
        git_bash = Path("C:/Program Files/Git/bin/bash.exe")
        if git_bash.is_file():
            return str(git_bash)
    return shutil.which("bash")


BASH = bash_executable()
GIT = shutil.which("git")
FAILED_LOG = b"$ python report.py\nRuntimeError: report failed\nCommand exited with status 7.\n"


@unittest.skipUnless(BASH and GIT and sys.version_info[:2] == (3, 12), "The runner requires Bash, git and Python 3.12")
class EvaluateRunnerTests(unittest.TestCase):
    def setUp(self):
        # The runner checks its own repository, so each test uses a committed copy.
        temporary = tempfile.TemporaryDirectory(prefix="evaluate run ")
        self.addCleanup(temporary.cleanup)
        self.base = Path(temporary.name)
        self.repo = self.base / "repo"
        ignore = shutil.ignore_patterns("__pycache__")
        for name in ["scripts", "src"]:
            shutil.copytree(ROOT / name, self.repo / name, ignore=ignore)
        identity = ["-c", "user.name=Evaluation test", "-c", "user.email=test@example.invalid"]
        for command in [["init", "-q"], ["add", "."], [*identity, "commit", "-q", "-m", "frozen"]]:
            subprocess.run([GIT, *command], cwd=self.repo, check=True, capture_output=True, timeout=30)
        self.inputs = self.base / "held out"
        self.inputs.mkdir()

    def evaluate(self, output):
        environment = os.environ.copy()
        environment["TRIAGE_PYTHON"] = sys.executable
        return subprocess.run(
            [BASH, str(self.repo / "scripts/evaluate.sh"), str(self.inputs), str(output)],
            env=environment, capture_output=True, text=True, timeout=120,
        )

    def test_saves_every_result_without_printing_reports(self):
        (self.inputs / "case01.log").write_bytes(FAILED_LOG)
        (self.inputs / "case02.log").write_bytes(b"")
        output = self.base / "run 1"
        process = self.evaluate(output)
        self.assertEqual(process.returncode, 1, process.stdout + process.stderr)
        self.assertNotIn("Outcome:", process.stdout)
        rows = (output / "results.tsv").read_text(encoding="utf-8").splitlines()
        self.assertEqual(rows, ["case\ttriage_exit\ttimed_out", "case01\t0\tno", "case02\t2\tno"])
        # The runner only preserves reports; diagnosis accuracy is scored elsewhere.
        self.assertIn("\nOutcome: ", (output / "reports/case01.report.txt").read_text(encoding="utf-8"))
        self.assertIn("Invalid input", (output / "reports/case02.stderr.txt").read_text(encoding="utf-8"))
        commit = subprocess.run([GIT, "rev-parse", "HEAD"], cwd=self.repo, capture_output=True,
                                text=True, check=True).stdout.strip()
        environment = (output / "environment.txt").read_text(encoding="utf-8")
        self.assertIn(f"commit={commit}\n", environment)
        self.assertIn("inputs=2\n", environment)
        self.assertEqual((self.inputs / "case01.log").read_bytes(), FAILED_LOG)
        for listing, directory in [("SHA256SUMS.txt", output), (str(output / "rules.sha256"), self.repo)]:
            with self.subTest(listing=listing):
                check = subprocess.run([BASH, "-c", 'sha256sum -c --quiet -- "$1"', "check", listing],
                                       cwd=directory, capture_output=True, text=True, timeout=30)
                self.assertEqual(check.returncode, 0, check.stdout + check.stderr)

    def test_refuses_to_overwrite_an_earlier_run(self):
        (self.inputs / "case01.log").write_bytes(FAILED_LOG)
        output = self.base / "run 1"
        self.assertEqual(self.evaluate(output).returncode, 0)
        first = (output / "SHA256SUMS.txt").read_bytes()
        process = self.evaluate(output)
        self.assertEqual(process.returncode, 2)
        self.assertIn("Refusing to overwrite", process.stderr)
        self.assertEqual((output / "SHA256SUMS.txt").read_bytes(), first)

    def test_refuses_uncommitted_changes(self):
        (self.inputs / "case01.log").write_bytes(FAILED_LOG)
        with open(self.repo / "src/analyser.py", "a", encoding="utf-8") as analyser:
            analyser.write("\n# tuned after seeing a held-out log\n")
        output = self.base / "run 1"
        process = self.evaluate(output)
        self.assertEqual(process.returncode, 2)
        self.assertIn("Commit or remove local changes", process.stderr)
        self.assertFalse(output.exists())

    def test_rejects_a_directory_without_logs(self):
        (self.inputs / "notes.txt").write_text("not a log", encoding="utf-8")
        output = self.base / "run 1"
        process = self.evaluate(output)
        self.assertEqual(process.returncode, 2)
        self.assertIn("contains no .log files", process.stderr)
        self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
