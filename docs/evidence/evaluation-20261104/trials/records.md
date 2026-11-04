# Manual/Tool Trial Records (English Translation)

This is a translation of the supplied participant records, not new participant data.
The exact original Chinese records, including feedback and annotations, are in
`../provenance/source-records.zip`. Evidence paraphrases and omission annotations
are preserved as supplied; they are not expanded into complete tool tracebacks.

## Method and provenance

- Device: one local MacBook, macOS arm64. Analyser: Python 3.12.14.
  Case capture: separate Python 3.9.6 virtual environments.
- Tool commit: `0bcd6a48c025b56c599051b8e207643f5ab5142f`.
- A: case01-case06. B: case07-case12. Each includes four supported failures,
  one healthy case and one unknown case.
- P1 and P3: manual A, then tool B. P2: tool A, then manual B.
  The source records P3's pre-trial draw with fixed seed `20261105`;
  this is a recorded seed, not a claimed experiment date.
- Practice: the same missing_input development log, first manually then with
  the tool, before formal timing. Recorded practice times: P1 95s, P2 88s, P3 102s.
- Time limit: 300s per case; all 36 recorded tasks completed within this limit.
- Tai confirmed all three were external classmates unfamiliar with the cases
  and answers; timings were actual, tool commands ran live after timing began,
  original responses were retained, and the four-part rubric was predefined.
- Each participant saw each formal case once, under one method. No formal
  answers were disclosed between rounds. Both methods used the same task fields.

## Submitted responses

### P1 - case01.log

```text
Participant: P1
Round/method: Round 1 / manual
Group: A
Case: case01.log
Time (seconds): 74
Status: completed
Outcome: failed
Category: import_failure
Stage: test
Command: python -m unittest discover -s tests -v
Evidence: L11: $ python -m unittest discover -s tests -v; L25-L27: File normaliser.py line 1, import zoneinfo_ext -> ModuleNotFoundError: No module named 'zoneinfo_ext'; L38: ERROR: Job failed: exit code 1 (L10 section-start reference omitted)
Next check: Check whether zoneinfo_ext imported by normaliser.py is misspelled or not installed in the environment.
```

### P1 - case02.log

```text
Participant: P1
Round/method: Round 1 / manual
Group: A
Case: case02.log
Time (seconds): 68
Status: completed
Outcome: failed
Category: test_assertion
Stage: test
Command: python -m unittest discover -s tests -v
Evidence: L10: section_start:1793810202:test; L11: $ python -m unittest discover -s tests -v; L16: FAIL: test_two_point_window; L20-L21: AssertionError: Lists differ: [5.0, 15.0, 25.0] != [10.0, 15.0, 25.0]; L42: ERROR: Job failed: exit code 1
Next check: Check the expected list at test_stats_window.py line 9 and rolling_mean's calculation for the first window.
```

### P1 - case03.log

```text
Participant: P1
Round/method: Round 1 / manual
Group: A
Case: case03.log
Time (seconds): 49
Status: completed
Outcome: failed
Category: dependency_installation
Stage: install
Command: python -m pip install --no-index -r requirements.txt
Evidence: L08: $ python -m pip install --no-index -r requirements.txt; L09-L10: ERROR: No matching distribution found for markdown-it-py==3.0.0; L15: ERROR: Job failed: exit code 1 (L07 install-section reference omitted)
Next check: Check markdown-it-py==3.0.0 in requirements.txt and the offline package-source configuration.
```

### P1 - case04.log

```text
Participant: P1
Round/method: Round 1 / manual
Group: A
Case: case04.log
Time (seconds): 38
Status: completed
Outcome: success
Category: success
Stage: test
Command: python -m unittest discover -s tests -v
Evidence: L11: $ python -m unittest discover -s tests -v; L16: Ran 2 tests in 0.000s; L18: OK; L23: Job succeeded (L10 test-section reference omitted)
Next check: The job and tests passed; no investigation is required.
```

### P1 - case05.log

