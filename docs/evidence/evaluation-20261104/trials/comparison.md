# Evaluation Results and Manual/Tool Comparison

## Versions and datasets

The original first run used Jason's recorded clean commit
`7dbfafe628ee1dbab803c31959f03be54da88a77` and Python 3.12.16 on Windows/Git Bash.
The independently prepared 12-case set was reviewed by Ian before scoring. It
contains two examples of each supported failure category, two healthy cases and
two unknown cases. Cases 01-11 contain locally captured command output and exit
status with simulated GitLab section markers. Case 12 documents a simulated
termination presentation with a locally captured subprocess exit status of 137.

The team inspected these inputs and answers after the first run and used them to
fix evidence coverage and next-check advice. Therefore, subsequent runs of
`dee8616` and `0bcd6a4` on these inputs are **development retests**, not independent
holdout evaluations. Participant comparisons used `0bcd6a4`, whose reports are
preserved in `tool_reports/`. The participants had not previously seen the cases
or answers, although the tool had already been tuned on this set.

## Original first-run findings

| Measure | Original result |
|---|---:|
| Supported-category classification; target at least 7/8 | 8/8 |
| Healthy recognition; target 2/2 | 2/2 |
| Unknown classification; target 2/2 | 2/2 |
| Outcome / Stage / Command | 12/12 each |
| Accurate cited source lines | 114/114 |
| Frozen required lines covered | 54/77 |
| Reports covering the entire required list | 0/12 |
| Next-check criterion | 9/12 |

The category goals were met independently of the evidence and advice deficiencies.
The missing evidence consisted mainly of stage markers, test headers/counts and
installation/background context. Advice was too generic for TimeoutError, an
unavailable imported name and an exit-137 failure without command details.
Tai accepted the first-run scoring; the original results were not overwritten.

The evidence-only retest covers all 77 required lines in all 12 reports, with
181/181 accurate citations. The next-check retest changes only the three reported
suggestions and retains all other report content. Tai confirmed acceptance of
the revised advice. Neither retest establishes new independent accuracy.

## Participant procedure

Three external classmates completed 12 tasks each, for 36 responses: 18 manual
and 18 tool-assisted. P1 and P3 inspected A manually, then B with the tool; P2
used the tool for A, then inspected B manually. A contains cases 01-06 and B
cases 07-12; both contain one case from each of the six outcome/category groups.
Each participant saw each formal log only once. The source records P3's
pre-trial draw with seed `20261105`; the resulting method-order split is 2:1.

All participants practised on the same separate missing_input development case,
manually and then with the tool. The same local MacBook was used; the analyser
ran under Python 3.12.14. Timing started when a case was opened and ended when
the answer was submitted, with a 300-second limit. Tai confirmed actual timing,
live tool execution after timing began, retention of original responses and a
four-part evidence rubric defined before the experiment. All tasks completed.

Both methods answered Outcome, Category, Stage, Command, Evidence and Next check.
The four evidence components were final status, section, command and key
diagnostic lines. Original records, English translations and supplied grades are
retained separately; translations do not repair participant errors.

## Descriptive results

| Measure | Manual (18 responses) | Tool-assisted (18 responses) |
|---|---:|---:|
| Mean time per task | 63.72s | 48.06s |
| Median time per task | 60.50s | 44.00s |
| Time range | 35-108s | 31-83s |
| Completed within 300s | 18/18 | 18/18 |
| Outcome correct | 18/18 | 18/18 |
| Category correct | 18/18 | 18/18 |
| Stage correct | 17/18 | 18/18 |
| Command correct, strict prefix rule | 17/18 | 18/18 |
| Command correct, ignoring leading `$ ` | 18/18 | 18/18 |
| All four core fields correct, strict | 16/18 | 18/18 |
| All four core fields correct, lenient | 17/18 | 18/18 |
| Predefined four-part evidence completeness | 8/18 (44.4%) | 17/18 (94.4%) |
| Mean evidence components present | 3.33/4 | 3.94/4 |
| Citation accuracy, supplied per-response ratings | 18/18 | 18/18 |
| Reasonable next check, supplied ratings | 18/18 | 18/18 |

Raw responses and CSV entries match for all 36 tasks. Core-field correctness,
strict/lenient command handling and summary arithmetic were recalculated against
the reviewed key. The evidence-component, citation and next-check ratings above
are the supplied semantic grades; arithmetic checks alone do not independently
establish their correctness. Citation grades are per response, not counts of
individual literal line matches: participant extracts often paraphrase ranges.

P2 entered Stage=test for case12 without section-local failure evidence. P3
retained `$ ` before the case06 command; its content was correct under lenient
scoring. These are different kinds of error and should not be combined into a
claim that the tool improved failure classification, since classification was
18/18 under both methods.

The pooled mean reduction was 15.67 seconds per task (24.59%). All three
participants recorded lower mean times in their tool-assisted condition:

| Participant | Manual mean | Tool mean |
|---|---:|---:|
| P1 | 66.50s | 47.67s |
| P2 | 59.33s | 49.67s |
| P3 | 65.33s | 46.83s |

As a secondary sensitivity check, restricting the data to the balanced P1/P2
pair gives means of 62.92s versus 48.67s, an observed reduction of about 22.65%.
This is a post hoc descriptive check, not a new experiment or significance test.

## Evidence metrics and limitations

The predefined four-part measure is distinct from the original tool-evaluation
key's full required-line list. A secondary audit of the line numbers explicitly
listed in participant responses covers the whole frozen list in 2/18 manual
responses and 16/18 tool-assisted responses. In the tool condition, P2 omitted
case04's L12-L13 test results and case06's L10 section marker. The analyser's
complete report does not guarantee that a participant copies every required line.
This secondary audit does not replace the predefined four-part scores.

There are three participants, not 36 independent subjects. Method orders are
split 2:1, participant skill and learning can affect times, and different cases
were used under each method for a participant. The logs are short, controlled
examples; the tool was tuned on them before the comparison. General developer
productivity gains and statistical significance are not established. Successful
short logs show limited benefit: case09 averages 35.0s manually and 33.5s with
the tool. Unknown cases still prompted source-log inspection.

Within this small study, tool assistance was associated with faster completion
and more complete evidence collection, while both methods classified every task
correctly. The original first-run deficiencies, post-fix retests and participant
results should remain separate in the final report. Unit-server verification
and insertion into the submitted report remain separate delivery tasks.
