# CSV Project Log Diagnosis Scenario

The target workflow is a developer receiving a Python project, running checks in an automated job, and identifying a failure.
A local CSV summary application provides controlled inputs, a verifiable normal result, and reproducible failure logs.
This is a newly written educational scenario: a CSV-reporting application with its own input data, configuration, unittest tests and temporary-copy fault scripts. It does not reuse the teaching team's booking-service application, cancellation/timezone scenario, code, data, configuration, tests or supplied logs. Sharing the broad CI-log diagnosis category does not mean using the supplied sample scenario.

## Prior Development Experience

Before this group project, all three members independently debugged the provided A2 Python CLI. Tai's report dated 7 October 2026 records 15 pytest failures traced to ten functional defects and a separate missing-rich import failure. See the [historical evidence record](prior-experience.md) for sources, member confirmation and scope. This is prior experience, not reuse of A2 code or a claim of pytest support in the new analyser.

## Selection Process and Observed Reporting Requirements

The team compared CI-log diagnosis with Python environment checking for scope and workload. The team selected log diagnosis and developed its own CSV-reporting scenario. The selection preceded the pipeline state in OBS-001; that historical runner inspection is excluded from the selection rationale and pain-point evidence.

The workflow problem is turning raw pass/fail output into a traceable handover record: command, stage, observed failure category, original evidence lines and a justified next check. The target user is a student developer preparing this record for a teammate.
Tai manually investigated three locally executed cases and Jason personally reproduced and verified all three, inspecting source for both failures.
Both failures returned exit code 1 but required different diagnostic evidence and follow-up checks. The final status alone could not supply the handover record; members assembled it from the command, traceback or assertion and context. Tai selected and refined four proposed automation tasks through AI-assisted discussion and the checks: normalisation, supported section context, evidence grouping and contextual classification.
Completed verification concerns real command outcomes, diagnostic evidence, the controlled failure causes and preservation of the original project. Those findings inform the proposed reporting requirements. The familiar, guided and untimed observations do not measure the future tool's improvement.
The healthy informational `ERROR` line is a regression-test input; neither member misclassified it.

The proposed manual baseline is reading the same raw log, optionally using Week 10 text search methods, and recording the failure stage, category, evidence lines, and next check.
The future tool will report the same information so classification accuracy, false positives, and the steps or time needed to locate evidence can be compared.
Use `missing_input` first to learn the workflow. Its fault is already known, so this exercise must not be counted as a formal timed evaluation.

## Normal Result

`data/items.csv` contains three product rows, with a total quantity of 6 and a total amount of 13.00.
The application resolves the input relative to the configuration file, so a normal run does not depend on the caller's working directory.
The healthy job log deliberately includes an informational line containing `ERROR` to support a later false-positive check.

## Cases and Expectations

`scenario/cases.json` defines the cases. Labels come from explicit fault settings, not from the future analyser.

| Case                 | Fault setting                                                            | Evidence to retain                                          | Expected future diagnosis                                                                |
| -------------------- | ------------------------------------------------------------------------ | ----------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| `healthy`            | Leave the application and data unchanged                                 | Passing test and `Job succeeded`                            | Success                                                                                  |
| `dependency_failure` | Ask pip to install an intentionally absent package with indexes disabled | `No matching distribution found` in the install stage       | Dependency installation failure; test stage did not run                                  |
| `missing_module`     | Remove `report_format.py` from a temporary copy                          | Module name in `ModuleNotFoundError` and the full traceback | Module import failure                                                                    |
| `missing_input`      | Remove the input CSV from a temporary copy                               | Path in `FileNotFoundError` and the full traceback          | File or configuration problem                                                            |
| `test_failure`       | Change the expected total from 13.00 to 99.00                            | `AssertionError` and the unittest failure summary           | Assertion failure; the specific application or test cause still needs human verification |
| `unknown_failure`    | A Bash command exits with 7 without a detailed cause                     | Nonzero status and generic failure summary                  | Cause cannot be determined                                                               |

Bash captures output from actual Python, pip, and unittest execution; the tracebacks are not handwritten.
Stage start and end markers simulate GitLab formatting for local parser development. These files are not actual GitLab job traces.
Faults affect only a temporary project copy, which is cleaned up after execution.

## Case Provenance

The normal control and five injected fault cases are local experiments with real command output and simulated GitLab formatting.
Tai's completed manual triage, Jason's three-case reproduction/source checks and recorded user feedback are documented in the [observation record](real-observation.md).
These are completed scenario/evidence checks. The reporting functions are proposed design choices; difficult/noisy logs, measured time saving and analyser accuracy are not established by these checks. Analyser implementation and comparative evaluation are planned subsequent work.
No course GitLab runner is provided. Scenario logs capture actual local commands and exit statuses with simulated section markers following the [GitLab documented format](https://docs.gitlab.com/ci/jobs/job_logs/#create-custom-collapsible-sections). Runner execution is outside scope; retain each local log’s execution provenance.

## Evaluation Boundaries

The current automated checks verify only that each scenario produces its expected error and exit code.
Once the analyser is implemented, evaluate classification accuracy, false positives, evidence location, and manual investigation steps or time separately.
Reserve some cases that are not used to adjust the rules, with another member verifying their expected answers.
Retain original log line numbers so cleaning control characters does not lose evidence locations.
The analyser must read only the log under diagnosis; it must not use `cases.json`, `manifest.json`, expected categories, or filenames to infer answers.
Logs retain provenance information but do not include case IDs.
For formal manual-versus-tool comparisons, a verifier should assign neutral log identifiers and store the answer mapping separately.
Both the person and the tool must receive the same input.