```text
Participant: P1
Round/method: Round 1 / manual
Group: A
Case: case05.log
Time (seconds): 62
Status: completed
Outcome: failed
Category: file_or_configuration
Stage: test
Command: python -m unittest discover -s tests -v
Evidence: L10: section_start:1793810502:test; L11: $ python -m unittest discover -s tests -v; L20-L21: renderer.py line 6; L28: FileNotFoundError: ... '/private/tmp/fit2109_holdout_workspaces/invoice_renderer/templates/header.txt'; L38: ERROR: Job failed: exit code 1
Next check: Check whether invoice_renderer/templates/header.txt exists and how renderer.py line 6 constructs the path.
```

### P1 - case06.log

```text
Participant: P1
Round/method: Round 1 / manual
Group: A
Case: case06.log
Time (seconds): 108
Status: completed
Outcome: failed
Category: unknown
Stage: test
Command: python scripts/check_latency.py
Evidence: L10: section_start:1793810602:test; L11: $ python scripts/check_latency.py; L16-L17: TimeoutError: healthcheck probe timed out after 3000ms waiting for worker ack; L22: ERROR: Job failed: exit code 1
Next check: The log shows runtime TimeoutError, outside the four supported categories. Check the poll_socket timeout in scripts/check_latency.py and the worker service state.
```

### P1 - case07.log

```text
Participant: P1
Round/method: Round 2 / tool
Group: B
Case: case07.log
Time (seconds): 44
Status: completed
Outcome: failed
Category: test_assertion
Stage: test
Command: python -m unittest -v tests/test_slugify.py
Evidence: L10: test; L11: $ python -m unittest -v tests/test_slugify.py; L15: FAIL: test_collapse_hyphens; L18-L20: AssertionError: 'release--2026--rc1' != 'release-2026-rc1'; L29: FAILED (failures=1); L34: ERROR: Job failed: exit code 1
Next check: Check the assertion at tests/test_slugify.py line 6 and how make_slug in slugify.py handles consecutive spaces or hyphens.
```

### P1 - case08.log

```text
Participant: P1
Round/method: Round 2 / tool
Group: B
Case: case08.log
Time (seconds): 39
Status: completed
Outcome: failed
Category: dependency_installation
Stage: install
Command: python -m pip install --no-index --find-links ./wheels jsonschema==4.23.0
Evidence: L7: install; L8: $ python -m pip install --no-index --find-links ./wheels jsonschema==4.23.0; L9: Looking in links: ./wheels; L10-L11: ERROR: No matching distribution found for jsonschema==4.23.0; L16: ERROR: Job failed: exit code 1
Next check: Check whether ./wheels contains a compatible jsonschema==4.23.0 wheel and check the pip index arguments.
```

### P1 - case09.log

```text
Participant: P1
Round/method: Round 2 / tool
Group: B
Case: case09.log
Time (seconds): 34
Status: completed
Outcome: success
Category: success
Stage: test
Command: python -m unittest -v tests/test_duration.py
Evidence: L10: test; L11: $ python -m unittest -v tests/test_duration.py; L12-L13: ok; L16: Ran 2 tests in 0.000s; L18: OK; L23: Job succeeded
Next check: The tests and job completed successfully; no supported failure is observed.
```

### P1 - case10.log

```text
Participant: P1
Round/method: Round 2 / tool
Group: B
Case: case10.log
Time (seconds): 48
Status: completed
Outcome: failed
Category: import_failure
Stage: test
Command: python -m unittest discover -s tests -v
Evidence: L10: test; L11: $ python -m unittest discover -s tests -v; L17: ImportError: Failed to import test module: test_validators; L23-L25: from validators import verify_expiry_window -> ImportError: cannot import name 'verify_expiry_window' from 'validators'; L36: ERROR: Job failed: exit code 1
Next check: Compare verify_expiry_window imported at tests/test_validators.py line 2 with validators.py's actual definitions and exports; check spelling and circular imports.
```

### P1 - case11.log

```text
Participant: P1
Round/method: Round 2 / tool
Group: B
Case: case11.log
Time (seconds): 42
Status: completed
Outcome: failed
Category: file_or_configuration
Stage: test
Command: python -m unittest discover -s tests -v
Evidence: L10: test; L11: $ python -m unittest discover -s tests -v; L20-L21: tax_calc.py line 6, in load_brackets; L26: FileNotFoundError: [Errno 2] No such file or directory: '.../payroll_tax/config/tax_brackets.json'; L36: ERROR: Job failed: exit code 1
Next check: Check config/tax_brackets.json, the working directory and file-preparation steps to determine why the file is unavailable.
```

