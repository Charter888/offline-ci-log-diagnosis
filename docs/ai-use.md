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
- Remaining work: Review the other three cases, then implement and evaluate the analyser. No course GitLab runner is provided, so runner execution is outside scope; final unit-server verification remains required. No analyser accuracy or efficiency result is claimed.

Planning/writing assistance: ChatGPT helped compare CI-log diagnosis with Python environment checking and draft requirements, the README and project documentation. Tai/the team selected the direction and scope. Proposal preparation is not counted as an additional technical AI-assisted activity.
