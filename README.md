# MY-T05-11: Offline CI Log Diagnosis

Run these commands from the repository root with Python 3.12 available:

```bash
bash scripts/setup.sh
bash scripts/test.sh
bash scripts/demo.sh
```

Expected result: all 94 development tests pass, and the demonstration runs all six scenarios and displays each diagnosis, including its evidence and next check. It then prints six `PASS` results and:

```text
Scenario checks: 6/6 passed.
Diagnosis checks: 6/6 passed.
```

Nonzero job exit codes from fault cases are expected. The demo checks actual exits and error output, then compares each analyser report's `Outcome` and `Category` with the development expectations. It exits nonzero if a check fails or the analyser cannot produce a report.
These are development checks, not independent held-out accuracy or measured benefits.
Logs, job exit codes, diagnostic reports (`*.report.txt`) and `manifest.json` are saved under `artifacts/logs/`.
To inspect one generated log again, run `bash scripts/triage.sh artifacts/logs/missing_input.log`.

If Python 3.12 is not on your search path, select its executable when setting up the environment:

```bash
TRIAGE_PYTHON=/absolute/path/to/python3.12 bash scripts/setup.sh
```

On Windows, run these commands in Git Bash. Setup and the scripts recognise the native virtual environment at `.venv/Scripts/python.exe` as well as `.venv/bin/python` on macOS/Linux.

The project turns a saved Python job log in GitLab section format into an offline diagnosis report supported by evidence.
The implementation contains Bash log normalisation, a deterministic Python analyser, an independently written CSV example application, six reproducible development scenarios, and an automated test framework.
The current logs capture commands executed locally; the scripts generate simulated GitLab section markers.
They are not job traces downloaded from Monash GitLab.

