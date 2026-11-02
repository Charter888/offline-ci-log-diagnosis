# Jason — Tasks

Owner: Python diagnosis and evaluation trial execution.
Tick tasks after completing them; use the [acceptance contract](analyser-acceptance.md).

## Now

- [ ] Review Tai's expected behaviour against the development logs and agree the interface with Ian.
- [x] Implement missing-input classification, grouped traceback evidence and the shared Bash/Python report interface; merged in `1e0f5cb`.
- [ ] Review Tai's two added CLI regression checks and agree unknown-stage provenance and traceback evidence boundaries with Ian.

## Implementation and evaluation

- [ ] Complete member verification of dependency_failure, missing_module and unknown_failure; preserve genuine findings and execution evidence.
- [x] Implement the four failure categories plus success/unknown, evidence grouping and next checks; merged MVP includes fix `843cdae`. Independent evaluation remains separate.
- [ ] Make any agreed follow-up changes after Ian's review, preserving multiline exceptions, assertion diffs and chains; add an exclusion assertion only if omitting ordinary output becomes an agreed requirement. Improve generic next-check wording if agreed.
- [ ] Confirm all 64 development tests and obtain Ian's rule review; do not use filenames or answer metadata as diagnostic inputs.
- [ ] Freeze the rules before receiving held-out inputs; execute the frozen evaluation without tuning on its answers.
- [ ] Seek 2–3 classmates for counterbalanced manual/tool trials with unseen matched variants; record accuracy, completion and timeouts. Report author-only trials as exploratory if necessary.

## Finish

- [ ] Contribute implementation/trial evidence to the final report and record a personal demo contribution.
- [ ] Join clean-extraction verification on the unit server; keep fixes/retests separate from original evaluation results.
