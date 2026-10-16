# Prior A2 Debugging Experience

[Scenario](scenario.md)

## Historical source

Tai Chen's *FIT2109 Assignment 2 Git Inspector Report*, dated 7 October 2026, documents work completed before this group project. The retained source is `report_en.docx` in Tai's A2 work records. Sections 2–3, Section 5 and Appendix A1 provide the relevant account and baseline evidence.

- The pytest baseline recorded **15 failed and 8 passed**.
- Tai traced the 15 failures to **ten functional defects**; several defects affected both parsing and integration tests. This mapping required source/docstring checks and manual CLI checks, not just reading a final test count.
- A separate CLI execution raised `ModuleNotFoundError: No module named 'rich'`. The report records that `rich` was imported but absent from the original `requirements.txt`.
- On 16 October 2026, Tai confirmed that Jason Huang and Ian Zhang had each personally confirmed independently debugging the same provided A2 Python CLI. Only Tai's numerical results and source artefacts are documented here; no counts are attributed to Jason or Ian.

## Retained evidence

- [Original pytest baseline screenshot](evidence/prior-a2/pytest-baseline.png): 15 failed, 8 passed.
- [Original CLI import-failure log](evidence/prior-a2/rich-import-failure.log): command, exit 1 and the missing-rich exception.
- [SHA-256 checksums](evidence/prior-a2/SHA256SUMS.txt).

These are copies of existing A2 evidence, not new executions. The ten-defect mapping is supported by Tai's report, not established by the screenshot alone.

## Relevance and boundaries

This is prior development experience supporting the need to distinguish failure summaries, diagnostic evidence and source-dependent explanations. It supplements the group's completed CSV scenario checks. It is not a GitLab runner observation or a result from the proposed analyser.

A2 used pytest; the new CSV scenario and the analyser's initial supported test format use Python 3.12 unittest. Support for pytest logs and diagnosis of multiple independent root causes are not added to the MVP by citing this experience.

The A2 application, implementation, tests and fixes are not reused in the group project's core logic. These historical artefacts are evidence only and are not runtime fixtures or held-out evaluation inputs. The group project uses its separately constructed CSV scenario and new analyser logic.