This directory is the development repository for [MY-T05-11](https://git.infotech.monash.edu/fit2109/fit2109-s2-2026/group-assignment/MY-T05-11).

## Analyse a Saved Log

After setup, run:

```bash
bash scripts/triage.sh docs/evidence/obs-002/raw/missing_input.log
```

The terminal report uses the [acceptance contract](docs/analyser-acceptance.md): `Outcome`, `Category`, `Stage`, `Command`, `Evidence` and `Next check`. It gives grouped evidence with original line numbers, justified next checks and any limitations.
Supported categories are dependency installation, module import, test assertion, and missing file/configuration failures, plus success and explicit unknown results.
An import exception during a pip installation is interpreted in installation context rather than automatically classified as an application import failure.

Bash numbers LF-delimited source lines before removing ANSI formatting, handles carriage-return display text, and extracts section markers. Python groups related evidence and applies context-sensitive rules. The source log is unchanged, and source references continue to identify its original LF-delimited lines. CRLF line endings and a final line without LF are supported.
The analyser reads the selected log only; it does not consult case labels, manifests, exit-status sidecar files, or filename clues to choose an answer.

| Entry point | Valid diagnosis report | Invalid input or invocation |
| --- | --- | --- |
| `scripts/triage.sh` | `0`, including failed/unknown jobs; read `Outcome` for the job result | `2` |
| `scripts/analyse.sh` (compatible earlier interface) | `0` for success; `1` for failure/unknown | `2` |

Both entry points use the same normalisation and diagnosis engine. The earlier `analyse.sh` format retains its `Status`/`Section` fields and exit-code behaviour.

Unknown means the available evidence does not justify one supported diagnosis. Truncated output, unsupported failures, conflicting independent failures, or unreliable execution context can produce this result. Section markers alone do not establish success, an exit status, or skipped stages. The tool reports symptoms and next checks; it cannot establish why a file disappeared or whether the application or test expectation is wrong without further human inspection.
A later command with shell control operators remains unconfirmed even if its output says `Command exited with status 0`; punctuation inside quoted arguments does not by itself make a command compound.
Inputs must be nonempty readable UTF-8 text files; directories and binary/NUL-containing inputs are rejected. Quote paths containing spaces.

The six archived scenario logs and regression cases are development inputs. The separate first-run evaluation and participant comparison are recorded below.

## Recorded Evaluation

The [eight-step evidence archive](docs/evidence/evaluation-20261104/README.md) contains the twelve new evaluation logs, Ian-reviewed answers, original reports, scoring, separate development retests and participant records. English reading copies preserve the recorded answers and scores; exact original source records are sealed separately with checksums.

Jason's first run (`7dbfafe`, Python 3.12.16) classified supported failures in 8/8 cases, healthy cases in 2/2 and unknown cases in 2/2, meeting the separate proposal targets. Outcome, Stage and Command were correct in all twelve reports. All 114 cited lines were accurate, but only 54/77 required lines were cited: complete evidence coverage was 0/12 reports and next checks scored 9/12. These original results are retained.

After the evidence and next-check fixes, development retests covered 77/77 required lines in 12/12 reports, with 181/181 accurate citations, and the three deficient suggestions were revised and accepted by Tai. These retests used disclosed inputs and are not new independent held-out evaluations.

Three external classmates completed 36 tasks using the corrected version (`0bcd6a4`):

| Measure | Manual (18 tasks) | Tool-assisted (18 tasks) |
| --- | --- | --- |
| Mean time per task | 63.72 s | 48.06 s |
| Category correct | 18/18 | 18/18 |
| All four core fields correct, strict | 16/18 | 18/18 |
| Predefined four-part evidence complete | 8/18 | 17/18 |

The observed mean time reduction was 15.67 seconds (24.59%). This small descriptive study involved three participants, method orders split 2:1 and short controlled logs already used to improve the tool. It does not establish a general productivity gain or improved classification accuracy. Four-part evidence completeness differs from full required-line-list coverage; see the [comparison and limitations](docs/evidence/evaluation-20261104/trials/comparison.md) for definitions and scoring details.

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
This application is the target of the analyser; it uses the Python standard library with no third-party dependencies.

## Run One Scenario

```bash
bash scripts/run_case.sh missing_input
```

This command produces a real `FileNotFoundError` and exits with status `1`.
Each run creates a temporary project copy and injects the fault into that copy, leaving the original application unchanged.
The demonstration saves logs, exit codes and analyser reports under `artifacts/logs/`; `manifest.json` records expected and actual reproduction and diagnosis results. Only the separate demo checker reads these expectations; the analyser receives the log path alone.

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
| Week 10: Data Wrangling, including input inspection, extraction, transformation, and summarisation | Bash normalisation and section extraction followed by Python evidence grouping and contextual classification | Implemented; first-run evaluation and separate development retests archived |
| Week 8: Automated testing with `unittest` and regression checks | Verify scenarios, analyser rules and Bash-to-Python integration with scripts/test.sh | Development tests implemented; GitLab runner execution out of scope |
| Week 6: `venv` and reproducible environments | Create a project environment with Python 3.12 and exclude locally generated environment files | Implemented |
| Weeks 4–5: Git branches, merge requests, and review | Record each member's actual development and independent review | Branch/MR workflow established; member contributions and peer reviews continue |

Week 8 logging and debugging methods may support explanations of diagnostic evidence.
The CSV application is the project being diagnosed; its data processing does not replace the analyser's own substantive use of Week 10 techniques.

## Execution Scope

No course GitLab runner is provided. Run setup, tests and the demonstration locally with Bash and Python 3.12 in a virtual environment.
Scenario logs capture real command output and exit statuses; only GitLab section formatting and final status text are simulated. Section markers follow the [documented GitLab format](https://docs.gitlab.com/ci/jobs/job_logs/#create-custom-collapsible-sections).
`.gitlab-ci.yml` permits only UI-triggered pipelines; GitLab runner execution and compatibility testing are outside the project scope. Candidate clean-extraction verification on the unit server is recorded below.

## Submission Archive

Use `git archive --format=zip -o project.zip HEAD` from the intended submission
commit. The export excludes `.mailmap`, which remains in GitLab for contributor
attribution. Archived evidence replaces personal account names in home paths
with placeholders. Log lines, results and exit statuses retain their original
ordering and meaning. Evidence checksum lists cover the distributed copies.

## Clean-Extraction Verification on the Unit Server

Use the non-Docker route: Bash and Python 3.12 in a fresh virtual environment. The project has no third-party Python dependencies; setup uses `requirements.txt` with package indexes disabled. No system packages, fixed ports or files from another checkout are required.

Copy the project ZIP to the unit server and extract it into a new directory, without copying an existing `.venv/` or `artifacts/`. For a ZIP whose repository files are at its root, run:

```bash
verification_dir=$(mktemp -d "$PWD/fit2109-check.XXXXXX")
python3.12 -m zipfile -e project.zip "$verification_dir"
cd "$verification_dir"
bash scripts/setup.sh
bash scripts/test.sh
bash scripts/demo.sh
```

If necessary, select the server's Python 3.12 executable with `TRIAGE_PYTHON=/absolute/path/to/python3.12 bash scripts/setup.sh`. Apply this override to setup only; subsequent commands should select the project's new `.venv`. Expected results are 94 passing tests and both 6/6 demo summaries. Record the archive SHA-256, source revision, server environment, exact commands, complete output and command exit statuses. Fault-scenario job failures are expected; setup, test and demo must themselves exit zero.

On 5 November 2026, Tai ran the candidate ZIP on `fit2109s2.rep.monash.edu` (Linux, Python 3.12.3). Setup, all 94 tests and both 6/6 demo checks passed with exit status 0; all 222 packaged source files were unchanged. The first capture-wrapper run kept forcing the system interpreter after setup and failed three tests because that interpreter lacked pip. Correcting the wrapper's interpreter selection allowed the unchanged project to pass from another fresh extraction. Both attempts, their hashes and the exact README used are preserved in the [verification record](docs/evidence/unit-server-20261105/README.md).

The tested candidate used committed application code from `be34a7f` plus a README-only overlay; it is distinct from the final submission ZIP. Preserve this source identity when packaging the final committed project, and repeat verification if application code or setup instructions change.

## Complete Team Observations

Follow the [observation instructions](docs/real-observation.md): inspect the saved local execution logs, record actual member investigation, and have another member independently reproduce and verify the result.
OBS-002 preserves six controlled local cases. Tai's original untimed investigation and Jason's reproduction checks covered the healthy, missing-input and assertion-failure cases, including command outcomes, evidence, the controlled causes and source preservation. The analyser was added afterwards; the later twelve-case evaluation, three-classmate comparison and candidate unit-server checks are recorded separately above. GitLab runner execution is outside scope.
For failures encountered during development, record the original command, log, verified cause, and investigation process.
Keep injected faults labelled as injected; do not describe them as incidents the team previously encountered.
Record observations in [the observation record](docs/real-observation.md) and have another member check them.

## Repository Structure

See the [first-slice acceptance contract](docs/analyser-acceptance.md) and
`tests/test_triage_acceptance.py`; named member reviews of the integrated interface remain pending.
Task lists: [Tai](docs/TaiChen_TODO.md), [Ian](docs/Ian_TODO.md),
[Jason](docs/Jason_TODO.md).

```text
scripts/                  Setup, demonstration, tests, log normalisation and analyser entry point
scenario/csv-report/      Independently written target application and inputs
scenario/cases.json       Fault origins, expected categories, exit codes, and evidence
tests/                    Automated tests
src/                      Deterministic Python evidence grouping, diagnosis and terminal reporting
docs/scenario.md          Scenario description
docs/real-observation.md  Actual team observation record
docs/evidence/obs-002/    Preserved local logs, exit statuses and execution provenance
docs/evidence/evaluation-20261104/  First-run evaluation, development retests and participant comparison
docs/evidence/unit-server-20261105/  Original server failure, wrapper correction and successful fresh-extraction run
docs/ai-use.md            AI assistance and human verification status
artifacts/                Generated logs and temporary files, excluded from Git
```

See the [scenario description](docs/scenario.md) and [AI use record](docs/ai-use.md) for scope, provenance, and verification details.
