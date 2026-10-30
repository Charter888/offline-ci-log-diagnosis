# MY-T05-11: CI Log Diagnosis Scenario and Test Framework

Run these commands from the repository root with Python 3.12 available:

```bash
bash scripts/setup.sh
bash scripts/test.sh
bash scripts/demo.sh
```

Expected result: the tests pass, and the demonstration prints six `PASS` results followed by `Scenario checks: 6/6 passed`.
Nonzero exit codes from the fault cases are expected; the demonstration checks the exit codes and actual error output against the case definitions.
These six checks verify fault reproduction, not the accuracy of a diagnosis tool.

If Python 3.12 is not on your search path, select its executable when setting up the environment:

```bash
TRIAGE_PYTHON=/absolute/path/to/python3.12 bash scripts/setup.sh
```

The project aims to turn a saved GitLab Python job log into a diagnosis report supported by evidence.
The current implementation contains an independently written CSV example application, six reproducible scenarios, and an automated test framework.
The analyser in `src/` has not yet been implemented.
The current logs capture commands executed locally; the scripts generate simulated GitLab section markers.
They are not job traces downloaded from Monash GitLab.

This directory is the development repository for [MY-T05-11](https://git.infotech.monash.edu/fit2109/fit2109-s2-2026/group-assignment/MY-T05-11).

## Run the Application Normally

```bash
.venv/bin/python scenario/csv-report/report.py
```

Expected output:

```json
{"items": 6, "rows": 3, "total": "13.00"}
```

The application reads quantities and unit prices from CSV and reports the row count, total quantity, and total amount.
The example data was created for this project.
This application is the target of the future analyser; it uses the Python standard library with no third-party dependencies.

## Run One Scenario

```bash
bash scripts/run_case.sh missing_input
```

This command produces a real `FileNotFoundError` and exits with status `1`.
Each run creates a temporary project copy and injects the fault into that copy, leaving the original application unchanged.
The demonstration saves logs and exit codes under `artifacts/logs/`; `manifest.json` records expected and actual results.

| Case | Expected result | Origin |
| --- | --- | --- |
| `healthy` | Success, exit code 0 | Local unmodified control |
| `dependency_failure` | pip installation failure, exit code 1 | Injected request for an intentionally absent package with package indexes disabled |
| `missing_module` | Import failure, exit code 1 | Injected removal of the application's own formatting module |
| `missing_input` | Missing input file, exit code 1 | Injected removal of the input CSV |
| `test_failure` | Assertion failure, exit code 1 | Injected incorrect expected total in the test |
| `unknown_failure` | Undetermined cause, exit code 7 | Injected failure with no detailed diagnostic information |

Setup and demonstration can run offline.
The dependency installation failure case uses `--no-index`; it does not access the internet or install a package.

## Techniques and Course Mapping

The selected combination is Bash plus data wrangling and automated testing.
Implementation prioritises techniques taught in the unit, using the Python standard library for Python components.

| Course content | Role in this project | Current status |
| --- | --- | --- |
| Weeks 1–2: Bash, redirection, conditions, loops, exit status, and quoting | Copy isolated scenarios, organise stages, skip later steps after failure, and capture logs and exit codes | Implemented |
| Week 10: Data Wrangling, including input inspection, extraction, transformation, and summarisation | Convert raw logs into error evidence with original line numbers and structured diagnosis results | Core log processing awaits analyser implementation |
| Week 8: Automated testing with `unittest` and regression checks | Verify normal and failing scenarios with scripts/test.sh | Local tests implemented; GitLab runner execution out of scope |
| Week 6: `venv` and reproducible environments | Create a project environment with Python 3.12 and exclude locally generated environment files | Implemented |
| Weeks 4–5: Git branches, merge requests, and review | Record each member's actual development and independent review | Branch/MR workflow established; member contributions and peer reviews continue |

Week 8 logging and debugging methods may support explanations of diagnostic evidence.
The CSV application is the project being diagnosed; its data processing does not replace the analyser's own substantive use of Week 10 techniques.

## Execution Scope

No course GitLab runner is provided. Run setup, tests and the demonstration locally with Bash and Python 3.12 in a virtual environment.
Scenario logs capture real command output and exit statuses; only GitLab section formatting and final status text are simulated. Section markers follow the [documented GitLab format](https://docs.gitlab.com/ci/jobs/job_logs/#create-custom-collapsible-sections).
The initial `.gitlab-ci.yml` remains reference scaffolding; GitLab runner execution and compatibility testing are outside the project scope. Final clean-extraction verification on the unit server remains required.

## Complete Team Observations

Follow the [observation instructions](docs/real-observation.md): inspect the saved local execution logs, record actual member investigation, and have another member independently reproduce and verify the result.
OBS-002 preserves six controlled local cases. Tai has completed manual, untimed log investigation of the healthy, missing-input and assertion-failure cases, and Jason has completed member verification of those three cases. The completed checks verified command outcomes, diagnostic evidence, the two controlled failure causes and source preservation. The reporting requirements are design choices informed by these checks and AI-assisted planning. Analyser implementation and comparative evaluation are subsequent work; no analyser benefit has been measured. The observation route uses local execution; GitLab runner execution is outside scope. Final clean-extraction verification on the unit server is still required.
For failures encountered during development, record the original command, log, verified cause, and investigation process.
Keep injected faults labelled as injected; do not describe them as incidents the team previously encountered.
Record observations in [the observation record](docs/real-observation.md) and have another member check them.

## Repository Structure

See the [first-slice acceptance contract](docs/analyser-acceptance.md) and
`tests/test_triage_acceptance.py`; acceptance is pending implementation.
Task lists: [Tai](docs/TaiChen_TODO.md), [Ian](docs/Ian_TODO.md),
[Jason](docs/Jason_TODO.md).

```text
scripts/                  Setup, demonstration, tests, and scenario execution
scenario/csv-report/      Independently written target application and inputs
scenario/cases.json       Fault origins, expected categories, exit codes, and evidence
tests/                    Automated tests
src/                      Future analyser implementation
docs/scenario.md          Scenario description
docs/real-observation.md  Actual team observation record
docs/evidence/obs-002/    Preserved local logs, exit statuses and execution provenance
docs/ai-use.md            AI assistance and human verification status
artifacts/                Generated logs and temporary files, excluded from Git
```

See the [scenario description](docs/scenario.md) and [AI use record](docs/ai-use.md) for scope, provenance, and verification details.
