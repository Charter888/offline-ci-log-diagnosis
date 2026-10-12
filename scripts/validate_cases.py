"""Check reproduction outcomes against authored expectations, not a diagnosis algorithm."""

import argparse
import json
import re
from pathlib import Path


def validate(log_dir: Path, cases_path: Path) -> list[dict]:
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
        results.append(result)
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log_dir", type=Path)
    parser.add_argument("cases_path", type=Path)
    args = parser.parse_args()
    results = validate(args.log_dir, args.cases_path)
    for result in results:
        print(f"{'PASS' if result['passed'] else 'FAIL'} {result['case_id']}: exit={result['actual_exit']}, evidence={result['evidence_matches']}")
    (args.log_dir / "manifest.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    passed = sum(result["passed"] for result in results)
    print(f"Scenario checks: {passed}/{len(results)} passed. These are reproduction checks, not analyser accuracy results.")
    raise SystemExit(0 if passed == len(results) else 1)


if __name__ == "__main__":
    main()
