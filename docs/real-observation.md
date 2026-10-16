# Team CI Observation Record

[Chinese version](real-observation_cn.md) · [README](../README.md)

Each record represents an actual observation. Retain project, commit, and job provenance, and clearly identify injected faults.
OBS-001 records an inspected GitLab scheduling failure with no execution trace. It does not establish a runtime log-diagnosis pain point.

## OBS-001: Job never started because no matching runner was available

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

- **Established:** The group encountered a real CI scheduling failure. A Failed status alone does not show whether application commands ran; this job's detail page identifies a scheduling problem and explicitly reports no trace.
- **Cause boundary:** GitLab reports no matching runner, but the specific runner/tag/configuration cause has not been independently established. Local CI configuration does not specify job tags; that alone does not prove a missing tag caused the failure.
- **Not established:** Noisy-log investigation difficulty, the four proposed runtime error categories, human diagnosis effort, analyser accuracy or time savings.
- **Tool boundary:** An offline tool that takes an execution log cannot diagnose this job from a nonexistent trace. Keep this record as workflow context and a limitation, not as a runtime classification case or proof that the original pain point has been validated.
- **Recovery and member verification:** Not completed. The historical job remains failed; no successful replacement run was observed.

### Optional GitLab follow-up

1. Ask the project maintainer or teaching team which runner the group can use, its required tags, whether it accepts untagged jobs, and whether it is available to `TaiChen_1.0`. Do not guess a tag or assume that a unit-server account provides a GitLab runner.
2. Once a suitable runner is available, run the normal workflow and retain the new job URL, commit and complete raw trace. If the existing configuration is compatible, this need not require a new commit; any necessary configuration commit still requires separate approval.
3. Collect runtime failures either from actual development or from clearly labelled controlled cases. A real runner trace can contain an injected fault; it must not be presented as an accidental incident. The current demo deliberately handles expected failures, so a successful demo job does not mean its controlled cases all succeeded.
4. Have one member independently diagnose unfamiliar cases from the raw logs, recording evidence, steps and time; have another member verify the fault setting and cause. Keep this human observation separate from AI-assisted inspection and from the later frozen evaluation.

Local observation can proceed without GitLab execution. Until member observations and verification support the pain point, retain the proposal's pending-validation status.

## First Local Exercise

Complete these steps from `Assignment code`. One member should run them, and another should reproduce and verify the result.
This exercise is for understanding and validating the scenario. The fault setting is known, so it is not part of a later formal timed evaluation.

1. Follow the [README](../README.md) to create a Python 3.12 environment and run the automated tests and six-case demonstration.
2. Run the normal application: `.venv/bin/python scenario/csv-report/report.py`.
   Check that the three data rows total 6 items and 13.00 in amount.
3. Run `bash scripts/run_case.sh missing_input`.
   This removes the input CSV only from a temporary copy. Expect `FileNotFoundError` and exit code 1.
4. Read `artifacts/logs/missing_input.log` saved by the demonstration. Record the actual exception, missing path, and error location.
   Explain which checks are needed to identify the missing input after seeing the final generic job failure message.
5. Run the normal application again to confirm that the original input and source still work. Ask the verifier to repeat the steps.
6. Fill in the record below truthfully: the origin is a local experiment, the fault is injected, and the GitLab job link is "Not run".
   State whether this exercise supports the proposed pain point and how the scenario or tool should change.

If Python 3.12 is not on the default search path, use the `TRIAGE_PYTHON` option documented in the [README](../README.md).
Create a separate record for actual GitLab observations, retaining the commit, job link, and downloaded raw log.

## Record Fields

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

## First GitLab Observation

1. Have team members confirm the example application and technique choices, then submit the work to the group Monash GitLab repository.
2. Run a normal job on the runner and save its job link and raw log.
3. If an actual failure occurs, preserve the original evidence before investigating and restoring the job. If it succeeds, record the success honestly.
4. When adding faults to extend coverage, record that they were injected and explain how.
5. Have another member reproduce and verify the cause, distinguishing observed facts from assumptions.
