# CSV Project Log Diagnosis Scenario

The target workflow is a developer receiving a Python project, running checks in an automated job, and identifying a failure.
A local CSV summary application provides controlled inputs, a verifiable normal result, and reproducible failure logs.
This is a newly written educational scenario. It does not reuse source code, data, or configuration from the teacher's booking service sample.

## Developer Pain Point to Validate

The target user is a developer in a Python group project who needs to read GitLab job logs.
The proposed problem is that, after a job fails, the developer must search through environment preparation, installation, test, and cleanup output for the first meaningful error.
They must distinguish dependency installation, module import, input file, and assertion failures.
Searching only for `ERROR` can produce false positives and miss Python exceptions.
This is a design hypothesis, not a fact the team has already observed.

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

The current normal control and five injected fault cases are local experiments.
They can test a diagnosis tool but do not, by themselves, establish that the team found a genuine developer pain point.
Evidence for the HD scenario must include the team's own development and CI observations, with members checking the source and cause.
Record actual observations and injected extensions separately, and report their evaluation results separately.
Use the [observation record](real-observation.md) for team evidence.

## Evaluation Boundaries

The current automated checks verify only that each scenario produces its expected error and exit code.
Once the analyser is implemented, evaluate classification accuracy, false positives, evidence location, and manual investigation steps or time separately.
Reserve some cases that are not used to adjust the rules, with another member verifying their expected answers.
Retain original log line numbers so cleaning control characters does not lose evidence locations.
The analyser must read only the log under diagnosis; it must not use `cases.json`, `manifest.json`, expected categories, or filenames to infer answers.
Logs retain provenance information but do not include case IDs.
For formal manual-versus-tool comparisons, a verifier should assign neutral log identifiers and store the answer mapping separately.
Both the person and the tool must receive the same input.
