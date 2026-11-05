# Jason — Tasks

Owner: Python diagnosis and evaluation trial execution. Status reconciled on
5 November 2026 against merged `f3003c0` and preserved evidence. Use the
[acceptance contract](analyser-acceptance.md). Team results do not substitute for
Jason's personal review of another member's work.

## Completed

- [x] Integrate the AI-assisted four-category analyser, success/unknown handling, grouped evidence and shared Bash/Python report interface; MVP merged in `1e0f5cb`, including `843cdae`.
- [x] Reproduce and verify healthy, missing-input and assertion-failure scenarios, including controlled causes and source preservation, as recorded in the [member observations](real-observation.md).
- [x] Execute and supply the clean `7dbfafe` first run on 12 evaluation logs under Python 3.12.16; preserve reports, metadata and original failures in the [evaluation archive](evidence/evaluation-20261104/README.md). Metadata identifies the run version, not the time of the team's prior freeze agreement.
- [x] Correct author attribution for earlier personal-email commits through the merged `.mailmap`; later recorded work uses the Monash author address. Mapping does not rewrite historical commit bytes.

The team's three-classmate comparison is complete, with actual timing and live
tool execution. Current development verification is 94 tests and both 6/6 demo
checks, including a [successful unit-server run by Tai](evidence/unit-server-20261105/README.md).
These replace the old 67-test target and request to recruit participants; they
do not establish Jason's personal checks or ownership of every trial activity.

## Remaining

- [ ] Review Tai's acceptance/demo/regression checks and record a non-owner decision: wrong diagnoses must fail even with CLI exit 0; analyser failures must not leave stale success manifests. Agree the integrated interface and unknown-stage/traceback boundaries with Ian.
- [ ] Personally verify dependency_failure, missing_module and unknown_failure using [Tai's preserved findings](real-observation.md#tai-demo-and-report-reviews--4-november-2026); record agreement or corrections. Distinguish the fixed pre-execution status note from actual captured command output. Make further code changes only for confirmed defects; existing evidence/next-check fixes are already merged.
- [ ] Contribute implementation rationale and the actual evaluation/trial role to report Sections 2 and 5. The batch driver for the original run is not in master; decide whether to review/merge `feature/jason-heldout-runner` or document the actual replay method. Do not present a rerun as the original evaluation or reconstruct an unrecorded freeze date.
- [ ] Check final submission contents with the team, record the personal on-camera contribution for the <=5-minute video, and complete individual FeedbackFruits.
