#!/usr/bin/env bash
# v2: bootstrap setup, then let the project select its newly created virtual environment.
set -u
set -o pipefail

archive=${1:-project.zip}
if [ ! -f "$archive" ]; then
    printf 'Missing project archive: %s\n' "$archive" >&2
    exit 2
fi
archive_dir=$(cd -- "$(dirname -- "$archive")" && pwd) || exit 2
archive="$archive_dir/$(basename -- "$archive")"
verification_python=
for candidate in "${TRIAGE_PYTHON:-}" python3.12 python3; do
    if [ -n "$candidate" ] && command -v "$candidate" >/dev/null 2>&1 &&
       "$candidate" -c 'import sys; sys.exit(0 if sys.version_info[:2] == (3, 12) else 1)'; then
        verification_python=$(command -v "$candidate")
        break
    fi
done
if [ -z "$verification_python" ]; then
    printf 'Python 3.12 is required. Set TRIAGE_PYTHON to its executable.\n' >&2
    exit 2
fi
verification_run=$(mktemp -d "$PWD/fit2109-unit-check.XXXXXX") || exit 2
verification_project="$verification_run/project"
verification_results="$verification_run/evidence"
mkdir "$verification_project" "$verification_results" || exit 2
"$verification_python" -m zipfile -e "$archive" "$verification_project" || exit 2
if [ -e "$verification_project/.git" ] || [ -e "$verification_project/.venv" ] ||
   [ -e "$verification_project/artifacts" ]; then
    printf 'Archive is not a clean source package: .git, .venv or artifacts found.\n' >&2
    exit 2
fi
"$verification_python" -c 'import datetime,hashlib,json,os,platform,sys; from pathlib import Path; a=Path(sys.argv[1]); r=Path(sys.argv[2]); source=json.loads((Path(sys.argv[3])/"VERIFICATION_SOURCE.json").read_text()); result={"started_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"hostname":platform.node(),"platform":platform.platform(),"python":sys.version,"python_executable":sys.executable,"bootstrap_python_executable":sys.executable,"verification_wrapper_revision":2,"archive_sha256":hashlib.sha256(a.read_bytes()).hexdigest(),"working_directory":sys.argv[3],"clean_extraction":True,"source":source}; (r/"environment.json").write_text(json.dumps(result,indent=2)+"\n")' "$archive" "$verification_results" "$verification_project" || exit 2
bash --version > "$verification_results/bash-version.txt" 2>&1
cp "$0" "$verification_results/verify-clean.sh" || exit 2
printf 'step\tcommand\texit_status\n' > "$verification_results/results.tsv"
cd "$verification_project" || exit 2
export TRIAGE_PYTHON="$verification_python"
verification_exit=0
for step in setup test demo; do
    if bash "scripts/$step.sh" > "$verification_results/$step.log" 2>&1; then
        step_status=0
    else
        step_status=$?
        verification_exit=1
    fi
    printf '%s\tbash scripts/%s.sh\t%s\n' "$step" "$step" "$step_status" >> "$verification_results/results.tsv"
    printf '%s exit: %s\n' "$step" "$step_status"
    tail -n 5 "$verification_results/$step.log"
    if [ "$step_status" -ne 0 ]; then
        break
    fi
    if [ "$step" = setup ]; then
        # Match README's separate commands: the setup override must not force
        # test/demo onto a system interpreter that may have no pip installed.
        unset TRIAGE_PYTHON
        "$verification_project/.venv/bin/python" -c 'import json,sys; from pathlib import Path; p=Path(sys.argv[1]); d=json.loads(p.read_text()); d.update({"python":sys.version,"python_executable":sys.executable,"interpreter_selection":"Project .venv; TRIAGE_PYTHON unset after setup"}); p.write_text(json.dumps(d,indent=2)+"\n")' "$verification_results/environment.json" || { verification_exit=1; break; }
    fi
done
"$verification_python" -c 'import hashlib,json,sys; from pathlib import Path; p=Path(sys.argv[1]); r=Path(sys.argv[2]); source=json.loads((p/"VERIFICATION_SOURCE.json").read_text()); changed=[name for name,digest in source["source_files_sha256"].items() if not (p/name).is_file() or hashlib.sha256((p/name).read_bytes()).hexdigest()!=digest]; (r/"source-integrity.json").write_text(json.dumps({"checked_files":len(source["source_files_sha256"]),"changed_or_missing":changed},indent=2)+"\n"); sys.exit(1 if changed else 0)' "$verification_project" "$verification_results" || verification_exit=1
"$verification_python" -c 'import datetime,json,sys,zipfile; from pathlib import Path; r=Path(sys.argv[1]); status=int(sys.argv[2]); (r/"completion.json").write_text(json.dumps({"finished_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"verification_script_exit":status},indent=2)+"\n"); archive=r.parent/"verification-evidence.zip"; files=sorted(p for p in r.iterdir() if p.is_file()); z=zipfile.ZipFile(archive,"w",zipfile.ZIP_DEFLATED); [z.write(p,p.name) for p in files]; z.close(); print("RESULTS_ZIP="+str(archive))' "$verification_results" "$verification_exit" || exit 2
printf 'VERIFICATION_EXIT=%s\n' "$verification_exit"
exit "$verification_exit"
