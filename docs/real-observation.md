# Team Workflow Observation Record

Each record represents an actual observation. Retain project, commit, and job provenance, and clearly identify injected faults.
OBS-002 records completed local command execution; OBS-001 retains a historical runner-availability inspection, excluded from pain-point validation. Tai has completed manual, untimed log investigation of three cases. Jason has completed verification and final decisions for all three: healthy, missing input and assertion failure. His checks include fresh execution of each case, source inspection of both failures, calculation for the assertion case and original-file preservation checks for missing input. Actual execution alone does not establish a developer pain point or improvement from the future analyser.

## Consolidated review — Group A — 5 November 2026

- Reviewer/operator: Tai Chen. Application code: `d87c3c5`; branch `TaiChen-consolidated-review` had documentation-only edits. Tai executed the commands, compared outputs with the referenced development tests/source and supplied his decisions. ChatGPT supplied the commands/fixture harness and consolidated the record. The eight fixtures reproduce existing tests; they are not new job executions or held-out inputs.
- Shared execution: Tai reported setup exit 0. Captured output records all 94 tests passing in 5.122s, test/demo exit 0 and both 6/6 demo summaries. He additionally reported 35 regression tests passing without skips; no separate invocation/log was supplied for that subset. The captured full-suite result remains the primary automated record.
- Evidence: [eight inputs and reports](evidence/consolidated-review-20261105/group-a/), [shared test/demo output and six fresh scenarios](evidence/consolidated-review-20261105/shared-run/), [session provenance](evidence/consolidated-review-20261105/session.json) and [checksums](evidence/consolidated-review-20261105/SHA256SUMS.txt). The archived copies mask personal account names in paths. Outputs and source references match Tai's supplied results. Setup and individual CLI exit statuses are attributed to his terminal output, not fabricated exit files.

| Development case | Tai's finding and accepted behaviour |
|---|---|
| malformed-marker | Final failure remains known; category/stage/command are unknown. The invalid timestamp cannot establish install context. Tai checked the context reset and unreliable-context limitation. |
| truncated | Outcome/category are unknown without a final status. A valid test marker, unittest command and complete observed exception remain available as context/evidence. Both missing-completion limitations are present. |
| chained | Both exceptions, traceback segments and the connecting phrase remain one import failure in test context. Tai checked the chain flag and final-exception classification. |
| assertion-diff | The +/- differences remain evidence for a test assertion. The unittest command is retained; the plus line is not a command prompt. |
| echoed-error | A literal echo of pip-error text is excluded as a failure signal; the completed job remains success. |
| later-command | The final job fails, but its cause/command remain unknown; an earlier tolerated missing-file exception is not assigned to the later command. |
| confirmed-cleanup | An eligible cleanup command with explicit status 0 and no conflicting error leaves the original unittest missing-file diagnosis intact. |
| unconfirmed-cleanup | Printed completion text alone does not confirm a command exit. Final failure stays known while category/stage/command become unknown, retaining the earlier exception evidence. |