### P1 - case12.log

```text
Participant: P1
Round/method: Round 2 / tool
Group: B
Case: case12.log
Time (seconds): 79
Status: completed
Outcome: failed
Category: unknown
Stage: unknown
Command: unknown
Evidence: L1-L2: LOG_ORIGIN=simulated_holdout; L10-L11: test / Starting batch archive verification runner...; L16: ERROR: Job failed: exit code 137
Next check: There is no command echo or specific exception. Obtain the failing command and detailed output, and inspect runner/container termination records and resource limits; exit 137 alone does not prove OOM.
```

### P2 - case01.log

```text
Participant: P2
Round/method: Round 1 / tool
Group: A
Case: case01.log
Time (seconds): 56
Status: completed
Outcome: failed
Category: import_failure
Stage: test
Command: python -m unittest discover -s tests -v
Evidence: L10: test; L11: $ python -m unittest discover -s tests -v; L17: ImportError: Failed to import test module: test_normaliser; L25-L27: normaliser.py line 1 -> ModuleNotFoundError: No module named 'zoneinfo_ext'; L38: ERROR: Job failed: exit code 1
Next check: Check the zoneinfo_ext module name, project files, import path and Python environment. Establish whether it is local or an external dependency first.
```

### P2 - case02.log

```text
Participant: P2
Round/method: Round 1 / tool
Group: A
Case: case02.log
Time (seconds): 47
Status: completed
Outcome: failed
Category: test_assertion
Stage: test
Command: python -m unittest discover -s tests -v
Evidence: L10: test; L11: $ python -m unittest discover -s tests -v; L16: FAIL: test_two_point_window; L19-L21: test_stats_window.py line 9 -> AssertionError: Lists differ: [5.0, 15.0, 25.0] != [10.0, 15.0, 25.0]; L37: FAILED (failures=1); L42: ERROR: Job failed: exit code 1
Next check: Compare actual [5.0, 15.0, 25.0] with expected [10.0, 15.0, 25.0], and check stats_window.py and the test expectation.
```

### P2 - case03.log

```text
Participant: P2
Round/method: Round 1 / tool
Group: A
Case: case03.log
Time (seconds): 36
Status: completed
Outcome: failed
Category: dependency_installation
Stage: install
Command: python -m pip install --no-index -r requirements.txt
Evidence: L7: install; L8: $ python -m pip install --no-index -r requirements.txt; L9-L10: ERROR: Could not find a version / No matching distribution found for markdown-it-py==3.0.0; L15: ERROR: Job failed: exit code 1
Next check: Check the pip command, the markdown-it-py==3.0.0 requirement and offline index settings.
```

### P2 - case04.log

```text
Participant: P2
Round/method: Round 1 / tool
Group: A
Case: case04.log
Time (seconds): 31
Status: completed
Outcome: success
Category: success
Stage: test
Command: python -m unittest discover -s tests -v
Evidence: L10: test; L11: $ python -m unittest discover -s tests -v; L16: Ran 2 tests in 0.000s; L18: OK; L23: Job succeeded
Next check: The job completed normally; there is no failure to investigate.
```

### P2 - case05.log

```text
Participant: P2
Round/method: Round 1 / tool
Group: A
Case: case05.log
Time (seconds): 45
Status: completed
Outcome: failed
Category: file_or_configuration
Stage: test
Command: python -m unittest discover -s tests -v
Evidence: L10: test; L11: $ python -m unittest discover -s tests -v; L20-L21: renderer.py line 6; L28: FileNotFoundError: [Errno 2] No such file or directory: '.../invoice_renderer/templates/header.txt'; L38: ERROR: Job failed: exit code 1
Next check: Check the reported templates/header.txt path, working directory and file-preparation steps to establish why the file is unavailable.
```

### P2 - case06.log

