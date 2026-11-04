#!/usr/bin/env bash
# Shared path, interpreter and analyser pipeline handling.
set -u
set -o pipefail

TRIAGE_ROOT=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd) || exit 2

triage_select_python() {
    if [ -n "${TRIAGE_PYTHON:-}" ]; then
        TRIAGE_PYTHON_BIN=$TRIAGE_PYTHON
    elif [ -x "$TRIAGE_ROOT/.venv/bin/python" ]; then
        TRIAGE_PYTHON_BIN="$TRIAGE_ROOT/.venv/bin/python"
    elif [ -x "$TRIAGE_ROOT/.venv/Scripts/python.exe" ]; then
        TRIAGE_PYTHON_BIN="$TRIAGE_ROOT/.venv/Scripts/python.exe"
    elif command -v python3.12 >/dev/null 2>&1; then
        TRIAGE_PYTHON_BIN=$(command -v python3.12)
    elif command -v python3 >/dev/null 2>&1; then
        TRIAGE_PYTHON_BIN=$(command -v python3)
    else
        printf 'Python 3.12 was not found. Set TRIAGE_PYTHON to its executable.\n' >&2
        return 2
    fi
    if ! "$TRIAGE_PYTHON_BIN" -c 'import sys; sys.exit(0 if sys.version_info[:2] == (3, 12) else 1)'; then
        printf 'Python 3.12 is required. Set TRIAGE_PYTHON to a Python 3.12 executable.\n' >&2
        return 2
    fi
    export TRIAGE_PYTHON_BIN
}

# A subshell keeps temporary-file cleanup scoped to this one invocation.
# The two public entry points share input handling and differ only in reporting.
triage_analyse_log() (
    report_format=$1
    shift
    case "$report_format" in
        diagnosis) script_name=analyse ;;
        triage) script_name=triage ;;
        *) printf 'Invalid analyser report format.\n' >&2; exit 2 ;;
    esac

    usage() {
        printf 'Usage: bash scripts/%s.sh [--] LOG_PATH\n' "$script_name"
        if [ "$report_format" = triage ]; then
            printf 'Exit status: 0 report produced (including failed/unknown jobs); 2 invalid input.\n'
        else
            printf 'Exit status: 0 healthy; 1 failure or unable to determine; 2 invalid input.\n'
        fi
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
    triage_select_python || exit "$?"

    records_path=$(mktemp "${TMPDIR:-/tmp}/triage-records.XXXXXX") || exit 2
    trap 'rm -f -- "$records_path"' EXIT

    # Finish normalisation before Python can print any partial diagnosis.
    if ! bash "$TRIAGE_ROOT/scripts/normalise_log.sh" -- "$log_path" > "$records_path"; then
        exit 2
    fi
    "$TRIAGE_PYTHON_BIN" "$TRIAGE_ROOT/src/analyser.py" \
        --records "$records_path" --source="$log_path" --report-format "$report_format"
    exit "$?"
)
