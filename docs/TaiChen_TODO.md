# Tai Chen — Tasks

Owner: scenarios, tests and evaluation scoring. Tick tasks after completing them.
Use the [acceptance contract](analyser-acceptance.md) for interface details.

## Now

- [x] Prepare the first-slice contract and eight development acceptance tests.
- [x] Read the proposed contract.
- [ ] Agree the interface with Ian and Jason and review their changes through MRs.

## Implementation and evaluation

- [x] Run the implementation checks: on 2 November 2026, Tai reported 62 tests passing and supplied missing-input, healthy and unknown report outputs.
- [x] Personally review the three report outputs: Tai supplied source-line checks, category reasoning, next checks and limits on 2 November 2026; agreed with all three outcomes/categories and raised unknown-stage provenance and traceback-boundary concerns. See the [review record](real-observation.md#analyser-report-review--2-november-2026). These familiar cases are development checks, not held-out or efficiency results.
- [ ] Review implemented coverage for all six development cases, duplicate evidence, malformed/truncated/conflicting logs and source preservation; add only missing checks and complete Bash peer review.
- [ ] Privately author 12 held-out logs and an answer key without AI: eight supported failures, two healthy and two unknown. Have Ian verify them; keep them from Jason until rules are frozen.
- [ ] Score the frozen run and paired trials against the key; retain original errors, timeouts and separate retest results.

## Finish

- [ ] Contribute scenario/test/evaluation evidence to the final report, peer-review relevant AI-assisted work, and record a personal demo contribution.
- [ ] Join clean-extraction verification on the unit server and check final submission contents.
