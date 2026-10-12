# Team CI Observation Record

[Chinese version](real-observation_cn.md) · [README](../README.md)

Each record represents an actual observation. Retain project, commit, and job provenance, and clearly identify injected faults.
This record is currently unfilled; it does not claim that the team has encountered or verified a problem.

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