```text
Participant: P2
Round/method: Round 1 / tool
Group: A
Case: case06.log
Time (seconds): 83
Status: completed
Outcome: failed
Category: unknown
Stage: test
Command: python scripts/check_latency.py
Evidence: L11: $ python scripts/check_latency.py; L15-L17: scripts/check_latency.py line 2, in poll_socket -> TimeoutError: healthcheck probe timed out after 3000ms waiting for worker ack; L22: ERROR: Job failed: exit code 1 (L10 test-section reference not transcribed)
Next check: Inspect the scripts/check_latency.py call site, timeout settings and the awaited worker's responsiveness.
```

### P2 - case07.log

```text
Participant: P2
Round/method: Round 2 / manual
Group: B
Case: case07.log
Time (seconds): 58
Status: completed
Outcome: failed
Category: test_assertion
Stage: test
Command: python -m unittest -v tests/test_slugify.py
Evidence: L11: $ python -m unittest -v tests/test_slugify.py; L18-L20: tests/test_slugify.py line 6 -> AssertionError: 'release--2026--rc1' != 'release-2026-rc1'; L34: ERROR: Job failed: exit code 1 (L10 section reference omitted)
Next check: Check slugify.py's conversion of consecutive spaces to hyphens and the assertion at test_slugify.py line 6.
```

### P2 - case08.log

```text
Participant: P2
Round/method: Round 2 / manual
Group: B
Case: case08.log
Time (seconds): 46
Status: completed
Outcome: failed
Category: dependency_installation
Stage: install
Command: python -m pip install --no-index --find-links ./wheels jsonschema==4.23.0
Evidence: L07: section_start:1793810801:install; L08: $ python -m pip install --no-index --find-links ./wheels jsonschema==4.23.0; L10-L11: ERROR: No matching distribution found for jsonschema==4.23.0; L16: ERROR: Job failed: exit code 1
Next check: Check whether ./wheels is missing the jsonschema==4.23.0 package.
```

### P2 - case09.log

```text
Participant: P2
Round/method: Round 2 / manual
Group: B
Case: case09.log
Time (seconds): 35
Status: completed
Outcome: success
Category: success
Stage: test
Command: python -m unittest -v tests/test_duration.py
Evidence: L11: $ python -m unittest -v tests/test_duration.py; L16: Ran 2 tests in 0.000s; L18: OK; L23: Job succeeded (L10 section reference omitted)
Next check: All tests passed; no investigation is needed.
```

### P2 - case10.log

```text
Participant: P2
Round/method: Round 2 / manual
Group: B
Case: case10.log
Time (seconds): 71
Status: completed
Outcome: failed
Category: import_failure
Stage: test
Command: python -m unittest discover -s tests -v
Evidence: L10: section_start:1793811002:test; L11: $ python -m unittest discover -s tests -v; L23-L25: tests/test_validators.py line 2 -> ImportError: cannot import name 'verify_expiry_window' from 'validators'; L36: ERROR: Job failed: exit code 1
Next check: Check whether validators.py defines verify_expiry_window or whether test_validators.py line 2 imports the wrong function name.
```

### P2 - case11.log

```text
Participant: P2
Round/method: Round 2 / manual
Group: B
Case: case11.log
Time (seconds): 54
Status: completed
Outcome: failed
Category: file_or_configuration
Stage: test
Command: python -m unittest discover -s tests -v
Evidence: L11: $ python -m unittest discover -s tests -v; L20: tax_calc.py line 6; L26: FileNotFoundError: ... '/private/tmp/fit2109_holdout_workspaces/payroll_tax/config/tax_brackets.json' (L10 section and L36 final-status references omitted)
Next check: Check whether payroll_tax/config/tax_brackets.json exists and inspect the path in tax_calc.py.
```

### P2 - case12.log

```text
Participant: P2
Round/method: Round 2 / manual
Group: B
Case: case12.log
Time (seconds): 92
Status: completed
Outcome: failed
Category: unknown
Stage: test
Command: unknown
Evidence: L10: section_start:1793811202:test; L11: Starting batch archive verification runner...; L16: ERROR: Job failed: exit code 137
Next check: The log has no command echo or error stack and ends with exit 137. Inspect runner logs or memory limits.
```

