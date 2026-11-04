# Jason — Tasks

Owner: Python diagnosis and evaluation trial execution.
Tick tasks after completing them; use the [acceptance contract](analyser-acceptance.md).

## Now

- [ ] Review Tai's expected behaviour against the development logs and agree the interface with Ian.
- [x] Implement missing-input classification, grouped traceback evidence and the shared Bash/Python report interface; merged in `1e0f5cb`.
- [ ] Review Tai's two CLI regression checks and three new demo checks in `tests/test_scenario.py`; confirm that wrong diagnoses fail even when the analyser exits zero, and execution failures do not leave a stale success manifest. Agree unknown-stage provenance and traceback evidence boundaries with Ian; record your own findings and decision.

## Implementation and evaluation

- [ ] Read [Tai's 4 November reviews](real-observation.md#tai-demo-and-report-reviews--4-november-2026) and the [preserved evidence](evidence/tai-demo-review-20261104/), then complete your own verification of dependency_failure, missing_module and unknown_failure. Record agreement or corrections; Tai's personal checks do not complete this task.
- [x] Implement the four failure categories plus success/unknown, evidence grouping and next checks; merged MVP includes fix `843cdae`. Independent evaluation remains separate.
- [ ] Make agreed follow-up changes after Ian's review, preserving multiline exceptions, assertion diffs and chains; add an exclusion assertion only if omitting ordinary output becomes an agreed requirement. Address the unknown-case findings: use reliable captured-status evidence and target the next check at the failing command/detailed output without assuming incomplete logs or multiple failures.
- [ ] Confirm all 67 development tests and both 6/6 demo summaries; obtain Ian's rule review. Check the demo validator's outcome/category comparisons; do not use filenames or answer metadata as analyser inputs.
- [ ] Freeze the rules before receiving held-out inputs; execute the frozen evaluation without tuning on its answers.
- [ ] Seek 2–3 classmates for counterbalanced manual/tool trials with unseen matched variants; record accuracy, completion and timeouts. Report author-only trials as exploratory if necessary.

## Finish

- [ ] Contribute implementation/trial evidence to the final report and record a personal demo contribution.
- [ ] Join clean-extraction verification on the unit server; keep fixes/retests separate from original evaluation results.
