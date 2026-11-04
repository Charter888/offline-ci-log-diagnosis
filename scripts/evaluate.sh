#!/usr/bin/env bash
# Run the committed analyser once over a directory of held-out logs.
# Reports are only saved, never printed or scored, so answers stay with the scorers.
set -u
set -o pipefail
source "$(dirname -- "${BASH_SOURCE[0]}")/common.sh"

time_limit=60

usage() {
    printf 'Usage: bash scripts/evaluate.sh INPUT_DIR OUTPUT_DIR\n'
    printf 'Runs scripts/triage.sh once on each INPUT_DIR/*.log. OUTPUT_DIR must not exist yet.\n'
    printf 'Exit status: 0 every log produced a report; 1 some did not (all results still saved);\n'
    printf '             2 invalid arguments or uncommitted changes.\n'
}

if [ "$#" -eq 1 ] && [ "$1" = --help ]; then
    usage
    exit 0
fi
if [ "$#" -ne 2 ]; then
    usage >&2
    exit 2
fi
input_dir=$1
output_dir=$2
if [ ! -d "$input_dir" ]; then
    printf 'Invalid input: %s is not a directory.\n' "$input_dir" >&2
    exit 2
fi
# A formal run is never repeated into the same place, so earlier results survive.
if [ -e "$output_dir" ]; then
    printf 'Refusing to overwrite %s: use a new output directory for each run.\n' "$output_dir" >&2
    exit 2
fi
shopt -s nullglob
logs=("$input_dir"/*.log)
shopt -u nullglob
if [ "${#logs[@]}" -eq 0 ]; then
    printf 'Invalid input: %s contains no .log files.\n' "$input_dir" >&2
    exit 2
fi

# The evaluated rules must be exactly a recorded commit.
if ! commit=$(git -C "$TRIAGE_ROOT" rev-parse HEAD 2>/dev/null); then
    printf 'The evaluated version must be a git commit.\n' >&2
    exit 2
fi
changes=$(git -C "$TRIAGE_ROOT" status --porcelain) || exit 2
if [ -n "$changes" ]; then
    printf 'Commit or remove local changes first: the evaluated code must match %s.\n' "$commit" >&2
    exit 2
fi
triage_select_python || exit "$?"

mkdir -p -- "$output_dir/reports" || exit 2
output_dir=$(cd -- "$output_dir" && pwd) || exit 2
{
    printf 'commit=%s\n' "$commit"
    printf 'worktree=clean\n'
    printf 'python=%s\n' "$("$TRIAGE_PYTHON_BIN" --version 2>&1)"
    printf 'os=%s\n' "$(uname -srm)"
    printf 'started_utc=%s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)"
    printf 'command=bash scripts/triage.sh -- INPUT_DIR/CASE.log\n'
    printf 'timeout_seconds=%s\n' "$time_limit"
    printf 'inputs=%s\n' "${#logs[@]}"
} >"$output_dir/environment.txt" || exit 2
# These hashes let scorers confirm later that the rules did not change after the run.
(cd -- "$TRIAGE_ROOT" && sha256sum -- src/analyser.py scripts/common.sh scripts/normalise_log.sh scripts/triage.sh) \
    >"$output_dir/rules.sha256" || exit 2
(cd -- "$input_dir" && sha256sum -- *.log) >"$output_dir/inputs.sha256" || exit 2

printf 'case\ttriage_exit\ttimed_out\n' >"$output_dir/results.tsv" || exit 2
missing_reports=0
for log_path in "${logs[@]}"; do
    case_id=$(basename -- "$log_path" .log)
    if timeout "$time_limit" bash "$TRIAGE_ROOT/scripts/triage.sh" -- "$log_path" \
        >"$output_dir/reports/$case_id.report.txt" 2>"$output_dir/reports/$case_id.stderr.txt"; then
        case_status=0
    else
        case_status=$?
        missing_reports=$((missing_reports + 1))
    fi
    timed_out=no
    if [ "$case_status" -eq 124 ]; then
        timed_out=yes
    fi
    printf '%s\t%s\t%s\n' "$case_id" "$case_status" "$timed_out" >>"$output_dir/results.tsv" || exit 2
    printf '%s: triage exit %s\n' "$case_id" "$case_status"
done
(cd -- "$output_dir" && sha256sum -- environment.txt rules.sha256 inputs.sha256 results.tsv reports/*) \
    >"$output_dir/SHA256SUMS.txt" || exit 2

printf 'Processed %s logs; %s did not produce a report. Results: %s\n' \
    "${#logs[@]}" "$missing_reports" "$output_dir"
printf 'Score the saved reports against the frozen answer key separately; do not rerun into this directory.\n'
if [ "$missing_reports" -ne 0 ]; then
    exit 1
fi
