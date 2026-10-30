#!/usr/bin/env bash
# Analyse one saved log. A diagnosed job failure is different from invalid input.
set -u
set -o pipefail

source "$(dirname -- "${BASH_SOURCE[0]}")/common.sh"
triage_analyse_log diagnosis "$@"
