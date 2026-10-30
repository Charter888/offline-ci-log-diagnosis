#!/usr/bin/env bash
set -u
set -o pipefail
source "$(dirname -- "${BASH_SOURCE[0]}")/common.sh"
triage_select_python || exit "$?"
"$TRIAGE_PYTHON_BIN" -m venv "$TRIAGE_ROOT/.venv" || exit "$?"
if [ -x "$TRIAGE_ROOT/.venv/bin/python" ]; then
    venv_python="$TRIAGE_ROOT/.venv/bin/python"
elif [ -x "$TRIAGE_ROOT/.venv/Scripts/python.exe" ]; then
    venv_python="$TRIAGE_ROOT/.venv/Scripts/python.exe"
else
    printf 'Setup failed: the virtual environment has no Python executable.\n' >&2
    exit 2
fi
"$venv_python" -m pip install --no-index --no-cache-dir --disable-pip-version-check -r "$TRIAGE_ROOT/requirements.txt" || exit "$?"
printf 'Setup complete. Python 3.12 environment: %s\n' "$venv_python"
