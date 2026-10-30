# First Analyser Acceptance Slice

Proposed contract for team review. Tai owns expectations/tests, Ian Bash
processing, and Jason Python classification. The analyser is not implemented.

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
Report missing input without inventing who deleted it or suggesting package
installation. Source-dependent causes remain human checks.

A valid report exits **0**, including failed/unknown jobs; this is separate from
the recorded job status. Readable nonempty logs with insufficient detail produce
`unknown`; invalid inputs follow the exit-2 rule above.

## Run and hand over

```bash
bash scripts/test.sh
TRIAGE_REQUIRE_ANALYSER=1 .venv/bin/python -m unittest discover -s tests -p test_triage_acceptance.py -v
```

Without `scripts/triage.sh`, normal runs skip this acceptance class; required
mode fails. A skip is not acceptance. Once implemented, all eight tests must
pass, and Tai must read the reports for useful, evidence-backed next checks.
Jason reviews expected behaviour; Ian reviews the interface. Their reviews
are not yet recorded.

Then add the other failure categories and duplicate/malformed/truncated/conflict
tests. This slice is not the full MVP. Tai/Ian prepare the separate held-out
logs and key privately, without AI access.
