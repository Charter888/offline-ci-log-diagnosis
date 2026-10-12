#!/usr/bin/env bash
set -u
set -o pipefail
source "$(dirname -- "${BASH_SOURCE[0]}")/common.sh"
triage_select_python || exit "$?"
"$TRIAGE_PYTHON_BIN" -m venv "$TRIAGE_ROOT/.venv" || exit "$?"
"$TRIAGE_ROOT/.venv/bin/python" -m pip install --no-index --no-cache-dir --disable-pip-version-check -r "$TRIAGE_ROOT/requirements.txt" || exit "$?"
printf 'Setup complete. Python 3.12 environment: %s\n' "$TRIAGE_ROOT/.venv/bin/python"
