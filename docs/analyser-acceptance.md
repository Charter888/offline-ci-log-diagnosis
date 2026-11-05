# Analyser Acceptance and Consolidated Member Review

Contract for the shared Bash/Python analyser's `triage.sh` entry point. Tai owns
expectations/tests, Ian Bash processing, and Jason Python classification.
Tai's six scoped checks and consolidated Group A are recorded in
`real-observation.md`. [Jason's B–E review](real-observation.md#consolidated-review--groups-b-e--5-november-2026) records the separate non-owner acceptance.

## Interface

```bash
bash scripts/triage.sh /path/to/input.log
```

Run offline with Python 3.12 and standard tools, from any working directory,
including paths with spaces. Diagnose only the supplied log, without using its
filename, case definitions, manifests or answer keys. Never change the input.

Print these labels exactly once; next-check wording is free text:

```text
Outcome: failed
Category: file_or_configuration
Stage: test
Command: python -m unittest discover -s tests -v
Evidence:
L12: $ python -m unittest discover -s tests -v
Next check: Check the configured input path and whether the file exists.
```

The example abbreviates evidence: the real report must also contain the complete
traceback and final status. `Outcome` is `success`, `failed` or `unknown`;
unavailable command/stage is `unknown`. Omit `$ ` from the Command field.

## Acceptance checks

Use familiar [OBS-002 raw development logs](evidence/obs-002/raw/), not held-out
data. Formatting variants are test transformations, not new executions.

| Input | Expected result and evidence |
| --- | --- |
| Missing-input content | failed; file_or_configuration; test; recorded unittest command. Original snapshot: command L12, traceback L18–28, final failure L38. Suggest checking configuration/path/file existence. |
| Same bytes, different filenames | Identical diagnostic fields and evidence, even when named `healthy.log`. |
| ANSI/CR formatting variant | Same category/context; evidence maps to the variant's original LF lines. |
| Healthy content | success; success; test; recorded unittest command. Cite `OK` and `Job succeeded`; informational `ERROR` is not a fault. |
| Unknown-failure content | failed; unknown; test; unknown command. Cite nonzero status and request detailed command output. |
| Missing path, directory, empty file | Exit 2; explain on stderr; no diagnosis report. |

Number original LF lines **before** cleaning ANSI/CR; preserve traceback
indentation. Cite each line once, in source order, as `L<number>: <content>`.
Keep all nonempty traceback lines from header through exception together.
Section markers alone prove neither per-section exit codes nor skipped stages.
Evidence also retains the enclosing start markers, unittest result/header/count
lines and pip index/link settings for the selected operation, not unrelated
commands' output. Marker metadata stays separate from its visible text after a
CR reset; both retain the same original LF number. The local `LOG_ORIGIN`
preamble is retained when present. Sparse unknown reports include up to three
recent non-status output lines as context, without inferring a stage or cause
from those lines alone.
Next checks distinguish a missing imported name from a missing module, and
target a supported timeout symptom without promoting it to a new category.
Sparse unknown failures request the command echo and detailed output. An exit
137 summary without diagnostic details prompts termination/resource checks;
it does not prove an out-of-memory kill. Stale, echoed or conflicting signals
must not select a specific next check for the final failure.
Report missing input without inventing who deleted it or suggesting package
installation. Source-dependent causes remain human checks.

A valid report exits **0**, including failed/unknown jobs; this is separate from
the recorded job status. Readable nonempty logs with insufficient detail produce
`unknown`; invalid inputs follow the exit-2 rule above.

## Run and hand over

```bash
TRIAGE_REQUIRE_ANALYSER=1 bash scripts/test.sh
```

Required mode rejects a missing entry point instead of skipping acceptance.
All acceptance checks must pass, and Tai must read the reports for useful,
evidence-backed next checks. Jason reviews expected behaviour; Ian reviews the
interface. Their reviews are not yet recorded. The earlier MVP user acceptance
does not establish review of this integrated interface.

The broader MVP regression suite is in `tests/test_analyser.py`; the original
slice checks only the interface behaviours above. The independently prepared
evaluation has now been archived separately. Replaying its disclosed inputs is
a development check, not a new held-out run.

## One consolidated review session

Tai has [completed A](real-observation.md#consolidated-review--group-a--5-november-2026).
Jason completed B-E on 5 November 2026. See [Jason's B–E review](real-observation.md#consolidated-review--groups-b-e--5-november-2026) for
his decisions and limits. He reused Tai's saved
[shared run](evidence/consolidated-review-20261105/shared-run/) and performed
the additional checks recorded there. Both reviews took place after integration.

### Shared execution, once

The recorded shared run is complete. If a rerun is needed, use a fresh output
folder and follow README setup from the repository root:

```bash
mkdir -p artifacts/manual-review
review_out=$(mktemp -d "$PWD/artifacts/manual-review/session.XXXXXX")
git rev-parse HEAD > "$review_out/version.txt"
git status --short > "$review_out/worktree.txt"
bash scripts/setup.sh
```

Stop and investigate if setup fails. Use the new project environment for tests;
do not keep forcing a bootstrap interpreter after setup.

```bash
TRIAGE_REQUIRE_ANALYSER=1 bash scripts/test.sh > "$review_out/tests.txt" 2>&1
printf 'test_exit=%s\n' "$?" | tee "$review_out/test.exit"
tail -n 4 "$review_out/tests.txt"
bash scripts/demo.sh > "$review_out/demo.txt" 2>&1
printf 'demo_exit=%s\n' "$?" | tee "$review_out/demo.exit"
tail -n 3 "$review_out/demo.txt"
```

At application version `d87c3c5`, expect 94 tests with OK, test/demo exit 0,
and both 6/6 demo summaries. Fresh scenario logs, reports and job exits are in
`artifacts/logs/`. Expected scenario exits are not analyser execution failures.
Passing commands alone do not complete the source/output checks below.

### Five groups, no duplicate assignments

| Group and reviewer | Inspect and decide |
|---|---|
| **A. Rule boundaries — Tai; owners Jason/Ian** | Compare `_contexts`/`_failures` in `src/analyser.py` with malformed-marker, truncated-log, chained-exception and assertion-diff fixtures in `tests/test_analyser.py`. Check Ian's `923d103`, `83f8900`, `02d86d7` against later-command/echo/cleanup regressions. Missing context must not borrow an earlier cause; complete chains stay one failure. Tai's `f007a48` belongs to D. His six recorded checks need not be repeated. |
| **B. Scenario provenance — Jason; owner Tai** | Compare `scripts/run_case.sh` with fresh dependency_failure, missing_module and unknown_failure logs, `.exit` files and reports. Check offline pip, temporary-only module deletion, actual exit 7 versus the preprinted hint, and source-preservation assertions. Jason's earlier three-case verification remains recorded. |
| **C. Tests/demo — Jason; owner Tai** | Inspect `tests/test_triage_acceptance.py` and the three `DemoTests` in `tests/test_scenario.py`. An always-success fake returning 0 must fail diagnosis validation; analyser exit 2 must propagate and remove a stale manifest. Read the assertions and confirm test mutations affect temporary copies. |
| **D. Fixes — Jason; owner Tai** | Read `git show f007a48`, `git show dee8616`, `git show 0bcd6a4` and their regressions. Compare preserved reports with the reviewed key: LF references/required evidence, case06 timeout, case10 unavailable symbol and case12 sparse exit 137. Advice must not invent a cause, installation need or OOM. |
| **E. Interpretation — Jason; owner Tai** | Follow the [evaluation index](evidence/evaluation-20261104/README.md). Recalculate numbers below; inspect first-run errors, case06/10/12 advice, P2 case12, P3 case06 and evidence-completeness grading against original reports/responses. Record inspected rows and distinguish numeric from semantic checks. Compare the [server record](evidence/unit-server-20261105/README.md) with both attempts, wrapper correction and candidate identity. |

For E's numeric check, use the project Python below; on Windows/Git Bash replace
`.venv/bin/python` with `.venv/Scripts/python.exe`. This recalculates supplied
CSV numbers, not semantic correctness or the truth of participant timing.

```bash
.venv/bin/python - <<'PY'
import csv, statistics
from pathlib import Path
root = Path('docs/evidence/evaluation-20261104')
with (root / 'first-run/scoring.csv').open(encoding='utf-8', newline='') as f:
    first = list(csv.DictReader(f))
print('First run: full lists, next checks, covered/required lines:',
      sum(int(r['evidence_ok']) for r in first), sum(int(r['next_check_ok']) for r in first),
      sum(int(r['covered_count']) for r in first), sum(int(r['required_count']) for r in first))
with (root / 'trials/scoring.csv').open(encoding='utf-8', newline='') as f:
    trials = list(csv.DictReader(f))
means = {}
for method in ('manual', 'tool'):
    group = [r for r in trials if r['method'] == method]
    means[method] = statistics.mean(float(r['time_sec']) for r in group)
    print(method, 'n/mean/complete:', len(group), round(means[method], 2),
          sum(int(r['evidence_full_4parts']) for r in group))
print('Observed reduction %:', round(100 * (1 - means['tool'] / means['manual']), 2))
PY
```

Expect original **0/12** full lists, **9/12** next checks, **54/77** required
lines; manual/tool **18** responses each, means **63.72s/48.06s**, four-part
completeness **8/18 / 17/18**, reduction **24.59%**. The later **77/77** retest
and secondary full-line measure **2/18 / 16/18** remain separate. Three people
are not 36 independent subjects; original errors stay preserved after fixes.

### Record one result per reviewed group

Send findings together or add them to `real-observation.md`; no new report is
needed. Use this compact template for A and for each of B-E actually checked:

```text
Date / code commit / relevant working-copy changes:
Reviewer / group / activity owner:
Commands, source sections and case/participant IDs actually inspected:
Observed results and findings (including any discrepancy):
Decision: Accepted / Modified / Rejected, with its specific scope:
Remaining limitations or unchecked outputs:
Evidence files:
```

Archive the actual terminal/source evidence when recording the decision. Update
only the corresponding existing AI activity and member task; unreviewed groups
remain open. If a check finds a defect, preserve its failing result, make the
smallest justified fix and label any rerun separately. No review is pre-signed.
