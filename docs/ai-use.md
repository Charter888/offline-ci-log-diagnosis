# AI Assistance Record

## Build: Scenario and Test Framework

- Review and member-verification date: 16 October 2026.
- Tool: ChatGPT.
- Responsible member: Tai Chen
- Independent verifier and result: Jason Huang personally reproduced `healthy`, `missing_input` and `test_failure`, inspected both failure settings, manually confirmed the total of 13.00 and checked preservation of the original project. See [member records](real-observation.md) and [assertion](evidence/obs-002-jason-01/), [missing-input](evidence/obs-002-jason-02/) and [healthy](evidence/obs-002-jason-03/) evidence.
- AI task and output: Create an independent CSV example application, six reproducible scenarios, Bash scripts, unittest tests, and an initial GitLab CI configuration.
- Human responsibilities: Problem selection, project scope, course technique choices, and final acceptance. The member initiating the task has reviewed and confirmed the AI content.
- Automated verification: With Python 3.12.14, all 9 tests, all 6 scenario reproduction checks, and Bash syntax checks passed. These results do not establish analyser accuracy.
- Decision: Accepted within the three member-verified cases; the remaining three cases are pending member verification. Automated checks do not replace those reviews.
- Verified scope: Real local execution, Tai's manual triage and Jason's reproduction/source checks verified command outcomes, diagnostic evidence, controlled causes and source preservation. The four automation tasks are proposed design choices informed by these checks and AI-assisted discussion; they are not independent user-study results. Faults were controlled and GitLab formatting was simulated.
- Remaining work recorded on 16 October: Review the other three cases, then implement and evaluate the analyser. The implementation update below does not imply member verification of those three cases. No course GitLab runner is provided, so runner execution is outside scope; final unit-server verification remains required. No analyser accuracy or efficiency result is claimed.

Planning/writing assistance: ChatGPT helped compare CI-log diagnosis with Python environment checking and draft requirements, the README and project documentation. Tai/the team selected the direction and scope. Proposal preparation is not counted as an additional technical AI-assisted activity.

## Build: First Analyser Acceptance Slice

- Tool and responsible member: ChatGPT; Tai Chen.
- Assistance: Draft the [first-slice contract](analyser-acceptance.md) and black-box unittest checks using familiar OBS-002 development logs and labelled formatting variants. No held-out logs, answer keys or participant responses were supplied or created.
- Preparation-time verification: The analyser entry point was absent, so the acceptance class was skipped in normal runs and required mode failed. Tai's report review and Jason/Ian's contract review were not recorded.
- Preparation checks: The existing 9 scenario tests passed; the new acceptance class was skipped. Required mode rejected the missing entry point. In-memory checker probes rejected shifted evidence references, an omitted traceback frame and a wrong category; all 53 archived evidence checksums matched. These probes tested the assertions, not an analyser.
- Preparation decision: Draft for member review; not accepted as a verified analyser. Subsequent implementation checks are recorded below; member reviews remain separate.

## Design and Build: Offline Log Analyser

- Date, tool and request: 30 October 2026; Codex; create a branch and implement the proposal's log analyser. Branch: `feature/offline-log-analyser`.
- Contribution: Bash numbering/normalisation and section extraction; Python evidence grouping, contextual rules and terminal reports; development tests and usage documentation. Rules support four failure categories, success and unknown for one primary failure, without runtime AI or answer-metadata lookup.
- Initial development verification: Windows/Git Bash, Python 3.12.16 in the project virtual environment; offline setup and all 43 tests passed (34 analyser, 9 scenario; no skips). Bash syntax and `git diff --check` passed. All six scenarios reproduced, and their fresh logs received the expected CLI categories/exit codes with unchanged source bytes. Reports: ignored `artifacts/diagnoses/`. These checks establish neither independent accuracy nor efficiency.
- Agent review: Counterexamples prompted fixes to command/context recognition, indented and chained tracebacks, repeated wrappers, assertion diffs, and ambiguous/stale status handling. Agent checks do not replace member review.
- Environment: Provisioned Python 3.12 under ignored `artifacts/python-runtime/` without system registration; added native Windows venv-path support and explicit Bash selection in scenario tests. Final verification used the project virtual environment.
- Human review and decision: On 30 October 2026, the user confirmed acceptance of the analyser MVP after receiving the acceptance checklist. Reviewer identity and individual check results were not supplied. Planned roles remain Jason (owner), Ian (rule checker) and Tai (Bash checker); completion of their separate reviews is not inferred.
- Master integration: Resolved the AI-record conflict with `origin/master` (`59fc54d`), retaining both activity histories. Added the shared-engine `triage.sh` contract while preserving `analyse.sh` compatibility and completed healthy-report context. All 54 tests passed with required analyser mode and no skips (37 analyser, 9 scenario, 8 acceptance); Bash syntax checks passed. The demo reproduced 6/6 cases, and both entry points returned expected categories/exit codes for all six fresh logs with unchanged input bytes. These remain development checks; the earlier user acceptance does not establish review of the integrated interface.
- MR !4 review fixes: Reproduced all four user-reported P2 findings in `b0bc806`, then corrected attached shell-operator recognition, independent errors following tracebacks, incomplete exception chains and stale job outcomes. Added eight development API/CLI regression tests, with failures confirmed before the fixes. All 62 tests now pass under Python 3.12 with required analyser mode and no skips; existing acceptance assertions were retained, and the scenario demo passes 6/6. Human re-review remains pending; the MR has not been approved or merged by Codex.
- End-to-end demo update (4 November 2026): At Tai's request, ChatGPT connected scenario execution to saved/displayed triage reports and separate outcome/category checks. Agent-run verification passed all 67 tests and all six reproduction/diagnosis checks; negative tests reject incorrect reports and analyser execution failures. Non-owner review remains pending. These are development checks, not held-out evaluation or measured benefits.
- Remaining work: Three scenario member reviews, 12 independently prepared/frozen held-out logs and answers without AI, scored evaluation and participant trials, and clean-extraction verification on the unit server. All AI-created regression examples remain development inputs; no held-out inputs, keys or participant responses were generated here.
