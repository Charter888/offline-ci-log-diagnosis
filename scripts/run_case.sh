#!/usr/bin/env bash
# Execute one isolated reproduction and preserve its actual job exit status.
set -u
set -o pipefail
source "$(dirname -- "${BASH_SOURCE[0]}")/common.sh"
triage_select_python || exit "$?"

case_id=${1:-}
case "$case_id" in
    healthy|dependency_failure|missing_module|missing_input|test_failure|unknown_failure) ;;
    *) printf 'Usage: bash scripts/run_case.sh CASE_ID\n' >&2; exit 2 ;;
esac

# Each case runs in its own copy. No source files or shared environments are changed.
mkdir -p "$TRIAGE_ROOT/artifacts/work" || exit 2
case_work=$(mktemp -d "$TRIAGE_ROOT/artifacts/work/case.XXXXXX") || exit 2
trap 'rm -rf -- "$case_work"' EXIT
cp -R "$TRIAGE_ROOT/scenario/csv-report/." "$case_work/" || exit 2

section_start() {
    printf '\033[0Ksection_start:%s:%s\r\033[0K%s\n' "$(date +%s)" "$1" "$1"
}
section_end() {
    printf '\033[0Ksection_end:%s:%s\r\033[0K\n' "$(date +%s)" "$1"
}

# Keep provenance in the log, but keep the expected case label outside diagnostic input.
printf 'LOG_ORIGIN=local_reproduction\n'
printf 'Section markers are simulated; command output and exit status are captured from local execution.\n'
section_start prepare
printf 'Preparing CSV report project\n'
"$TRIAGE_PYTHON_BIN" --version || exit "$?"
case "$case_id" in
    missing_module) rm -- "$case_work/report_format.py" || exit 2 ;;
    missing_input) rm -- "$case_work/data/items.csv" || exit 2 ;;
    test_failure)
        "$TRIAGE_PYTHON_BIN" - "$case_work/tests/test_report.py" <<'PY'
from pathlib import Path
import sys
path = Path(sys.argv[1])
path.write_text(path.read_text(encoding="utf-8").replace('"total": "13.00"', '"total": "99.00"'), encoding="utf-8")
PY
        preparation_status=$?
        [ "$preparation_status" -eq 0 ] || exit "$preparation_status"
        ;;
esac
section_end prepare

section_start install
job_status=0
if [ "$case_id" = dependency_failure ]; then
    printf '$ python -m pip install --no-index fit2109-intentionally-missing-demo-package==0.0.0\n'
    "$TRIAGE_PYTHON_BIN" -m pip install --no-index --no-deps --no-cache-dir --disable-pip-version-check fit2109-intentionally-missing-demo-package==0.0.0 || job_status=$?
else
    printf 'No external application dependencies are required.\n'
fi
section_end install

if [ "$job_status" -eq 0 ]; then
    section_start test
    if [ "$case_id" = unknown_failure ]; then
        printf 'Command exited with status 7 without diagnostic details.\n'
        bash -c 'exit 7' || job_status=$?
    else
        printf 'INFO: ERROR is a searchable word; this line does not indicate a failure.\n'
        printf '$ python -m unittest discover -s tests -v\n'
        (cd -- "$case_work" && "$TRIAGE_PYTHON_BIN" -m unittest discover -s tests -v) || job_status=$?
    fi
    section_end test
fi

section_start cleanup
printf 'Temporary workspace cleanup follows.\n'
section_end cleanup
if [ "$job_status" -eq 0 ]; then
    printf 'Job succeeded\n'
else
    printf 'ERROR: Job failed: exit code %s\n' "$job_status"
fi
exit "$job_status"
