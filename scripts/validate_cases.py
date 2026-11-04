"""Check scenario reproductions and optional CLI reports against development expectations."""

import argparse
import json
import re
from pathlib import Path


def validate(log_dir: Path, cases_path: Path, check_reports: bool = False) -> list[dict]:
    results = []
    for case in json.loads(cases_path.read_text(encoding="utf-8")):
        log = (log_dir / f"{case['id']}.log").read_text(encoding="utf-8")
        exit_status = int((log_dir / f"{case['id']}.exit").read_text(encoding="utf-8"))
        exit_matches = exit_status == case["expected_exit"]
        evidence_matches = bool(re.search(case["evidence_pattern"], log))
        result = {
            "case_id": case["id"],
            "provenance": case["provenance"],
            "log_origin": "local_reproduction",
            "expected_category": case["expected_category"],
            "expected_exit": case["expected_exit"],
            "actual_exit": exit_status,
            "exit_matches": exit_matches,
            "evidence_matches": evidence_matches,
            "passed": exit_matches and evidence_matches,
        }
        if check_reports:
            report_path = log_dir / f"{case['id']}.report.txt"
            report = report_path.read_text(encoding="utf-8") if report_path.is_file() else ""
            outcomes = re.findall(r"^Outcome: ([^\r\n]+)$", report, re.MULTILINE)
            categories = re.findall(r"^Category: ([^\r\n]+)$", report, re.MULTILINE)
            expected_outcome = "success" if case["expected_exit"] == 0 else "failed"
            diagnosis_matches = outcomes == [expected_outcome] and categories == [case["expected_category"]]
            result.update({
                "expected_outcome": expected_outcome,
                "actual_outcome": outcomes[0] if len(outcomes) == 1 else None,
                "actual_category": categories[0] if len(categories) == 1 else None,
                "diagnosis_matches": diagnosis_matches,
                "passed": result["passed"] and diagnosis_matches,
            })
        results.append(result)
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log_dir", type=Path)
    parser.add_argument("cases_path", type=Path)
    parser.add_argument("--reports", action="store_true", help="also check saved triage reports for outcome and category")
    args = parser.parse_args()
    results = validate(args.log_dir, args.cases_path, check_reports=args.reports)
    for result in results:
        details = f"exit={result['actual_exit']}, evidence={result['evidence_matches']}"
        if args.reports:
            details += (f", outcome={result['actual_outcome']} (expected {result['expected_outcome']})"
                        f", category={result['actual_category']} (expected {result['expected_category']})")
        print(f"{'PASS' if result['passed'] else 'FAIL'} {result['case_id']}: {details}")
    (args.log_dir / "manifest.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    passed = sum(result["passed"] for result in results)
    reproductions = sum(result["exit_matches"] and result["evidence_matches"] for result in results)
    print(f"Scenario checks: {reproductions}/{len(results)} passed.")
    if args.reports:
        diagnoses = sum(result["diagnosis_matches"] for result in results)
        print(f"Diagnosis checks: {diagnoses}/{len(results)} passed.")
    print("These are development checks, not held-out accuracy or benefit measurements.")
    raise SystemExit(0 if passed == len(results) else 1)


if __name__ == "__main__":
    main()
