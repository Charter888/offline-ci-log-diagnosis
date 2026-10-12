#!/usr/bin/env bash
set -u
set -o pipefail
source "$(dirname -- "${BASH_SOURCE[0]}")/common.sh"
triage_select_python || exit "$?"
cd -- "$TRIAGE_ROOT" || exit 2
"$TRIAGE_PYTHON_BIN" -m unittest discover -s tests -v
