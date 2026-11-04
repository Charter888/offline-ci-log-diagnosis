# First Analyser Acceptance Slice

Contract for the shared Bash/Python analyser's `triage.sh` entry point. Tai owns
expectations/tests, Ian Bash processing, and Jason Python classification.
Named member reviews remain pending.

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

The broader MVP regression suite is in `tests/test_analyser.py`; this slice
checks only the interface behaviours above. Tai/Ian prepare the separate
held-out logs and key privately, without AI access.