- Decision: **Accepted for Group A's exercised behaviours.** Tai explicitly accepted the cleanup distinction and reported no defect requiring a fix. All eight supplied CLI invocations returned 0, meaning a report was generated; their job outcomes remain separate.
- Scope: This checks Jason/Ian-owned rule behaviour after integration. It does not establish earlier pre-merge review or a complete code audit. Jason separately checked the Tai-owned work in [Jason's B–E review](real-observation.md#consolidated-review--groups-b-e--5-november-2026).

## Consolidated review — Groups B-E — 5 November 2026

Jason Huang reviewed Tai-owned work after integration on a clean checkout of
`TaiChen-consolidated-review` at `15d7001`. Its application, scripts and tests
match `d87c3c5`. He compared source and tests against Tai's saved
[shared run](evidence/consolidated-review-20261105/shared-run/), whose worktree
record lists five documentation edits. These findings come from Jason's
review supplied by Tai. Jason's independent check scripts are not archived.

| Group | Jason's findings and scoped decision |
|---|---|
| B · Scenario provenance | **Accepted.** Checked the runner, source-preservation test and saved logs, exits and reports for dependency failure, missing module and unknown failure. Exits were 1/1/7. Logs support the categories and stages, and the unknown case leaves its command unknown. The runner uses a temporary copy and a cleanup trap. The pip echo omits `--no-deps`, `--no-cache-dir` and `--disable-pip-version-check`. The source-preservation test excludes dependency failure. That case uses the selected Python environment and relies on the intentionally unavailable package and `--no-index`. Jason's earlier healthy, missing-input and assertion reviews are recorded below. |
| C · Tests and demo | **Accepted.** Read the acceptance tests, all three demo tests, demo script and scenario validator. The real demo checks pass 6/6. An always-success fake gives exit 1 and 1/6 diagnoses. An analyser exit 2 propagates and removes the stale manifest. Both mutations use temporary copies. The demo's diagnosis comparison covers outcome and category. The acceptance tests separately cover original line references, traceback evidence, unknown and invalid input. |
| D · Fixes | **Accepted.** Inspected `f007a48`, `dee8616`, `0bcd6a4` and regressions. Removing the shell-control guard in a temporary copy caused six regression assertions to fail. Across 12 cases, Jason independently confirmed first-run citation accuracy 114/114, required coverage 54/77 and complete lists 0/12. The evidence retest gave 181/181, 77/77 and 12/12. Only case06/10/12 advice changed in the next-check retest, with no OOM conclusion from exit 137. These are development retests on disclosed cases. Jason requested removal of personal paths from retest metadata. |
| E · Evaluation and server evidence | **Accepted.** Independently scored all 12 first-run classifications (8/8, 2/2, 2/2), checked case06/10/12 next-check scores and recalculated the CSV summaries. Manual/tool means were 63.72s/48.06s across 18 tasks each (24.59% observed reduction), with four-part evidence completeness 8/18 and 17/18. Inspected only P2 case12 (stage) and P3 case06 (strict vs tolerant command scoring) from the 36 raw participant responses. Confirmed the study limits and the server archive checksums. The second clean extraction passed setup/test/demo with 94 tests, both 6/6 demo checks and 222 unchanged source files. The verified artifact was the candidate ZIP. |

Evidence: [evaluation archive](evidence/evaluation-20261104/README.md) and
[unit-server record](evidence/unit-server-20261105/README.md). The decisions
cover the stated checks on this version and were made after integration.

## Tai Bash and interface review — 5 November 2026

- Reviewer and version: Tai Chen executed the commands locally against application code `3e6b3d6` and supplied terminal output and his own findings. Initial checks used a clean checkout; later documentation-only edits on `TaiChen-bash-review` did not change the application/scripts/tests. ChatGPT supplied the commands and formatting variants and consolidated this record; it did not execute these checks for Tai.
- Evidence: [terminal excerpts](evidence/tai-bash-review-20261105/terminal-excerpts.txt), the original-byte [formatting fixture](evidence/tai-bash-review-20261105/formatting-input.log), [full diagnostic report](evidence/tai-bash-review-20261105/missing-input.report.txt), [pre-run input hash](evidence/tai-bash-review-20261105/original-input.sha256) and [archive checksums](evidence/tai-bash-review-20261105/SHA256SUMS.txt). Excerpts are transcribed from supplied output, not a captured combined session. The familiar input is the existing OBS-002 missing-input log; the small formatting fixture is not a job execution or held-out case.

| Check | Tai's observed result |
|---|---|
| Original LF references | The command, traceback header and exception at L12/L18/L28 retain their exact line numbers and text after normalisation. |
| ANSI/CR/section decoding | Four physical LF lines remain four numbered records. The start marker retains section `test` and visible text `Running tests`; colour codes disappear; a progress line retains `progress 100%`. The fixture filename contains a space. |
| Full CLI, paths and input bytes | Invocation from `/private/tmp` with a spaced input filename produces `failed / file_or_configuration / test` and the recorded unittest command. CLI exit is 0; the pre-run SHA-256 check returns OK. The input copy matches the archived original. |
| Invalid inputs | A nonexistent path, directory and empty file each produce an explicit invalid-input message and exit 2. Tai observed no diagnostic fields. stdout/stderr were not captured separately. |
| Unknown-stage attribution | Removing the authored status-7 hint leaves `failed / unknown`, with Stage and Command both `unknown` and CLI exit 0. Tai confirmed that the remaining section markers were not used to guess a failed stage. The [input variant](evidence/tai-bash-review-20261105/unknown-without-hint.log) is preserved; report output is transcribed in the excerpts. |
| Traceback follow-up boundary | Inserting one ordinary line after the exception preserves traceback L18-L28 and shifts final status to L39 without changing diagnosis; CLI exit is 0. The [variant](evidence/tai-bash-review-20261105/traceback-follow-up.log) and [report](evidence/tai-bash-review-20261105/traceback-follow-up.report.txt) retain adjacent ordinary output at L29 and a blank at L30. Tai accepted this small surplus as not impairing clarity or required evidence. |

- Decision: Accepted within these six exercised check groups, including the observed traceback surplus. Preserve the current implementation for this case; this is an explicit evidence-inclusion tradeoff, not a claim that only traceback lines are cited. A report's exit 0 is distinct from the diagnosed job's failure status. The hash comparison establishes unchanged input bytes for the checked missing-input run.
- Remaining scope: This is a post-integration development check, not evidence of earlier pre-merge checking or a complete source audit. Malformed/truncated markers, other uncertain-status combinations, chained/multiline exception boundaries and full-suite adequacy were not personally reviewed in this round. Tai is the planned Bash checker for Jason's analyser activity; checks of Tai-owned follow-up changes are owner checks and do not complete Ian/Jason's non-owner reviews.

## Tai demo and report reviews — 4 November 2026

- Reviewer and source: Tai Chen supplied the complete-demo summary, report outputs and original-file command output in chat and confirmed that he would undertake these checks. AI assisted with interpretation and preparing this record. These were familiar, untimed development checks.
- Version: local `03eb1b2` with uncommitted end-to-end demo, checker and regression-test changes. Tai reported `Scenario checks: 6/6 passed` and `Diagnosis checks: 6/6 passed`; these are automated development checks, not held-out accuracy or measured benefits.
- Evidence checked by Tai: `sed -n '8,10p;15p' artifacts/logs/dependency_failure.log` reproduced the report's command at L8, pip errors at L9-L10 and final failure at L15. `cat artifacts/logs/dependency_failure.exit` returned `1`.
- Decision: Accepted for the log-supported `failed` outcome and `dependency_installation` category. The report names Stage `install`; section-marker boundaries, the actual script invocation and fault-setting source were not separately inspected in this step. `--no-index` disables package indexes, so these errors alone do not establish a network failure or general unavailability on a public index.
- Next check: Inspect the pip command, requested version, package availability and index settings. The report's build-error advice is generic; this log does not show a build failure.
- Preserved evidence: [raw log](evidence/tai-demo-review-20261104/dependency_failure.log), [captured exit](evidence/tai-demo-review-20261104/dependency_failure.exit), [report](evidence/tai-demo-review-20261104/dependency_failure.report.txt) and [checksums](evidence/tai-demo-review-20261104/SHA256SUMS.txt). The files were archived after confirming that their relevant lines and exit matched Tai's supplied output; earlier OBS-002 evidence is unchanged.
- Scope: This records Tai's completed check only. It does not complete Ian's or Jason's assigned reviews, constitute a non-owner check of Tai's AI-assisted work, or change the existing team task allocation.

### Missing-module follow-up — Tai Chen

- Log check: Tai compared the report with original L10-L12, L18-L31 and L35-L40 and checked the captured exit `1`. The unittest command, test-module import wrapper, traceback ending in `ModuleNotFoundError: No module named 'report_format'`, error summary and final failure agree. Decision: Accepted for `failed / import_failure / test`. Evidence: [raw log](evidence/tai-demo-review-20261104/missing_module.log), [captured exit](evidence/tai-demo-review-20261104/missing_module.exit), [report](evidence/tai-demo-review-20261104/missing_module.report.txt) and the shared [checksums](evidence/tai-demo-review-20261104/SHA256SUMS.txt).
- Source check: Tai supplied `grep -nE` output showing temporary-directory creation at `run_case.sh` L16, project copying at L18, deletion of `$case_work/report_format.py` at L34 and the import at `report.py` L9. His `ls -l` output confirmed the original `scenario/csv-report/report_format.py` still exists. These checks identify a controlled deletion of a local module in the temporary copy; installing a third-party package is not the appropriate remedy.
- Post-case normal run: Tai reported `.venv/bin/python scenario/csv-report/report.py` returning `{"items": 6, "rows": 3, "total": "13.00"}` and exit `0`. This confirms that the normal application remained runnable; no before/after file-hash comparison was performed in this step.
- Preservation and scope: The current raw log, exit and report were archived after matching them to Tai's supplied output. This is Tai's personal development review under the scope above; no additional review by Ian or Jason is claimed.

### Unknown-failure follow-up — Tai Chen

- Log check: Tai supplied original L10-L16 and the captured exit `7`, matching the report's L11 note and L16 final failure. Accepted: `failed / unknown`, with `Command: unknown` because the log does not echo the command or provide an informative cause. Evidence: [raw log](evidence/tai-demo-review-20261104/unknown_failure.log), [captured exit](evidence/tai-demo-review-20261104/unknown_failure.exit), [report](evidence/tai-demo-review-20261104/unknown_failure.report.txt) and shared [checksums](evidence/tai-demo-review-20261104/SHA256SUMS.txt).
- Source check: Tai supplied `run_case.sh` L61-L66. L62 prints a fixed status-7 note before L63 executes `bash -c 'exit 7'` and captures its status. The observed exit really is `7`; the earlier note itself is not command output or a dynamically captured result. Source inspection identifies the controlled shell exit, while the log alone leaves the command unknown.
- Stage and follow-up findings: `Stage: test` is consistent with this script, but depends on the authored hint; this check does not establish robust stage inference for other logs. The report's generic request for a complete log or output for each independent failure is poorly targeted to this complete, single-failure case. The useful next check is to identify the failing command in the execution script/configuration and capture detailed output. These improvement items remain open; no implementation change is claimed.
- Preservation and scope: Matching raw evidence and the report were archived. This completes Tai's personal check of this familiar case, not Ian's or Jason's assigned reviews, a blind trial, or independent benefit measurement.

## Analyser report review — 2 November 2026

- Version: local `1e0f5cb`, containing analyser fix `843cdae`. Tai reported **62 tests passing** and supplied the missing-input, healthy and unknown report outputs.
- Tai's review: agreed with all three outcomes/categories and checked their cited lines against the source logs. His submitted explanations distinguished observed exceptions/status from source-dependent causes and described concrete next checks. These familiar cases had already been discussed; this is development review, not blind evaluation or measured workflow improvement.
- Missing input: Tai checked command L12, traceback L18–28, summary L33 and status L38, and the configuration/path/deletion source. The log supports an unavailable file, not who removed it. L29 is an optional blank evidence line: the contract requires retaining nonempty traceback lines but does not prohibit blanks.
- Healthy: Tai checked L12/L18/L23 and the informational ERROR line. Adding the test count at L16 is a useful presentation suggestion, not an unmet current acceptance requirement.
- Unknown: Tai checked L11/L16 and the saved exit 7. Source inspection shows `run_case.sh` prints L11 before executing `bash -c 'exit 7'`. He reported that deleting or rewording the note changes only Stage from test to unknown. Outcome failed and category unknown remain supported; stage attribution currently depends on the authored note. A marker alone must not be substituted as proof of a failed stage.
- Additional feedback: Tai's inserted `Report generation skipped.` line was included after the traceback. Ian/Jason should review the evidence boundary while preserving genuine assertion diffs, multiline exception details and chains. The generic unknown next-check text could more directly request the failing command and its detailed output; it should not imply missing log content or multiple failures without evidence.
- Follow-up: Ian's review and fresh member reproduction of the unknown scenario remain unrecorded. No analyser changes, formal evaluation result or efficiency judgement is established by this review.

## OBS-002: Actual local execution of six controlled cases

### Completed execution and provenance

- Execution: 16 October 2026, 13:31:03–13:31:06, Malaysia (UTC+8).
- Initial execution snapshot: Collected before the manual investigations and member verification. Execution provenance is retained in the [run metadata](evidence/obs-002/run-metadata.json); subsequent manual work is recorded separately below.
- Environment: macOS 15.7.7, ARM64, Python 3.12.14 in the project virtual environment; no third-party application dependencies.
- Source: branch `TaiChen_1.0`, commit `68fc86b6cb59daa8e7881c8e4f92f232a6bcc7f0`. Observation documents already had uncommitted edits; execution source was unchanged. No commit or push was made.
- Commands: `bash scripts/setup.sh`, normal application, `bash scripts/test.sh`, `bash scripts/demo.sh`, then normal application again. Exact arguments, interpreter selection, execution times and statuses are in [run metadata](evidence/obs-002/run-metadata.json).
- Results: setup succeeded; **9 tests passed and 6/6 scenario reproduction checks passed**. These are not analyser accuracy results.
- Normal output before and after: `{"items": 6, "rows": 3, "total": "13.00"}`. Original application/input hashes were unchanged and no temporary case directories remained.
- Origin: real Python, pip, unittest and Bash execution on the local computer. Faults were injected into temporary copies. GitLab section markers and final job-status text were generated by the scenario script; this is not a GitLab runner trace. No GitLab job URL applies.

### Saved evidence and observed outcomes

The snapshot under `docs/evidence/obs-002/` preserves the six raw `.log` files and `.exit` statuses, readable copies, setup/test/demo output, normal output before/after, [reproduction results](evidence/obs-002/manifest.json), metadata and [SHA-256 checksums](evidence/obs-002/SHA256SUMS.txt). It is outside ignored `artifacts/`, so later demos will not overwrite this observation snapshot.

Raw bytes are unchanged. Readable copies remove ANSI display sequences and CR characters, adding original line numbers. Numbers count **LF-delimited raw lines**; an embedded CR does not count as another line. Use these original numbers when citing evidence. Later runs have different timestamps, temporary paths and possibly line counts; do not expect identical file hashes.

| Case / readable evidence | Actual exit | Raw LF lines | Relevant evidence in this snapshot |
| --- | --- | --- | --- |
| [healthy](evidence/obs-002/readable/healthy.txt) | 0 | 23 | L11 contains informational `ERROR`; L13 passes, L18 says `OK`, L23 says success. |
| [dependency_failure](evidence/obs-002/readable/dependency_failure.txt) | 1 | 15 | L8 install command; L9–10 pip cannot find the deliberately absent package; the test command is absent. |
| [missing_module](evidence/obs-002/readable/missing_module.txt) | 1 | 40 | L18 test-module import fails; L29 names `report_format`; L35 reports an error. |
| [missing_input](evidence/obs-002/readable/missing_input.txt) | 1 | 38 | L12 command; L18–28 traceback; L28 names missing `data/items.csv`; L33 reports an error; L38 only gives generic failure status. |
| [test_failure](evidence/obs-002/readable/test_failure.txt) | 1 | 37 | L20–26 shows actual `13.00` versus expected `99.00`; L32 reports a failed assertion; L37 only gives generic failure status. |
| [unknown_failure](evidence/obs-002/readable/unknown_failure.txt) | 7 | 16 | L11 and L16 establish nonzero status but provide no specific underlying cause. |

The saved logs demonstrate different causes with the same exit code, an informational `ERROR` in a healthy run, and a test failure that requires checking the expected value. They are only 15–40 lines long. Do not describe them as long/noisy logs or claim that a member was confused unless an actual investigation establishes that.

For `test_failure`, the log establishes a mismatch, not whether the application or the test is wrong. Inspection of `run_case.sh` shows deliberate replacement of the temporary test's expected `13.00` with `99.00`. The original CSV calculation is `2×3.50 + 3×1.20 + 1×2.40 = 13.00`; the unchanged application produced that result before and after. Jason subsequently verified this through calculation, source inspection and reproduction, as recorded below.

### Status and next action

**Completed:** local execution, evidence preservation, reproduction checks, automatic source-isolation checks, Tai's manual, untimed investigation of three logs, and Jason's verification and final decisions for `healthy`, `missing_input` and `test_failure`. **Verified objects:** command outcomes, diagnostic evidence, controlled causes and source preservation. These checks inform the proposed reporting requirements. **Subsequent work:** analyser implementation, correctness testing and comparative evaluation. No diagnosis tool has been evaluated. Member verification of these three cases does not establish member verification of the other three development cases.

Use the procedure and blank forms below. These existing development cases and their answers have already been discussed with Tai. Treat this as an initial user observation or familiarisation exercise, not a blind test, a held-out set or an unbiased efficiency baseline. Neutral filenames alone would not change that.

## OBS-001: Historical runner-availability inspection — excluded from pain-point evidence

On 16 October 2026, Tai clarified that no course GitLab runner is provided. The pending/no-trace state below is retained as historical infrastructure context, not an unexpected developer pain point, a selection rationale or an analyser case. Runner execution is outside the project scope.

### Provenance and responsibilities

- Inspection date: 16 October 2026 (Malaysia, UTC+8).
- Browser inspection: ChatGPT, at Tai Chen's request. The GitLab account and historical pipeline creator are Tai Chen; this does not mean Tai performed a timed manual investigation during this inspection.
- Human investigator and independent member verifier: Not yet recorded. No completed member verification is claimed.
- Repository: [MY-T05-11](https://git.infotech.monash.edu/fit2109/fit2109-s2-2026/group-assignment/MY-T05-11).
- Ref: `TaiChen_1.0`.
- Commit: `68fc86b6cb59daa8e7881c8e4f92f232a6bcc7f0`.
- Pipeline: [#158170](https://git.infotech.monash.edu/fit2109/fit2109-s2-2026/group-assignment/MY-T05-11/-/pipelines/158170), failed.
- Job: [#484296, scenario_and_tests](https://git.infotech.monash.edu/fit2109/fit2109-s2-2026/group-assignment/MY-T05-11/-/jobs/484296), configured stage `verify`.
- Historical creation: 12 October 2026, 21:49:21 UTC+8. The jobs list shows the job finished at 23:00:05 UTC+8; the pipeline page shows pipeline completion at 23:00:06 UTC+8.
- Queue time shown on the job page: 1 hour 10 minutes 43 seconds. This is infrastructure waiting time, not human investigation time.
- Origin: Existing group-project CI state. No fault was injected during this inspection. The six controlled local cases must be reported separately.

### Browser evidence

The following are relevant excerpts from the GitLab page, not a downloaded command trace:

> The job was stuck in pending state with no matching runners available. Check your runner tags or configuration

> This job does not have a trace.

The pipeline's job link also describes the failure as `stuck pending without matching runners`.

No raw execution log or evidence line numbers can be saved for this job because GitLab reports no trace. No runner executor, Python version, command output, application exit code, pip error or test failure was observed. The repository configuration lists `setup.sh`, `test.sh` and `demo.sh`, but there is no evidence that this job executed them.

### Inspection steps and other available jobs

1. Opened the group project's pipeline list: three historical pipelines were visible.
2. Opened pipeline #158170, then job #484296, and compared the general Failed status with its specific runner message and absence of a trace.
3. Inspected the two other group jobs: [#484264](https://git.infotech.monash.edu/fit2109/fit2109-s2-2026/group-assignment/MY-T05-11/-/jobs/484264) in pipeline #158160 was canceled after 16 minutes 8 seconds queued; [#484229](https://git.infotech.monash.edu/fit2109/fit2109-s2-2026/group-assignment/MY-T05-11/-/jobs/484229) in pipeline #158150 was canceled after 16 minutes 17 seconds queued. Their pages displayed cancellation and no command output. Their cancellation causes were not established.
4. A direct attempt to view the group runner page returned 404, and the visible feature menu supplied no runner-management entry. This does not establish whether runners are absent, offline, restricted, or mismatched.
5. With Tai's additional permission, checked only pipelines and jobs in the personal course repository [tche0186](https://git.infotech.monash.edu/fit2109/fit2109-s2-2026/tche0186/-/pipelines). The pipeline page displayed the CI/CD getting-started screen and the [jobs page](https://git.infotech.monash.edu/fit2109/fit2109-s2-2026/tche0186/-/jobs) showed `All 0`.

This was an AI-assisted browser inspection, not a measured human baseline. No manual diagnosis duration or formal search-step count was collected. No retry, new pipeline, runner-setting change, commit or push was performed.

### Findings and limits

- **Recorded state:** The job page reported no matching runner and no trace. Given the clarified course setup, this is retained only as infrastructure context and is excluded from the project’s pain-point validation.
- **Cause boundary:** GitLab reports no matching runner, but the specific runner/tag/configuration cause has not been independently established. Local CI configuration does not specify job tags; that alone does not prove a missing tag caused the failure.
- **Not established:** Noisy-log investigation difficulty, the four proposed runtime error categories, human diagnosis effort, analyser accuracy or time savings.
- **Tool boundary:** An offline tool that takes an execution log cannot diagnose this job from a nonexistent trace. Keep this record as workflow context and a limitation, not as a runtime classification case or proof that the original pain point has been validated.
- **Recovery and member verification:** Not completed. The historical job remains failed; no successful replacement run was observed.

### Current execution route

No course GitLab runner is provided. Use local execution and the preserved OBS-002 logs; runner execution and compatibility testing are outside scope. Do not use OBS-001 as evidence that the log-diagnosis pain point was discovered or validated. Final clean-extraction verification on the unit server remains required.

## Prior A2 Experience

The proposal also cites [A2 development experience](prior-experience.md), recorded in Tai's report dated 7 October 2026. Jason and Ian personally confirmed their own independent A2 debugging, as reported by Tai on 16 October. Counts of 15 failures and ten functional defects refer only to Tai. The existing A2 screenshot/import log are retained as historical evidence; they are not new CSV executions or analyser evaluation inputs.

## Selection Process, Verification Scope and Current Proposal Status

Updated on 16 October 2026 after the team clarified the objects of completed verification and Tai confirmed that Tai Chen, Jason Huang and Ian Zhang had reviewed and endorsed the proposal’s facts, technical choices and role allocations.

### Actual selection process

The team compared CI-log diagnosis with Python environment checking for scope and workload. The team selected log diagnosis, developed its own CSV-reporting scenario and used manual investigation and peer reproduction to examine the reporting information needed. This records proposal planning followed by controlled checks; it does not claim that an earlier accidental failure or OBS-001 caused the selection.

### Scope clarification relative to earlier drafts

Earlier assessments discussed broad claims about difficult, lengthy or error-prone log investigation. The current proposal describes the specific completed checks and the reporting requirements informed by them. The automation list is a design choice refined during AI-assisted discussion, not a separate independent user observation. This clarification supersedes the earlier broad validation wording; existing raw logs and member records are unchanged.

### Completed manual investigation and peer verification

Real local command execution, Tai’s manual triage of three cases and Jason’s personal reproduction/source/data checks verified command outcomes, diagnostic evidence, the two controlled failure causes and preservation of the original project. These findings support the proposed record fields: command, stage, observed failure category, original evidence lines and a justified next check.

Both failures returned exit code 1 but required different evidence and follow-up checks. This supports the specific reporting problem: a generic final status is insufficient for a traceable handover record, so members must assemble the command/context, diagnostic lines and justified next check. It does not establish a time burden or measured benefit. The logs locate a missing input or assertion mismatch; Jason’s additional source inspection and calculation explain the controlled causes. The future tool will organise the log-supported record and leave source-dependent explanations to the developer.

| Claim | Evidence and current conclusion |
| --- | --- |
| Traceable reporting requires command context and diagnostic evidence | Tai’s three recorded investigations and Jason’s reproductions demonstrate those information requirements; Tai selected normalisation, supported section context, evidence grouping and contextual classification as proposed automation after AI-assisted discussion and the checks. |
| Source-level causes are established by the log alone | Unsupported. Jason used source, data and fresh execution to verify the injected causes. |
| Keyword search caused an actual human mistake | Not observed. Both members correctly interpreted the healthy informational ERROR line. |
| The tool saves time or is accurate | Not yet evaluated. These familiar, guided cases were untimed and remain development observations. |

### Subsequent project work

The analyser’s implementation, correctness tests and comparison with a manual baseline are planned for Weeks 12–14 and the final submission. The completed scenario/evidence verification does not claim those future results. Additional unassisted observations may refine the design, but repeating the same cases or inventing difficulty is not needed to turn the existing work into real execution and member verification.

The specification permits believable, safe and documented controlled scenarios. The C1 HD descriptor asks for the team’s own validated meaningful problem; it does not require a natural GitLab failure, a fixed participant count, a minimum investigation duration, or an implemented analyser at proposal submission. Other cumulative rubric requirements still apply. Sources: FIT2109_GroupProject_Rubric.pdf, C1; FIT2109_GroupProject_Specs.pdf, “Choosing your problem and scenario” and “Project proposal”.

### Recorded feedback and implementation boundaries

On 16 October 2026, Tai supplied and confirmed four proposed tasks during AI-assisted discussion. They are recorded as selected/refined design requirements, not independently discovered user-study findings, a separately collected statement from Jason or measured performance results.

1. Normalise logs while retaining LF-based original line numbers and original bytes; parsing CR display text must not shift evidence references.
2. Locate supported section context. Markers alone contain no per-section exit status, and an absent section in incomplete output does not prove it never ran.
3. Group complete tracebacks and link repeated summaries only where context supports the association, preserving distinct errors and original evidence.
4. Classify four supported failure categories plus unknown, while retaining success as an outcome. These describe observed failures rather than proving source-level root causes.

The Google Doc proposal now distinguishes selection/planning, completed scenario/evidence verification and subsequent tool implementation/evaluation. Appendix C retains controlled-fault provenance and the familiar, guided, untimed observation conditions. Appendix A names the three owners/checkers and keeps Evaluate focused on aggregate-result interpretation. The local AI record links Jason’s completed three-case verification and explicitly leaves the remaining scope pending.

## Member Investigation and Independent Verification

Tai Chen performed the manual log investigations. Jason Huang personally checked evidence, inspected source and ran the verification commands; the calculations and final verification decisions are his. Tai reported their work in chat. Assistance covered procedural prompts, documentation and evidence archiving; see the [assistance record](ai-use.md). The cases were familiar and untimed, so these records are not a blind or unassisted evaluation baseline. Archive-integrity checks in metadata are supplementary and do not substitute for member verification.

### Investigator: start with three cases

1. Open only the saved raw or readable logs for `healthy`, `missing_input` and `test_failure`. Record whether you already know each answer or have read the summary above. Prior knowledge is allowed for this exercise but must be disclosed.
2. For each log, record your initial interpretation, then identify the command/stage, relevant exception or mismatch, original evidence lines, and a justified next check. Text search is allowed; record the actual searches and navigation in order. Avoid AI assistance during this manual exercise; if used, label it assisted.
3. Measure from opening the log until writing your answer. If interrupted, record the interruption. Do not substitute script execution time, GitLab queue time or the earlier browser-inspection duration. Familiar-case times are descriptive observations, not unbiased baseline measurements.
4. Record uncertainty rather than inventing a cause. Separate what the log supports from what would require the application, test, configuration or fault-setting source.
5. Write and save your answer before opening the case definitions or asking the verifier for their answer. Where you already know the setting, record that limitation rather than claiming blindness.

### Verifier: read independently, then reproduce

1. Record whether you have already seen the investigator's answers. Where possible, write your own log interpretation first. If you have already observed the session, disclose that exposure and perform your own evidence/source checks and reproduction; this can still be member verification, but it is not a blind reading.
2. Follow the [README](../README.md) to prepare Python 3.12 on your computer. Run the normal application, then `bash scripts/demo.sh`, then the normal application again. Keep your fresh logs, `.exit` files and manifest with your name and execution date. Do not overwrite `docs/evidence/obs-002/`.
3. Compare the relevant errors and exit statuses with the snapshot. Timestamps, elapsed test times and temporary paths can differ; matching hashes are not expected for a fresh run.
4. Inspect the actual fault settings in `scripts/run_case.sh` and `scenario/cases.json`. Confirm that missing input affects a temporary CSV copy; for assertion failure, calculate the normal total and check the changed test expectation. Check that the original CSV/source still exists and the final normal application output is correct.
5. Compare your independent answer with the investigator's. Record agreement, partial agreement or disagreement, the evidence, any correction, and whether the conclusion is supported. Passing an automatic check alone is not a member's semantic verification.

### Tai's healthy-case observation — manual investigation completed

- Date and investigator: 16 October 2026; Tai Chen. Source: Tai's report of his manual investigation in chat.
- Prior knowledge: Tai already knew this was the normal control case.
- Evidence file: [OBS-002 healthy reading copy](evidence/obs-002/readable/healthy.txt).
- Method: Tai manually investigated the log, with procedural prompts; not timed. This is not an unassisted or blind evaluation baseline.
- Initial interpretation: Success.
- First evidence Tai reported noticing: L23, `Job succeeded`, corroborated by L18, `OK`.
- Tai's explanation: This suggested that the whole task workflow had completed successfully without an interrupting error; the test suite's `OK` supported the success judgement.
- Search reported by Tai: `ERROR`; one match, L11: `INFO: ERROR is a searchable word; this line does not indicate a failure.`
- Interpretation of the match: Tai identified it as an informational message whose text explicitly states that it does not indicate a failure, rather than evidence of an actual error.
- Judgement after the search: Still success. Tai cited the message itself, L18 `OK` and L23 `Job succeeded`; this match did not change the initial judgement.
- Executed test command identified by Tai: L12, `$ python -m unittest discover -s tests -v`.
- Test count identified by Tai: One test, L16, `Ran 1 test in 0.000s`.
- Final judgement: Success, supported by L13 `ok`, L18 `OK` and L23 `Job succeeded`.
- Difficulty and uncertainty reported by Tai: No noticeable difficulty observed; no current uncertainty.
- Status: Tai's manual investigation and Jason's member verification are complete; Jason's fresh execution and decision are recorded below. This case did not demonstrate investigation difficulty or an actual keyword-induced misclassification for Tai.

### Tai's missing-input observation — manual investigation completed

- Date and investigator: 16 October 2026; Tai Chen. Source: Tai's report of his manual investigation in chat.
- Prior knowledge: The filename suggested missing input.
- Evidence file: [OBS-002 missing-input reading copy](evidence/obs-002/readable/missing_input.txt).
- Method: Tai manually investigated the log, with procedural prompts; not timed. This is not an unassisted or blind evaluation baseline.
- Initial interpretation: Failure.
- First evidence Tai reported noticing: L38, `ERROR: Job failed: exit code 1`.
- Further evidence cited: L28, `FileNotFoundError`, identifying the unavailable `data/items.csv` path.
- Current conclusion reported by Tai: The input file was missing at runtime, but the log alone does not establish why it was missing.
- Executed command identified by Tai: L12, `python -m unittest discover -s tests -v`.
- Failure stage identified by Tai: `test`, bounded by the section markers at L10 and L34.
- Failing operation identified by Tai: Log L22–23 points to source line 19 of `report.py`, where `input_path.open(...)` attempts to open the input file.
- Reading sequence reported by Tai: Read the final failure status, then the `FileNotFoundError` and traceback, then checked the execution command and `test` section. Tai did not specify whether text search was used; no search count is claimed.
- Proposed follow-up checks, not yet performed: Inspect the input path in `config.json`, check whether the file exists, and inspect whether preparation scripts omitted copying or deleted the file.
- Final log-based conclusion: Opening the input file failed during the `test` stage; the reason for its absence requires additional evidence.
- Difficulty and uncertainty reported by Tai: No noticeable difficulty locating the exception; why the file was missing remains uncertain.
- Status: Tai's manual log investigation and Jason's source-level cause check and member verification are complete; Jason's checks and decision are recorded below. This observation does not demonstrate lengthy investigation or measured tool benefit.

### Tai's assertion-failure observation — manual investigation completed

- Date and investigator: 16 October 2026; Tai Chen. Source: Tai's report of his manual investigation in chat.
- Prior knowledge: The filename suggested a test failure.
- Evidence file: [OBS-002 assertion-failure reading copy](evidence/obs-002/readable/test_failure.txt).
- Method: Tai manually investigated the log, with procedural prompts; not timed. This is not an unassisted or blind evaluation baseline.
- Initial interpretation: Failure.
- First evidence Tai reported noticing: L37, `ERROR: Job failed: exit code 1`.
- Further evidence cited: L21, `AssertionError`, showing actual total `13.00` versus expected total `99.00`.
- Current conclusion reported by Tai: The assertion values differ, but the log alone does not establish whether the program's calculation or the test expectation is wrong.
- Executed command identified by Tai: L12, `python -m unittest discover -s tests -v`.
- Failure stage identified by Tai: `test`, bounded by L10–33.
- Failing assertion identified by Tai: Log L19–20 points to source line 12 of `tests/test_report.py`, `self.assertEqual(...)`, with expected `total` set to `99.00`.
- Result summary identified by Tai: L32, `FAILED (failures=1)`.
- Reading sequence reported by Tai: Read the final failure status, then the `AssertionError`, assertion differences and traceback, then checked the test command and `test` stage. Tai did not specify whether text search was used; no search count is claimed.
- Proposed follow-up checks, not yet performed: Inspect the CSV data, calculate the correct total manually, and inspect the test expectation and whether the preparation script changed it.
- Final log-based conclusion: An assertion failed during `test`, with actual total `13.00` and expected total `99.00`; deciding which value is correct requires additional evidence.
- Difficulty and uncertainty reported by Tai: No noticeable difficulty locating the assertion; which value is correct remains uncertain.
- Status: Tai's manual log investigation and Jason's member verification are complete. Jason's source checks, reproduction and final decision are recorded below.

### Summary of Tai's three initial observations

Tai reported no noticeable difficulty in the healthy case or locating the exception/assertion in the two failing cases. The informational `ERROR` in the healthy log did not cause a misclassification. In both failures, Tai consulted specific diagnostic evidence and execution context beyond the generic final status, and identified follow-up checks needed to establish the source-level cause.

These observations inform candidate requirements for evidence references, execution context and justified next checks. They do not demonstrate a long/noisy-log burden, measured manual effort, or a tool improvement. The manual investigations used familiar or filename-cued cases, with procedural prompts and no timing. Jason has verified all three observed cases. These checks support the proposed reporting fields described above. The automation list was refined in AI-assisted discussion; tool implementation and evaluation are subsequent work.

### Jason's presence during the session — reported by Tai

- Report date: 16 October 2026. Source: Tai's actual chat response, not a separately recorded statement from Jason.
- Tai reported that Jason was beside him, watched the whole process and did not offer a different interpretation.
- Prior exposure: Jason has seen Tai's process and conclusions; do not describe a subsequent reading of these cases as blind.
- Current evidence: Reported observation of the session and no differing view expressed. Jason's subsequent checks, fresh executions and final decisions for all three observed cases are recorded below.
- Verification method: Jason personally performed checks after seeing Tai's investigation. Agreement is a valid outcome; a different conclusion is not required for independent member verification. This remains a guided, non-blind exercise.

### Jason's assertion-case verification — completed

- Verifier and source: Jason Huang; 16 October 2026. Tai reported Jason's manual checks and command results. Jason had seen Tai's investigation; this was not blind or timed.
- Manual calculation: CSV line totals `7.00`, `3.60` and `2.40` sum to `13.00`, supporting the actual output rather than the expected `99.00`.
- Source inspection: The original test expects `13.00`. Jason identified `scripts/run_case.sh` L41 replacing it with `99.00` in `case_work`, citing L16 (temporary-directory creation) and L18 (project copy) as isolation evidence.
- Jason's normal execution before reproduction: Python `3.12.14`; output `{"items": 6, "rows": 3, "total": "13.00"}`; exit `0`.
- Jason's fresh reproduction: Actual total `13.00` versus expected `99.00`, `FAILED (failures=1)`, exit `1`. The saved log has 37 LF lines: mismatch L21, summary L32 and final status L37.
- Jason's post-run checks: Normal output remained `{"items": 6, "rows": 3, "total": "13.00"}`, exit `0`; `original-test-after.txt` shows source L12 still expects `13.00`.
- Final decision: Jason agreed with Tai's log judgement. Source inspection and reproduction confirmed that the preparation script's change to the temporary test expectation caused the assertion failure; the original application output and test expectation were unaffected.
- Evidence: [OBS-002-JASON-01 metadata](evidence/obs-002-jason-01/verification-metadata.json), eight original files under `raw/`, [numbered assertion log](evidence/obs-002-jason-01/readable/test_failure.txt), and [checksums](evidence/obs-002-jason-01/SHA256SUMS.txt). Working evidence was saved under `artifacts/jason-review-jyvh02u4/`; the archived raw files are byte-for-byte copies.
- Status: Manual member verification is complete. The archived metadata retains its collection-time state, before Jason's final decision was reported. This record covers the assertion case only.

### Jason's missing-input verification — completed

- Verifier and source: Jason Huang; 16 October 2026. Tai reported Jason's manual checks and command results. Jason had seen Tai's investigation; this was not blind or timed.
- Source inspection: `config.json` specifies `data/items.csv`. Jason confirmed that `scripts/run_case.sh` L35 deletes it from `case_work`; L16 and L18 establish the temporary-directory creation and project copy. `report.py` L15 constructs the path and L19 opens the file, corresponding to the traceback.
- Jason's normal execution before reproduction: Python `3.12.14`; output `{"items": 6, "rows": 3, "total": "13.00"}`; exit `0`. He saved the original CSV and configuration hashes before reproducing the fault.
- Jason's fresh reproduction: `FileNotFoundError` identifies the temporary copy's `case.ASzOuG/data/items.csv`, with `FAILED (errors=1)` and exit `1`. The saved log has 38 LF lines: exception L28, summary L33 and final status L38.
- Jason's post-run checks: Both original files passed `shasum -a 256 -c`, showing `OK` with check exit `0`. Normal output remained `{"items": 6, "rows": 3, "total": "13.00"}`, exit `0`.
- Final decision: Jason confirmed that these results support the missing input being confined to the temporary copy, with the original CSV and configuration unaffected. He confirmed the source of the missing file through source inspection and reproduction.
- Evidence: [OBS-002-JASON-02 metadata](evidence/obs-002-jason-02/verification-metadata.json), ten original files under `raw/`, [numbered missing-input log](evidence/obs-002-jason-02/readable/missing_input.txt), and [checksums](evidence/obs-002-jason-02/SHA256SUMS.txt). Working evidence was saved under `artifacts/jason-missing-input-KR8S0bju/`; the archived raw files are byte-for-byte copies.
- Status: Manual member verification is complete. The deletion was an injected fault, not an accidental development incident.

### Jason's healthy-case verification — completed

- Verifier and source: Jason Huang; 16 October 2026. Tai reported Jason's execution and judgement. Jason had seen Tai's investigation; this was not blind or timed.
- Jason's fresh execution: Python `3.12.14`; command `python -m unittest discover -s tests -v`; one test passed, result `OK`, final script status `Job succeeded`, captured exit `0`.
- Evidence in the 23-LF-line log: Command L12, passing test L13, count L16, `OK` L18 and final success L23. Section markers and final job-status text are simulated by the local scenario script.
- Interpretation and final decision: Jason treated L11, `INFO: ERROR is a searchable word; this line does not indicate a failure.`, as informational. The passing test and exit `0` supported success. He agreed with Tai; the keyword did not cause an observed misclassification.
- Evidence: [OBS-002-JASON-03 metadata](evidence/obs-002-jason-03/verification-metadata.json), the raw log and exit file, [numbered healthy log](evidence/obs-002-jason-03/readable/healthy.txt), and [checksums](evidence/obs-002-jason-03/SHA256SUMS.txt). Working evidence was saved under `artifacts/jason-healthy-LQ9aGDMo/`; the archived raw files are byte-for-byte copies.
- Status: Manual member verification is complete for all three cases investigated by Tai. This does not establish analyser accuracy, time savings or the severity of a developer pain point.

### Human observation form — copy for each case

- Case, observation date and actual investigator:
- Prior knowledge / summary or answer key already seen:
- Raw/readable file and snapshot used:
- Start, finish, interruption and elapsed time (or not timed):
- Initial interpretation:
- Actual searches, reading actions and checks in order:
- Final stage/category, original evidence lines and proposed next check:
- What remains uncertain / requires additional source evidence:
- Actual difficulty, misleading signal or correction observed (write "none observed" if appropriate):
- AI assistance used during this investigation, if any:

### Independent member verification form

- Actual verifier and verification date:
- Prior exposure to the investigator's answers and own interpretation/checks:
- Reproduction command, Python environment and fresh evidence location:
- Actual exit statuses and relevant error evidence:
- Source/configuration/fault-setting checks performed:
- Original files and normal output after reproduction:
- Agree / partially agree / disagree, with evidence and corrections:
- Verified conclusion and remaining limitations:

After these forms are completed, jointly state the observed workflow problem and its evidence. If the cases are immediately clear and no meaningful difficulty is observed, say so and narrow or reconsider the pain point. The injected errors alone do not establish manual effort or tool benefit. Future formal evaluation must use new, separately prepared cases that were not used for practice or rule tuning.

## Template for Additional Records

- Observation date:
- Observer:
- Independent verifier:
- Actual purpose of the application:
- Repository URL:
- Commit ID:
- GitLab job link:
- Whether the failure was injected, and its exact setting:
- Command and environment:
- Raw log file location:
- Actual observed error:
- Investigation steps and time taken:
- Verified cause and verification method:
- How a successful run was restored:
- Specific steps a log diagnosis tool could improve:

## Subsequent Local Tool Evaluation

1. Implement the analyser and verify the core workflow on the development cases.
2. Prepare and independently verify new held-out local logs and answers without AI; freeze them before evaluation.
3. Compare manual inspection with tool-assisted inspection, retaining raw logs, evidence references, actual errors and observation conditions.
4. Keep controlled fault settings explicit and report original results separately from any retest.
5. Verify the final project on the unit server from a clean extraction using the README. A GitLab runner is not required.
