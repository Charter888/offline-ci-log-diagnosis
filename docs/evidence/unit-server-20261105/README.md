# Unit-Server Clean-Extraction Verification

## Candidate and original failure

The candidate archive uses committed application code from
`be34a7f8d5bc7405d60dab59d93096c1f5e7448e` with the updated, uncommitted README
as its sole working-copy overlay. The exact README used is preserved in
`candidate-README.md`; this candidate is not a final committed submission ZIP.

- Project ZIP SHA-256: `f57fe4442e5c847c93548e46d36b28e0903e3c9ac97cbdb6687f7883d1c6859b`.
- Server: `fit2109s2.rep.monash.edu`, Linux, Python 3.12.3.
- Attempt 1: setup exited 0; test exited 1 with three failures among 94 tests;
  demo was not run because the wrapper stopped at the failed test step.
- All 222 packaged source files remained unchanged after the run.
- The original downloaded result for attempt 1 had SHA-256
  `4113607b33349edefa43af7c3b1b78fe14f2743317956aafed4d8b4cbbfa50b0`.
  `attempt-1.zip` and `attempt-1/` preserve its eight files with personal account names in paths replaced.

All three failures trace to `/usr/bin/python3.12: No module named pip` during the
dependency-failure scenario. Setup had created a project virtual environment
with pip, but the ChatGPT-prepared capture wrapper kept exporting the bootstrap
system interpreter through `TRIAGE_PYTHON` for test/demo. That override took
precedence over the newly created `.venv`. The expected pip installation error
was therefore never generated, affecting the scenario check and two demo tests.
The failure does not establish an analyser classification defect.

## Wrapper correction and local regression

Wrapper v2 clears `TRIAGE_PYTHON` after successful setup so that the project's
existing interpreter selection uses `.venv`, matching the README's separate
setup/test/demo commands. Metadata preserves both the bootstrap and runtime
interpreter paths. The application archive and all 94 tests are unchanged.

A local macOS Python 3.12.14 virtual environment created with `--without-pip`
reproduced the same three failures with wrapper v1. Wrapper v2 then passed all
94 tests and both 6/6 demo checks from a fresh extraction of the same ZIP. The
local regression result archives with account names masked are in `local-regression/`. These are
local checks of the wrapper correction, not unit-server success evidence.

## Successful fresh-extraction run

Tai ran wrapper v2 on `fit2109s2.rep.monash.edu` from 00:46:17 to 00:46:31 UTC
on 5 November 2026 (08:46 Malaysia time), using the same candidate ZIP.

| Step | Exit status | Recorded result |
|---|---:|---|
| Setup | 0 | New project `.venv` created |
| Test | 0 | 94 tests pass (9.487s) |
| Demo | 0 | Scenario checks 6/6; diagnosis checks 6/6 |
| Source integrity | 0 | All 222 packaged source files unchanged |
| Capture wrapper | 0 | Full evidence archived |

The bootstrap executable is `/usr/bin/python3.12`; test/demo use the extracted
project's `.venv/bin/python`. Captured metadata identifies Linux and Python
3.12.3. The downloaded wrapper matches the locally corrected v2 file byte for
byte. No global server package installation or application-code change was made.

The original successful result ZIP had SHA-256
`3f4cd0fdc57db9554ff7719824679d4cc691043087a5f806950a8eaf05030c41`.
`attempt-2.zip` and `attempt-2/` preserve its nine files with personal account
names in paths replaced. `SHA256SUMS.txt` covers the copies distributed here.

## Scope

Candidate unit-server verification passed. This does not claim that a later final
submission ZIP has already been tested: it must retain the verified application
source and setup procedure. The candidate's only uncommitted overlay was the
preserved README; subsequent verification-summary edits are separate from that
exact captured copy. Repeat verification if application/setup behaviour changes.
