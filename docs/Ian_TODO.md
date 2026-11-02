# Ian — Tasks

Owner: research, Bash processing and aggregate evaluation analysis.
Tick tasks after completing them; use the [acceptance contract](analyser-acceptance.md).

## Now

- [ ] Review the proposed CLI/report interface with Tai and Jason; agree the Bash-to-Python handover format.
- [ ] Implement the Bash entry point: validate input, number original LF lines before ANSI/CR cleanup, extract supported section/command context and pass records to Python.
- [ ] Keep input bytes unchanged and support quoted paths, offline execution and predictable input-error statuses.

## Implementation and evaluation

- [ ] Integrate the first slice with Jason; have Tai review Bash changes and run the shared acceptance tests.
- [ ] Handle malformed/truncated markers and uncertain context without inventing exit statuses or skipped stages.
- [ ] Review Jason's classification rules and supporting development evidence.
- [ ] Review Tai's report findings: unknown-stage attribution depends on a scenario-authored pre-execution note; traceback evidence includes ordinary follow-up output. Check the unknown scenario's actual command/status provenance with Jason before proposing changes.
- [ ] Independently verify Tai's privately prepared 12 held-out logs/key without AI; freeze them before evaluation and keep them from Jason during tuning.
- [ ] Analyse aggregate results, document limitations and verify official sources for the final comparison. Share only permitted aggregates with AI; have Tai check the interpretation.

## Finish

- [ ] Contribute Bash/research/analysis evidence to the final report and record a personal demo contribution.
- [ ] Coordinate the documented clean-extraction setup/test/demo check on the unit server with the team.
