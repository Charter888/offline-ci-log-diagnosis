# Ian — Tasks

Owner: research, Bash processing and aggregate evaluation analysis.
Tick tasks after completing them; use the [acceptance contract](analyser-acceptance.md).

## Now

- [ ] Review the updated `scripts/demo.sh` and run the complete demo: expect 6/6 scenario and 6/6 diagnosis checks. Check Bash handling of expected nonzero case exits, analyser failures and stale manifests; record your own findings and review decision.
- [ ] Review the merged CLI/report interface with Tai and Jason, including the Bash-to-Python handover format.
- [ ] Review the implemented Bash input validation, LF numbering, ANSI/CR cleanup and section/command extraction.
- [ ] Confirm input preservation, quoted paths, offline execution and input-error statuses through personal checks.

## Implementation and evaluation

- [ ] Review the merged Bash/Python integration with Jason and have Tai review subsequent Bash changes.
- [ ] Handle malformed/truncated markers and uncertain context without inventing exit statuses or skipped stages.
- [ ] Review Jason's classification rules and supporting development evidence.
- [ ] Read [Tai's 4 November reviews](real-observation.md#tai-demo-and-report-reviews--4-november-2026) and the [preserved evidence](evidence/tai-demo-review-20261104/). Independently reproduce unknown_failure and verify the actual command/exit status with Jason; review the fixed note printed before execution and agree reliable Stage evidence. Tai's checks do not complete your review.
- [ ] Agree the traceback evidence boundary with Jason, including ordinary follow-up output, multiline exceptions, assertion diffs and chains; review Tai's two added CLI regression checks.
- [ ] Independently verify Tai's privately prepared 12 held-out logs/key without AI; freeze them before evaluation and keep them from Jason during tuning.
- [ ] Analyse aggregate results, document limitations and verify official sources for the final comparison. Share only permitted aggregates with AI; have Tai check the interpretation.

## Finish

- [ ] Contribute Bash/research/analysis evidence to the final report and record a personal demo contribution.
- [ ] Coordinate the documented clean-extraction setup/test/demo check on the unit server with the team.
