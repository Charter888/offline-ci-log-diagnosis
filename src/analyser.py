"""Evidence-based diagnosis of numbered log records produced by Bash.

Only the supplied records are used. Scenario definitions, filenames, source files
and answer keys are deliberately outside the diagnostic interface.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from pathlib import Path
import re
import shlex
import sys


@dataclass(frozen=True)
class LogLine:
    number: int
    text: str
    kind: str = "line"
    section: str = ""


@dataclass
class Diagnosis:
    category: str
    status: str
    section: str | None = None
    command: str | None = None
    evidence: list[LogLine] = field(default_factory=list)
    next_checks: list[str] = field(default_factory=list)
    limitations: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class _Context:
    line: LogLine
    section: str | None
    command: str | None
    command_line: LogLine | None
    operation: int


@dataclass
class _Failure:
    category: str
    context: _Context
    evidence: list[LogLine]
    incomplete: bool = False


# unittest assertion diffs contain '+ ...' lines. Only the supported shell
# prompt is a command boundary; diff text must stay in its traceback block.
_COMMAND = re.compile(r"^\$\s+(.+)$")
_EXCEPTION = re.compile(
    r"^(?P<name>(?:[A-Za-z_]\w*\.)*[A-Za-z_]\w*(?:Error|Exception)|"
    r"SystemExit|KeyboardInterrupt)(?::.*)?$"
)
_FAILED_JOB = re.compile(r"^(?:ERROR:\s*)?Job failed(?::.*)?$")
_FAILED_TESTS = re.compile(r"^FAILED\s*\((.*)\)$")
_PIP_ERROR = re.compile(
    r"^(?:ERROR:\s*(?:Could not find a version|No matching distribution found|"
    r"Cannot install|ResolutionImpossible|Could not build wheels|Failed building wheel)|"
    r"error: subprocess-exited-with-error|ERROR:)"
)
_PIP_SPECIFIC = re.compile(
    r"No matching distribution found|Could not find a version that satisfies|"
    r"ResolutionImpossible|Could not build wheels"
)
_ERROR_SIGNAL = re.compile(r"^(?:ERROR|FATAL)(?::|\s)")
_TEST_HEADER = re.compile(r"^(?:ERROR|FAIL): \S+ \(.+\)$")
_TEST_RESULT = re.compile(
    r"^\S+ \(.+\) \.\.\. (?:ok|FAIL|ERROR|skipped(?: .*)?|expected failure|unexpected success)$"
)
_TEST_COUNT = re.compile(r"^Ran \d+ tests? in .+$")
_SEPARATOR = re.compile(r"^[=\-]{5,}$")
_NEXT_CHECKS = {
    "dependency_installation": [
        "Check the pip command, requested versions, package availability and index settings.",
        "For a build error, inspect the grouped build output and build requirements; the log alone does not establish the source-level cause.",
    ],
    "import_failure": [
        "Check the named module, project files, import path and the selected Python environment.",
        "Determine whether it is a local module or an external dependency before installing anything.",
    ],
    "file_or_configuration": [
        "Check the reported path, configuration, working directory and file preparation steps.",
        "Verify why the file is unavailable; a missing-file message alone does not explain its absence.",
    ],
    "test_assertion": [
        "Inspect the failing assertion and compare its actual and expected values with the input data and specification.",
        "Verify both application behaviour and the test expectation before deciding which needs changing.",
    ],
    "unknown": [
        "Obtain the failing command echo and detailed command output, or rerun with tracing if needed.",
        "Check unsupported errors against source or configuration before assigning a cause.",
    ],
    "success": ["No supported failure was observed in this completed job log."],
}


def _contexts(lines: list[LogLine]) -> tuple[list[_Context], list[str]]:
    """Track section scope without borrowing a command from a completed section."""
    frames: list[tuple[str, str | None, LogLine | None, int]] = []
    command = None
    command_line = None
    operation = 0
    contexts = []
    limitations = []
    for line in lines:
        if line.kind == "section_start":
            frames.append((line.section, command, command_line, operation))
            operation = line.number
            command = command_line = None
        elif line.kind == "section_end":
            if not frames or frames[-1][0] != line.section:
                limitations.append(f"Unmatched section end at L{line.number}; section context is unreliable.")
                frames.clear()
                command = command_line = None
                operation = line.number
            else:
                _, command, command_line, operation = frames.pop()
        elif line.kind == "malformed_marker":
            limitations.append(f"Malformed section marker at L{line.number}; section context is unreliable.")
            frames.clear()
            command = command_line = None
            operation = line.number
        else:
            match = _COMMAND.match(line.text)
            if match:
                command = match.group(1)
                command_line = line
                operation = line.number
        contexts.append(_Context(line, frames[-1][0] if frames else None,
                                 command, command_line, operation))
    if frames:
        limitations.append("The log ends with an unclosed section; it may be truncated.")
    return contexts, limitations


def _has_shell_control(command: str) -> bool:
    """Keep quoted/escaped argument punctuation distinct from shell operators."""
    quote = None
    escaped = False
    for character in command:
        if escaped:
            escaped = False
            continue
        if quote == "'":
            if character == "'":
                quote = None
            continue
        if character == "\\":
            escaped = True
            continue
        if quote == '"':
            if character == '"':
                quote = None
            continue
        if character in "'\"":
            quote = character
        elif character in ";&|\n":
            return True
    return False


def _command_type(command: str | None) -> str | None:
    """Recognise a direct invocation, not a tool name inside echoed text."""
    if not command:
        return None
    try:
        arguments = shlex.split(command)
    except ValueError:
        return None
    if not arguments or _has_shell_control(command):
        return None
    executable = arguments[0].replace("\\", "/").rsplit("/", 1)[-1].lower()
    if re.fullmatch(r"python(?:\d+(?:\.\d+)*)?(?:\.exe)?", executable):
        if arguments[1:4] == ["-m", "pip", "install"]:
            return "pip_install"
        if arguments[1:3] == ["-m", "unittest"]:
            return "unittest"
    if re.fullmatch(r"pip(?:\d+(?:\.\d+)*)?(?:\.exe)?", executable) and arguments[1:2] == ["install"]:
        return "pip_install"
    return None


def _is_pip(context: _Context) -> bool:
    return _command_type(context.command) == "pip_install"


def _is_echoed_literal(context: _Context) -> bool:
    """Match output from one quoted echo argument without shell expansion."""
    match = re.fullmatch(r"""echo\s+(['"])(.*)\1""", (context.command or "").strip())
    if not match:
        return False
    quote, output = match.groups()
    if quote in output or "\\" in output:
        return False
    if quote == '"' and any(character in output for character in "$`"):
        return False
    return context.line.text == output


def _category(name: str, context: _Context, unittest_output: bool = False) -> str:
    if _is_pip(context):
        return "dependency_installation"
    name = name.rsplit(".", 1)[-1]
    if name in {"ModuleNotFoundError", "ImportError"}:
        return "import_failure"
    if name in {"FileNotFoundError", "NotADirectoryError", "IsADirectoryError"}:
        return "file_or_configuration"
    if name == "AssertionError":
        # An assertion outside a supported unittest invocation is not a test diagnosis.
        if unittest_output or _command_type(context.command) == "unittest":
            return "test_assertion"
    return "unknown"


def _unique(lines: list[LogLine]) -> list[LogLine]:
    return sorted({line.number: line for line in lines}.values(), key=lambda line: line.number)


def _supporting_evidence(contexts: list[_Context], evidence: list[LogLine],
                         sparse_unknown: bool) -> list[LogLine]:
    """Explain the selected diagnosis without changing its classification/context."""
    evidence = list(evidence)
    # The documented local-log preamble describes provenance, not a failure.
    if contexts and contexts[0].line.text.startswith("LOG_ORIGIN="):
        for context in contexts[:3]:
            line = context.line
            if line.kind != "line" or _COMMAND.match(line.text) or not line.text.strip():
                break
            evidence.append(line)

    if sparse_unknown:
        # Without a diagnostic block, retain bounded recent activity. These
        # lines cannot establish a failing command/stage or a source-level cause.
        activity = [c.line for c in contexts if c.line.kind == "line"
                    and c.line.text.strip() and not _FAILED_JOB.fullmatch(c.line.text.strip())
                    and c.line.text.strip() != "Job succeeded"]
        evidence.extend(activity[-3:])

    selected = {line.number for line in evidence}
    operations = {c.operation for c in contexts if c.line.number in selected
                  and c.line.kind == "line"
                  and not _FAILED_JOB.fullmatch(c.line.text.strip())
                  and c.line.text.strip() != "Job succeeded"}
    counts = {c.operation for c in contexts if _TEST_COUNT.fullmatch(c.line.text.strip())
              and not _is_echoed_literal(c)}
    summaries = {c.operation for c in contexts
                 if (_FAILED_TESTS.fullmatch(c.line.text.strip())
                     or re.fullmatch(r"OK(?: \(.*\))?", c.line.text.strip()))
                 and not _is_echoed_literal(c)}
    test_operations = counts & summaries
    for context in contexts:
        if context.line.kind != "line" or context.operation not in operations or _is_echoed_literal(context):
            continue
        text = context.line.text.strip()
        unittest_output = (_command_type(context.command) == "unittest"
                           or context.operation in test_operations)
        if unittest_output and (_TEST_HEADER.fullmatch(text) or _TEST_RESULT.fullmatch(text)
                                or _TEST_COUNT.fullmatch(text)):
            evidence.append(context.line)
        elif _is_pip(context) and re.match(r"^Looking in (?:indexes|links):\s*\S", text):
            evidence.append(context.line)

    # Select actual enclosing marker instances, including nested sections;
    # later sections with the same name are separate scopes.
    selected = {line.number for line in evidence}
    sections: list[LogLine] = []
    for context in contexts:
        line = context.line
        if line.kind == "section_start":
            sections.append(line)
        elif line.kind == "section_end":
            if sections and sections[-1].section == line.section:
                sections.pop()
            else:
                sections.clear()
        elif line.kind == "malformed_marker":
            sections.clear()
        elif line.number in selected:
            evidence.extend(marker for marker in sections if marker.text.strip())
    return _unique(evidence)


def _failures(contexts: list[_Context]) -> list[_Failure]:
    """Collect complete traceback blocks; summaries are supporting evidence only."""
    failures: list[_Failure] = []
    consumed: set[int] = set()
    summary_operations = {c.operation for c in contexts if _FAILED_TESTS.fullmatch(c.line.text.strip())}
    test_operations = summary_operations & {
        c.operation for c in contexts
        if re.fullmatch(r"Ran \d+ tests? in .+", c.line.text.strip()) or _TEST_HEADER.fullmatch(c.line.text)
    }
    for index, context in enumerate(contexts):
        if index in consumed or context.line.text.strip() != "Traceback (most recent call last):":
            continue
        block = []
        terminal = None
        cursor = index
        chained = False
        incomplete = False
        indentation = context.line.text[:len(context.line.text) - len(context.line.text.lstrip())] if _is_pip(context) else ""
        while cursor < len(contexts):
            current = contexts[cursor]
            text = current.line.text.strip()
            exception_text = current.line.text
            if indentation and exception_text.startswith(indentation):
                exception_text = exception_text[len(indentation):]
            match = _EXCEPTION.match(exception_text)
            if cursor > index:
                if current.operation != context.operation or current.line.kind != "line":
                    break
                if _SEPARATOR.fullmatch(text) or text.startswith("Ran ") or _TEST_HEADER.fullmatch(text) or _FAILED_TESTS.match(text) or _FAILED_JOB.match(text) or text == "Job succeeded":
                    break
                if text == "Traceback (most recent call last):":
                    if not chained:
                        break
                    # Each chained segment must provide its own final exception.
                    incomplete = incomplete or terminal is None
                    terminal = None
                    chained = False
                elif text.startswith(("During handling of the above exception", "The above exception was the direct cause")):
                    incomplete = incomplete or terminal is None
                    chained = True
                elif _ERROR_SIGNAL.match(exception_text) or _PIP_ERROR.match(exception_text) or (terminal is not None and match):
                    # Leave subsequent signals for the independent-error pass.
                    # pip summaries can still be associated with this block there.
                    break
            if match:
                terminal = match.group("name")
            block.append(current.line)
            consumed.add(cursor)
            cursor += 1
        # unittest's failed-import header is a wrapper, not an independent cause.
        header_index = index - 1
        while header_index >= 0 and contexts[header_index].operation == context.operation and contexts[header_index].line.text.startswith("ImportError: Failed to import test module"):
            block.insert(0, contexts[header_index].line)
            consumed.add(header_index)
            header_index -= 1
        if context.command_line:
            block.append(context.command_line)
        incomplete = incomplete or terminal is None or chained
        category = "unknown" if incomplete else _category(terminal, context, context.operation in test_operations)
        failures.append(_Failure(category, context, _unique(block), incomplete))

    pip_groups: dict[int, _Failure] = {}
    standalone: dict[tuple[int, str], _Failure] = {}
    for index, context in enumerate(contexts):
        if index in consumed or context.line.kind != "line" or _is_echoed_literal(context):
            continue
        text = context.line.text.lstrip() if _is_pip(context) else context.line.text
        exception = _EXCEPTION.match(text)
        if text.startswith("ImportError: Failed to import test module"):
            # Only suppress a wrapper if a subsequent traceback actually consumed it.
            category = "unknown"
        elif exception:
            category = _category(exception.group("name"), context, context.operation in test_operations)
        elif _PIP_ERROR.match(text) and (_is_pip(context) or _PIP_SPECIFIC.search(text)):
            category = "dependency_installation"
        elif _ERROR_SIGNAL.match(text) and not _FAILED_JOB.fullmatch(text):
            # unittest headers describe the following traceback rather than a
            # second error. An isolated header still means insufficient evidence.
            if _TEST_HEADER.fullmatch(text) and any(
                f.context.operation == context.operation and f.context.line.number > context.line.number
                for f in failures
            ):
                continue
            category = "unknown"
        else:
            continue
        if category == "dependency_installation":
            # pip commonly prints multiple messages for one failed installation.
            group = pip_groups.get(context.operation)
            if group is None:
                matching_tracebacks = [f for f in failures if f.context.operation == context.operation and (f.category == category or f.incomplete)]
                if len(matching_tracebacks) == 1:
                    group = matching_tracebacks[0]
                else:
                    group = _Failure(category, context, [])
                    failures.append(group)
                pip_groups[context.operation] = group
        else:
            key = (context.operation, text)
            group = standalone.get(key)
            if group is None:
                group = _Failure(category, context, [])
                standalone[key] = group
                failures.append(group)
        group.evidence.append(context.line)
        if context.command_line:
            group.evidence.append(context.command_line)
        group.evidence = _unique(group.evidence)
    return sorted(failures, key=lambda item: item.context.line.number)


def _next_checks(category: str, status: str, failures: list[_Failure],
                 failure_lines: list[LogLine], context_reliable: bool) -> list[str]:
    """Refine advice from actual failure signals, without assigning new causes."""
    checks = list(_NEXT_CHECKS[category])
    if status != "failure":
        return checks
    if context_reliable and len(failures) == 1 and not failures[0].incomplete:
        exceptions = [(line, _EXCEPTION.match(line.text)) for line in failures[0].evidence]
        exceptions = [(line, match) for line, match in exceptions if match]
        if exceptions:
            line, match = exceptions[-1]
            name = match.group("name").rsplit(".", 1)[-1]
            if category == "unknown" and name == "TimeoutError":
                return [
                    "Inspect the failing command and traceback call site, timeout settings and the awaited service or worker's responsiveness.",
                    "Reproduce with detailed timing and command output before deciding whether to change the timeout.",
                ]
            if category == "import_failure" and name == "ImportError" and re.search(r": cannot import name\b", line.text):
                return [
                    "Compare the name in the failing import statement with the reported module's actual definitions and exports.",
                    "Check spelling, module location/version and possible circular imports before changing dependencies.",
                ]
    if category == "unknown" and not failures and failure_lines and all(
        re.fullmatch(r"(?:ERROR:\s*)?Job failed:\s*exit code 137", line.text.strip())
        for line in failure_lines
    ):
        checks.append(
            "Inspect runner/container termination records and resource limits; exit code 137 alone does not prove an out-of-memory kill."
        )
    return checks


def analyse(lines: list[LogLine]) -> Diagnosis:
    """Diagnose one completed job conservatively, retaining original evidence."""
    contexts, limitations = _contexts(lines)
    failures = _failures(contexts)
    limitations.extend(
        f"Incomplete traceback or exception chain at L{failure.context.line.number}; obtain the missing final exception."
        for failure in failures if failure.incomplete
    )
    success_lines = [c.line for c in contexts if c.line.kind == "line" and c.line.text.strip() == "Job succeeded"]
    failure_lines = [c.line for c in contexts if c.line.kind == "line" and _FAILED_JOB.fullmatch(c.line.text.strip())]
    test_summaries = [c for c in contexts if c.line.kind == "line" and _FAILED_TESTS.fullmatch(c.line.text.strip())]
    exit_details = [c for c in contexts if re.match(r"^Command exited with status [1-9]\d*\b", c.line.text)]
    evidence = [line for failure in failures for line in failure.evidence]
    evidence.extend(c.line for c in test_summaries)
    evidence.extend(failure_lines + success_lines)
    evidence.extend(c.line for c in exit_details)

    # A unittest count can reveal multiple independent failures even if details
    # were omitted. Repeated summaries do not increase this count.
    for context in test_summaries:
        count = sum(int(n) for n in re.findall(r"(?:failures|errors)=(\d+)", context.line.text))
        if count > 1:
            limitations.append(f"L{context.line.number} reports {count} test failures/errors; the MVP supports one primary failure.")
            break
    if not success_lines and not failure_lines:
        limitations.append("No final job status was found; completion cannot be established from section markers or partial output.")
    substantive = [c.line for c in contexts if c.line.text.strip()]
    final_status_known = bool(substantive and substantive[-1] in success_lines + failure_lines)
    if (success_lines or failure_lines) and not final_status_known:
        limitations.append("Output continues after the reported job status; the final job outcome is not established.")
        last_status = max(line.number for line in success_lines + failure_lines)
        evidence.extend(c.line for c in contexts if c.line.number > last_status and _COMMAND.match(c.line.text))
        evidence.append(substantive[-1])
    if success_lines and (failure_lines or failures or test_summaries):
        limitations.append("Success status conflicts with failure evidence; a single job outcome cannot be established.")
    if len(failures) > 1:
        limitations.append("Multiple independent failure signals were found; the MVP cannot select one primary cause.")
    if len(failures) == 1 and failures[0].category == "unknown":
        limitations.append("The error is unsupported or has insufficient execution context for a supported classification.")
    if failure_lines and not failures:
        limitations.append("The job failed, but its summary does not identify a supported cause.")
    failure_operations = {failure.context.operation for failure in failures}
    unmatched_summaries = [
        context for context in test_summaries + exit_details
        if context.operation not in failure_operations
    ] if failures else []
    if unmatched_summaries:
        limitations.append("A command failure summary has no matching diagnostic evidence in its operation.")
        evidence.extend(context.command_line for context in unmatched_summaries if context.command_line)

    # Zero-exit text confirms only a simple command's own operation. A compound
    # command can echo that text before another component fails.
    successful_exits = [
        context for context in contexts
        if context.line.kind == "line" and context.command_line is not None
        and re.fullmatch(r"Command exited with status 0\.?", context.line.text)
        and not _has_shell_control(context.command or "")
        and not _is_echoed_literal(context)
    ]
    successful_operations = {context.operation for context in successful_exits} - (
        failure_operations | {context.operation for context in test_summaries + exit_details}
    )

    # A new command can fail without its own traceback or exit-detail line.
    # Keep an earlier diagnosis only when later commands are confirmed successful.
    later_commands = [
        context for context in contexts
        if context.line.kind == "line" and _COMMAND.match(context.line.text)
        and context.line.number > failures[0].context.line.number
    ] if len(failures) == 1 else []
    later_operations = {context.operation for context in later_commands}
    unresolved_commands = [
        context for context in later_commands if context.operation not in successful_operations
    ]
    evidence.extend(context.line for context in later_commands)
    evidence.extend(context.line for context in successful_exits if context.operation in later_operations)
    if unresolved_commands:
        limitations.append("A later command has no matching diagnostic evidence; the earlier error does not establish the final cause.")

    status = "failure" if final_status_known and failure_lines and not success_lines else "unknown"
    category = "unknown"
    section = command = None
    if not limitations and success_lines:
        category = status = "success"
        # Preserve the completed check's context even when cleanup sections
        # intervene before the final job status. A marker alone is not success.
        test_operations = {
            c.operation for c in contexts
            if re.fullmatch(r"Ran \d+ tests? in .+", c.line.text.strip())
        }
        completed_checks = [
            c for c in contexts
            if c.line.kind == "line" and re.fullmatch(r"OK(?: \(.*\))?", c.line.text.strip())
            and (_command_type(c.command) == "unittest" or c.operation in test_operations)
        ]
        if completed_checks:
            completed = completed_checks[-1]
            section, command = completed.section, completed.command
            evidence.append(completed.line)
            if completed.command_line:
                evidence.append(completed.command_line)
    elif not limitations and failure_lines and len(failures) == 1:
        category = failures[0].category
        section = failures[0].context.section
        command = failures[0].context.command
    elif len(failures) == 1:
        # Retain context only when it belongs to the observed failure and the
        # section markers have not made it unreliable.
        if not (unmatched_summaries or unresolved_commands
                or any("context is unreliable" in item for item in limitations)):
            section = failures[0].context.section
            command = failures[0].context.command
    elif failure_lines and not failures and test_summaries:
        section = test_summaries[-1].section
        command = test_summaries[-1].command
    elif failure_lines and not failures and exit_details:
        section = exit_details[-1].section
        command = exit_details[-1].command
    if not lines:
        limitations = ["The log contains no records."]
    if not evidence:
        # Insufficient-detail reports still cite the observed output that led
        # to unknown, rather than fabricating diagnostic evidence.
        evidence = [c.line for c in contexts if c.line.kind == "line" and c.line.text.strip()][-3:]
    evidence = _supporting_evidence(contexts, evidence, category == "unknown" and not failures)
    context_reliable = not (unmatched_summaries or unresolved_commands
                            or any("context is unreliable" in item for item in limitations))
    checks = _next_checks(category, status, failures, failure_lines, context_reliable)
    return Diagnosis(category, status, section, command, evidence,
                     checks, list(dict.fromkeys(limitations)))


def format_report(diagnosis: Diagnosis, source: str) -> str:
    labels = {
        "dependency_installation": "Dependency installation failure",
        "import_failure": "Module import failure",
        "file_or_configuration": "File or configuration problem",
        "test_assertion": "Test assertion failure",
        "unknown": "Unable to determine",
        "success": "Success",
    }
    output = [
        f"Log: {_display(source)}",
        f"Status: {diagnosis.status}",
        f"Category: {diagnosis.category} ({labels[diagnosis.category]})",
        f"Section: {diagnosis.section or 'not established'}",
        f"Command: {diagnosis.command or 'not established'}",
        "Evidence (original LF-delimited log lines):",
    ]
    output.extend(f"  L{line.number}: {_display(line.text)}" for line in diagnosis.evidence)
    if not diagnosis.evidence:
        output.append("  No supported diagnostic evidence found.")
    output.append("Next checks:")
    output.extend(f"  - {check}" for check in diagnosis.next_checks)
    if diagnosis.limitations:
        output.append("Limitations:")
        output.extend(f"  - {limitation}" for limitation in diagnosis.limitations)
    return "\n".join(output) + "\n"


def format_triage_report(diagnosis: Diagnosis, source: str) -> str:
    """Render the shared diagnosis using the team's triage.sh contract."""
    outcomes = {"success": "success", "failure": "failed", "unknown": "unknown"}
    output = [
        f"Log: {_display(source)}",
        f"Outcome: {outcomes[diagnosis.status]}",
        f"Category: {diagnosis.category}",
        f"Stage: {_display(diagnosis.section) if diagnosis.section else 'unknown'}",
        f"Command: {_display(diagnosis.command) if diagnosis.command else 'unknown'}",
        "Evidence:",
    ]
    output.extend(f"L{line.number}: {_display(line.text)}" for line in diagnosis.evidence)
    output.append(f"Next check: {' '.join(diagnosis.next_checks)}")
    if diagnosis.limitations:
        output.append(f"Limitations: {' '.join(diagnosis.limitations)}")
    return "\n".join(output) + "\n"


def _display(text: str) -> str:
    """Do not let filenames or unexpected control characters alter the terminal."""
    return "".join(character if character.isprintable() or character == "\t"
                   else f"\\u{ord(character):04x}" for character in text)


def read_records(path: Path) -> list[LogLine]:
    """Read the private Bash-to-Python TSV format, without consulting source."""
    with path.open("r", encoding="utf-8", errors="strict", newline="") as stream:
        text = stream.read().replace("\r\n", "\n")
    if not text or "\0" in text:
        raise ValueError("records must be nonempty UTF-8 text without NUL bytes")
    records = []
    rows = text.split("\n")
    if rows[-1] == "":
        rows.pop()
    for expected, row in enumerate(rows, 1):
        fields = row.split("\t", 3)
        if len(fields) != 4:
            raise ValueError(f"invalid record at row {expected}")
        number, kind, section, content = fields
        if not number.isascii() or not number.isdigit() or int(number) != expected:
            raise ValueError(f"original line numbers must be consecutive at row {expected}")
        if kind not in {"line", "section_start", "section_end", "malformed_marker"}:
            raise ValueError(f"invalid record kind at row {expected}")
        if kind in {"section_start", "section_end"}:
            if not re.fullmatch(r"[A-Za-z0-9_.-]+", section):
                raise ValueError(f"invalid section name at row {expected}")
        elif section:
            raise ValueError(f"unexpected section name at row {expected}")
        if any(ord(character) < 32 and character != "\t" for character in content) or "\x7f" in content:
            raise ValueError(f"unsupported control character at row {expected}")
        records.append(LogLine(int(number), content, kind, section))
    if not any(line.text.strip() for line in records):
        raise ValueError("the log contains no visible text")
    return records


def main(argv: list[str] | None = None) -> int:
    # The Bash boundary and saved logs use UTF-8 on every supported platform.
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.stderr.reconfigure(encoding="utf-8", newline="\n")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--records", required=True, type=Path, help="numbered TSV produced by scripts/normalise_log.sh")
    parser.add_argument("--source", required=True, help="display name only; never opened or used for classification")
    parser.add_argument("--report-format", choices=("diagnosis", "triage"), default="diagnosis",
                        help="select the legacy report or the team's triage interface")
    args = parser.parse_args(argv)
    try:
        records = read_records(args.records)
    except (OSError, UnicodeError, ValueError) as error:
        print(f"Invalid input: {error}", file=sys.stderr)
        return 2
    diagnosis = analyse(records)
    if args.report_format == "triage":
        print(format_triage_report(diagnosis, args.source), end="")
        return 0
    print(format_report(diagnosis, args.source), end="")
    return 0 if diagnosis.category == "success" else 1


if __name__ == "__main__":
    sys.exit(main())