### P3 - case01.log

```text
Participant: P3
Round/method: Round 1 / manual
Group: A
Case: case01.log
Time (seconds): 81
Status: completed
Outcome: failed
Category: import_failure
Stage: test
Command: python -m unittest discover -s tests -v
Evidence: L10: section_start:1793810102:test; L11: $ python -m unittest discover -s tests -v; L17: ImportError; L26-L27: import zoneinfo_ext -> ModuleNotFoundError: No module named 'zoneinfo_ext' (L38 final-failure reference omitted)
Next check: Check whether zoneinfo_ext imported at normaliser.py line 1 exists or needs installation.
```

### P3 - case02.log

```text
Participant: P3
Round/method: Round 1 / manual
Group: A
Case: case02.log
Time (seconds): 64
Status: completed
Outcome: failed
Category: test_assertion
Stage: test
Command: python -m unittest discover -s tests -v
Evidence: L11: $ python -m unittest discover -s tests -v; L16: FAIL: test_two_point_window; L21: AssertionError: Lists differ: [5.0, 15.0, 25.0] != [10.0, 15.0, 25.0] (L10 section and L42 final-status references omitted)
Next check: Compare the expectation at test_stats_window.py line 9 with stats_window.py's result.
```

### P3 - case03.log

```text
Participant: P3
Round/method: Round 1 / manual
Group: A
Case: case03.log
Time (seconds): 52
Status: completed
Outcome: failed
Category: dependency_installation
Stage: install
Command: python -m pip install --no-index -r requirements.txt
Evidence: L07: section_start:1793810301:install; L08: $ python -m pip install --no-index -r requirements.txt; L09-L10: ERROR: No matching distribution found for markdown-it-py==3.0.0; L15: ERROR: Job failed: exit code 1
Next check: Check whether the markdown-it-py==3.0.0 dependency from requirements.txt is available in the local package source.
```

### P3 - case04.log

```text
Participant: P3
Round/method: Round 1 / manual
Group: A
Case: case04.log
Time (seconds): 41
Status: completed
Outcome: success
Category: success
Stage: test
Command: python -m unittest discover -s tests -v
Evidence: L10: section_start:1793810402:test; L11: $ python -m unittest discover -s tests -v; L16: Ran 2 tests in 0.000s; L18: OK; L23: Job succeeded
Next check: The tests passed and the job succeeded; no additional action is needed.
```

### P3 - case05.log

```text
Participant: P3
Round/method: Round 1 / manual
Group: A
Case: case05.log
Time (seconds): 59
Status: completed
Outcome: failed
Category: file_or_configuration
Stage: test
Command: python -m unittest discover -s tests -v
Evidence: L11: $ python -m unittest discover -s tests -v; L20: renderer.py line 6; L28: FileNotFoundError: [Errno 2] No such file or directory: '.../templates/header.txt'; L38: ERROR: Job failed: exit code 1 (L10 section reference omitted)
Next check: Check whether templates/header.txt exists and inspect renderer.py line 6.
```

### P3 - case06.log

```text
Participant: P3
Round/method: Round 1 / manual
Group: A
Case: case06.log
Time (seconds): 95
Status: completed
Outcome: failed
Category: unknown
Stage: test
Command: $ python scripts/check_latency.py
Evidence: L10: section_start:1793810602:test; L11: $ python scripts/check_latency.py; L17: TimeoutError: healthcheck probe timed out after 3000ms waiting for worker ack; L22: ERROR: Job failed: exit code 1
Next check: TimeoutError is outside the four supported categories. Manually inspect the scripts/check_latency.py timeout and worker state.
```

### P3 - case07.log

```text
Participant: P3
Round/method: Round 2 / tool
Group: B
Case: case07.log
Time (seconds): 42
Status: completed
Outcome: failed
Category: test_assertion
Stage: test
Command: python -m unittest -v tests/test_slugify.py
Evidence: L10: test; L11: $ python -m unittest -v tests/test_slugify.py; L15: FAIL: test_collapse_hyphens; L18-L20: AssertionError: 'release--2026--rc1' != 'release-2026-rc1'; L29: FAILED (failures=1); L34: ERROR: Job failed: exit code 1
Next check: Check the failing assertion at tests/test_slugify.py line 6 and slugify.py's handling of extra hyphens.
```

