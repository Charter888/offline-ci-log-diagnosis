#!/usr/bin/env bash
# Shared path and interpreter handling for this repository's scripts.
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
