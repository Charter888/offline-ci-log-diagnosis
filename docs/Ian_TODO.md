# Ian — Tasks

Owner: research, Bash processing and aggregate evaluation analysis. Status
reconciled on 5 November 2026 against merged `f3003c0` and preserved evidence.
Use the [acceptance contract](analyser-acceptance.md). Check off personal reviews
only after recording the actual findings and decision.

## Completed

- [x] Submit command-attribution and echoed-error fixes with regression coverage in MR !7 (`923d103`, `83f8900`, `02d86d7`), now merged. Tai's compound-command follow-up `f007a48` is a separate contribution.
- [x] Independently verify all 12 evaluation answers on 4 November 2026. The [reviewed key](evidence/evaluation-20261104/inputs/answer_key_reviewed.csv) records Ian's verification in every row.

The team's first-run evaluation, participant comparison and successful unit-server
run are complete; see the [evaluation](evidence/evaluation-20261104/README.md)
and [server](evidence/unit-server-20261105/README.md) records. Tai executed the
server run; this does not establish a separate run or acceptance by Ian.

## Remaining

- [ ] Complete personal Bash/interface and rule review with Jason: normalisation, original LF references, input preservation, quoted paths, invalid inputs, uncertain markers/statuses, traceback boundaries and unknown-stage provenance. Include the three unreviewed scenario reproductions and [Tai's findings](real-observation.md#tai-demo-and-report-reviews--4-november-2026); record which checks were actually done.
- [ ] Review the AI-assisted demo/tests and evidence/next-check fixes, including expected nonzero scenario exits, wrong-diagnosis rejection and stale-manifest handling. Record version, evidence, decision and remaining risks in the existing AI activity; passing the suite does not itself complete this review.
- [ ] Check the supplied first-run scores, semantic evidence/next-check grades and [aggregate interpretation](evidence/evaluation-20261104/trials/comparison.md) against the preserved data. Retain limitations and first-run/retest separation; have Tai check any new interpretation. Complete the report's research/Bash/analysis contribution with verified sources.
- [ ] Check final delivery and identity details: the report currently omits the initial `i` from `izha0007@student.monash.edu`; two earlier commits still use GitHub noreply attribution, unlike later Monash-address commits. Resolve attribution transparently without inventing contributions or rewriting shared history just for appearance. Check the final package against the server record, record the personal on-camera contribution for the <=5-minute video, and complete individual FeedbackFruits.