### P3 - case08.log

```text
Participant: P3
Round/method: Round 2 / tool
Group: B
Case: case08.log
Time (seconds): 37
Status: completed
Outcome: failed
Category: dependency_installation
Stage: install
Command: python -m pip install --no-index --find-links ./wheels jsonschema==4.23.0
Evidence: L7: install; L8: $ python -m pip install --no-index --find-links ./wheels jsonschema==4.23.0; L9: Looking in links: ./wheels; L10-L11: ERROR: No matching distribution found for jsonschema==4.23.0; L16: ERROR: Job failed: exit code 1
Next check: Check the pip command, jsonschema==4.23.0 version and local ./wheels directory.
```

### P3 - case09.log

```text
Participant: P3
Round/method: Round 2 / tool
Group: B
Case: case09.log
Time (seconds): 33
Status: completed
Outcome: success
Category: success
Stage: test
Command: python -m unittest -v tests/test_duration.py
Evidence: L10: test; L11: $ python -m unittest -v tests/test_duration.py; L12-L13: ok; L16: Ran 2 tests in 0.000s; L18: OK; L23: Job succeeded
Next check: The job completed successfully; no failure needs investigation.
```

### P3 - case10.log

```text
Participant: P3
Round/method: Round 2 / tool
Group: B
Case: case10.log
Time (seconds): 51
Status: completed
Outcome: failed
Category: import_failure
Stage: test
Command: python -m unittest discover -s tests -v
Evidence: L10: test; L11: $ python -m unittest discover -s tests -v; L17: ImportError: Failed to import test module: test_validators; L23-L25: ImportError: cannot import name 'verify_expiry_window' from 'validators'; L36: ERROR: Job failed: exit code 1
Next check: Compare verify_expiry_window imported by tests/test_validators.py with the functions actually defined in validators.py.
```

### P3 - case11.log

```text
Participant: P3
Round/method: Round 2 / tool
Group: B
Case: case11.log
Time (seconds): 44
Status: completed
Outcome: failed
Category: file_or_configuration
Stage: test
Command: python -m unittest discover -s tests -v
Evidence: L10: test; L11: $ python -m unittest discover -s tests -v; L20-L21: tax_calc.py line 6; L26: FileNotFoundError: ... '/private/tmp/fit2109_holdout_workspaces/payroll_tax/config/tax_brackets.json'; L36: ERROR: Job failed: exit code 1
Next check: Check config/tax_brackets.json, the working directory and configuration-file preparation.
```

### P3 - case12.log

```text
Participant: P3
Round/method: Round 2 / tool
Group: B
Case: case12.log
Time (seconds): 74
Status: completed
Outcome: failed
Category: unknown
Stage: unknown
Command: unknown
Evidence: L1-L2: LOG_ORIGIN=simulated_holdout; L10-L11: test / Starting batch archive verification runner...; L16: ERROR: Job failed: exit code 137
Next check: Obtain the failing command echo and detailed output; inspect container or runner termination records and resource limits. Exit 137 alone does not prove OOM.
```

## Participant feedback (translated)

- **P1:** These logs were short, mostly about 15-40 lines. Reading numbered text manually was not slow, and the last error was easy to find. Copying evidence by hand made it easy to omit section_start references. The tool listed the section, command, traceback and final status together, making reference collection easier. For case12, its explicit Stage: unknown helped avoid guessing.

- **P2:** The tool helped fill references quickly, but when case06 returned Category: unknown I still checked the source to see whether an error had been missed. That case took longer than ordinary failures. Manual inspection of group B was also fairly quick. For case12, I saw the startup activity in the test section and entered Stage=test; afterwards I recognised that no section-local failure supported this.

- **P3:** Finding the main error in a short log was not difficult. The inconvenience was scrolling back for command and section_start references and remembering to remove '$ ' from Command. The tool's evidence references were comprehensive. Its next checks for cannot import name and exit 137 were specific and did not imply that exit 137 always proves an out-of-memory failure.
