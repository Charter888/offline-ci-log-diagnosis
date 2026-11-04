#!/usr/bin/env bash
# A valid report exits zero; the reported job outcome is a separate field.
set -u
set -o pipefail

source "$(dirname -- "${BASH_SOURCE[0]}")/common.sh"
triage_analyse_log triage "$@"
