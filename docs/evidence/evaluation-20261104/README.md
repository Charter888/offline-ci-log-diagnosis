# Eight-Step Evaluation Evidence

Local backup assembled on 4 November 2026. Start here; detailed records are linked
below. This archive preserves the original evaluation separately from fixes and
the participant comparison. It does not establish final submission or HD eligibility.

## Eight-step index

| Step | Evidence | Recorded status |
|---|---|---|
| 1. Record the frozen version and environment | [Jason's metadata](first-run/execution/environment.txt), original rule hashes and [source provenance](provenance/sources.json) | Jason recorded a clean `7dbfafe628ee1dbab803c31959f03be54da88a77` run, Python 3.12.16, Windows/Git Bash. The freeze-agreement time is not independently evidenced. |
| 2. Prepare 12 new logs | [Original logs](inputs/logs/), [numbered reading copies](inputs/readable/) | Tai supplied 8 supported failures, 2 healthy cases and 2 unknown cases. Original input hashes are retained. |
| 3. Prepare the answer key before scoring | [English answer key](inputs/answer_key_reviewed.csv); original draft in the sealed source archive | Expected fields and required-line lists are unchanged. English explanatory text is a translation, not a revised key. |
| 4. Independently review the answers | The reviewed key's `verifier` column; exact reviewed CSV in [source-records.zip](provenance/source-records.zip) | All 12 rows record Ian Zhang's verification on 4 November 2026. |
| 5. Run and score the first evaluation | [Original reports/results](first-run/execution/), [English score snapshot](first-run/scoring.csv) | Original results retained; owner review Accepted by Tai Chen. |
| 6. Compare manual and tool-assisted work | [Translated participant records](trials/records.md), [36 scored responses](trials/scoring.csv), [comparison](trials/comparison.md), [provided tool reports](trials/tool_reports/) | Three external classmates; actual timing and live execution confirmed by Tai. Tool version `0bcd6a4`. |
| 7. Analyse failures and retest fixes separately | [Evidence fix](retests/evidence-retest/), [next-check fix](retests/next-check-retest/), [versioned rules](provenance/code/) | Evidence coverage and three next checks fixed. These runs use disclosed inputs and are development retests. Tai accepted the reports and revised advice. |
| 8. Archive evidence and incorporate it in the report | This folder, [integrity manifest](SHA256SUMS.txt), [English analysis](trials/comparison.md) | Local archive complete. Incorporation into the submitted report remains a separate task. |

## Results to keep separate

- **First run (`7dbfafe`):** supported classification 8/8, healthy 2/2, unknown
  2/2; 114/114 accurate cited lines, 54/77 required lines covered, 0/12 complete
  evidence lists, and next-check score 9/12. The proposal targets are separate:
  at least 7/8 supported, 2/2 healthy and 2/2 unknown; no pooled threshold replaces them.
- **Evidence fix (`dee8616`):** 77/77 required lines, 12/12 complete lists and
  181/181 accurate citations. All 85 development tests and both 6/6 demo checks pass.
- **Next-check fix (`0bcd6a4`):** only the three reported suggestions change;
  other report content stays identical. All 94 tests and both 6/6 demo checks pass.
- **Three-person comparison:** manual mean 63.72s; tool-assisted mean 48.06s.
  The observed difference is 15.67s (24.59%). Both methods classify 18/18 tasks
  correctly. Predefined four-part evidence completeness is 8/18 versus 17/18.
  This is a small descriptive study with method orders split 2:1.

## Translation and source preservation

The main reading copies are English. ChatGPT translated the supplied Chinese
answer explanations, participant responses/feedback and scoring notes after data
collection. It did not create these participant answers or timings. Participant
errors, numeric grades, frozen expected fields and required-line references remain
unchanged. The first-run CSV is a static snapshot of the owner-reviewed workbook.

`provenance/source-records.zip` seals the exact original Chinese source documents,
reviewed key, owner-reviewed workbook and original `run-1.rar`. These are retained
for audit rather than duplicated as parallel reading documents. Source hashes and
translation boundaries are in `provenance/sources.json`; external originals were
not edited. The source index and retest summaries use filenames for the redacted personal paths. The original trial summary is preserved inside the ZIP; its description
of post-fix results as independent holdout results is corrected in the English analysis.

The first-run rule snapshot is reconstructed from equivalent local files with
Windows CRLF and matches all four hashes in Jason's manifest. It is not a recovered
copy of his entire reported commit. His original batch-driver script was not supplied.

## Integrity and replay

From this folder, check every archived file on macOS:

```bash
shasum -a 256 -c SHA256SUMS.txt
```

On Linux, use `sha256sum -c SHA256SUMS.txt`. With Python 3.12 available, replay a
corrected diagnostic directly from the archived rule snapshot:

```bash
TRIAGE_PYTHON=python3.12 bash provenance/code/next-check-fix/scripts/triage.sh inputs/logs/case06.log
```

This reads only the selected log. Compare the report body with the saved report;
the displayed input path can differ. Replay does not reproduce human timings or
make the exposed logs unseen again. See the [unit-server record](../unit-server-20261105/README.md)
and [Jason's scoped peer review](../../real-observation.md#consolidated-review--groups-b-e--5-november-2026) for the candidate check
and independent review of the scoring and interpretation.
