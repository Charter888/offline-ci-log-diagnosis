#!/usr/bin/env bash
# Analyse one saved log. A diagnosed job failure is different from invalid input.
set -u
set -o pipefail

usage() {
    printf 'Usage: bash scripts/analyse.sh [--] LOG_PATH\n'
    printf 'Exit status: 0 healthy; 1 failure or unable to determine; 2 invalid input.\n'
}

if [ "$#" -eq 1 ] && [ "$1" = --help ]; then
    usage
    exit 0
fi
if [ "${1:-}" = -- ]; then
    shift
fi
if [ "$#" -ne 1 ]; then
    usage >&2
    exit 2
fi
log_path=$1
if [ ! -f "$log_path" ] || [ ! -r "$log_path" ] || [ ! -s "$log_path" ]; then
    printf 'Invalid input: expected a readable, nonempty regular log file.\n' >&2
    exit 2
fi

source "$(dirname -- "${BASH_SOURCE[0]}")/common.sh"
triage_select_python || exit "$?"

records_path=$(mktemp "${TMPDIR:-/tmp}/triage-records.XXXXXX") || exit 2
trap 'rm -f -- "$records_path"' EXIT

# Materialise first so a failed normaliser cannot produce a misleading partial report.
if ! bash "$TRIAGE_ROOT/scripts/normalise_log.sh" -- "$log_path" > "$records_path"; then
    exit 2
fi
"$TRIAGE_PYTHON_BIN" "$TRIAGE_ROOT/src/analyser.py" --records "$records_path" --source="$log_path"
exit "$?"
