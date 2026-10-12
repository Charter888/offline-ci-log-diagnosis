#!/usr/bin/env bash
set -u
set -o pipefail
source "$(dirname -- "${BASH_SOURCE[0]}")/common.sh"
triage_select_python || exit "$?"
log_dir="$TRIAGE_ROOT/artifacts/logs"
mkdir -p "$log_dir" || exit 2
for case_id in healthy dependency_failure missing_module missing_input test_failure unknown_failure; do
    if bash "$TRIAGE_ROOT/scripts/run_case.sh" "$case_id" >"$log_dir/$case_id.log" 2>&1; then
        case_status=0
    else
        case_status=$?
    fi
    printf '%s\n' "$case_status" >"$log_dir/$case_id.exit"
done
"$TRIAGE_PYTHON_BIN" "$TRIAGE_ROOT/scripts/validate_cases.py" "$log_dir" "$TRIAGE_ROOT/scenario/cases.json"
