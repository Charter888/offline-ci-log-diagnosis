"""Exercise real command outcomes and isolation before implementing the analyser."""

import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


def run_case(case_id, root=ROOT):
    environment = os.environ.copy()
    environment["TRIAGE_PYTHON"] = sys.executable
    return subprocess.run(
        # Resolve PATH explicitly: Windows CreateProcess otherwise finds the
        # system32 WSL launcher before the Git Bash selected by the caller.
        [shutil.which("bash") or "bash", str(root / "scripts/run_case.sh"), case_id],
        capture_output=True,
        text=True,
        env=environment,
        timeout=30,
    )


class ScenarioTests(unittest.TestCase):
    def test_application_output(self):
        app = ROOT / "scenario/csv-report/report.py"
        with tempfile.TemporaryDirectory() as directory:
            process = subprocess.run([sys.executable, str(app)], cwd=directory, capture_output=True, text=True, timeout=10)
        self.assertEqual(process.returncode, 0, process.stderr)
        self.assertEqual(json.loads(process.stdout), {"items": 6, "rows": 3, "total": "13.00"})

    def test_reproductions_match_expected_failures(self):
        cases = json.loads((ROOT / "scenario/cases.json").read_text(encoding="utf-8"))
        for case in cases:
            with self.subTest(case=case["id"]):
                process = run_case(case["id"])
                output = process.stdout + process.stderr
                self.assertEqual(process.returncode, case["expected_exit"], output)
                self.assertRegex(output, case["evidence_pattern"])
                self.assertIn("LOG_ORIGIN=local_reproduction", output)
                self.assertNotIn("CASE_ID=", output)
                self.assertIn("section_start:", output)
                self.assertIn("section_end:", output)

    def test_failed_install_skips_test_stage(self):
        process = run_case("dependency_failure")
        self.assertNotIn("$ python -m unittest", process.stdout)

    def test_healthy_log_has_misleading_keyword(self):
        process = run_case("healthy")
        self.assertEqual(process.returncode, 0, process.stderr)
        self.assertIn("ERROR is a searchable word", process.stdout)
        self.assertIn("Job succeeded", process.stdout)

    def test_unknown_failure_preserves_exit_status(self):
        process = run_case("unknown_failure")
        self.assertEqual(process.returncode, 7)
        self.assertIn("ERROR: Job failed: exit code 7", process.stdout)

    def test_invalid_case_is_rejected(self):
        process = run_case("not_a_case")
        self.assertEqual(process.returncode, 2)
        self.assertIn("Usage:", process.stderr)

    def test_failure_injection_preserves_source_files(self):
        source = ROOT / "scenario/csv-report"
        before = {p.relative_to(source): p.read_bytes() for p in source.rglob("*") if p.is_file() and "__pycache__" not in p.parts}
        for case_id in ["missing_module", "missing_input", "test_failure"]:
            run_case(case_id)
        after = {p.relative_to(source): p.read_bytes() for p in source.rglob("*") if p.is_file() and "__pycache__" not in p.parts}
        self.assertEqual(before, after)
        self.assertEqual(list((ROOT / "artifacts/work").iterdir()), [])

    def test_repository_path_with_spaces(self):
        with tempfile.TemporaryDirectory() as directory:
            copied_root = Path(directory) / "project with spaces"
            shutil.copytree(ROOT / "scripts", copied_root / "scripts", ignore=shutil.ignore_patterns("__pycache__"))
            shutil.copytree(ROOT / "scenario", copied_root / "scenario", ignore=shutil.ignore_patterns("__pycache__"))
            process = run_case("missing_input", copied_root)
        self.assertEqual(process.returncode, 1, process.stdout + process.stderr)
        self.assertIn("FileNotFoundError:", process.stderr)

    def test_validator_detects_incorrect_expectation(self):
        spec = importlib.util.spec_from_file_location("validate_cases", ROOT / "scripts/validate_cases.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        with tempfile.TemporaryDirectory() as directory:
            log_dir = Path(directory)
            (log_dir / "case.log").write_text("expected evidence\n", encoding="utf-8")
            (log_dir / "case.exit").write_text("0\n", encoding="utf-8")
            cases_path = log_dir / "cases.json"
            cases_path.write_text(json.dumps([{
                "id": "case", "provenance": "injected_fault", "expected_category": "unknown",
                "expected_exit": 1, "evidence_pattern": "expected evidence",
            }]), encoding="utf-8")
            result = module.validate(log_dir, cases_path)[0]
        self.assertFalse(result["passed"])
        self.assertFalse(result["exit_matches"])
        self.assertTrue(result["evidence_matches"])


if __name__ == "__main__":
    unittest.main()
