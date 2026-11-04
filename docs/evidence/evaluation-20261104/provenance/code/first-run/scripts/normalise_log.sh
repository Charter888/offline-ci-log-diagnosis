#!/usr/bin/env bash
# Preserve physical LF line numbers, then remove terminal formatting and decode sections.
set -u
set -o pipefail

usage() {
    printf 'Usage: bash scripts/normalise_log.sh [--] LOG_PATH\n' >&2
}

if [ "${1:-}" = -- ]; then
    shift
fi
if [ "$#" -ne 1 ]; then
    usage
    exit 2
fi
log_path=$1
if [ ! -f "$log_path" ] || [ ! -r "$log_path" ] || [ ! -s "$log_path" ]; then
    printf 'Invalid input: expected a readable, nonempty regular log file.\n' >&2
    exit 2
fi

# Bash variables cannot retain NUL bytes. Reject them before reading any raw lines.
# cmp reads the original separately; tr's output must be byte-for-byte identical.
if ! LC_ALL=C tr -d '\000' < "$log_path" | cmp -s -- "$log_path" -; then
    printf 'Invalid input: log contains NUL bytes or could not be read completely.\n' >&2
    exit 2
fi

number_raw_lines() {
    local line_number=0 raw_line
    while IFS= read -r raw_line || [ -n "$raw_line" ]; do
        line_number=$((line_number + 1))
        printf '%s\t%s\n' "$line_number" "$raw_line"
    done < "$log_path"
}

# Only terminal escape sequences are removed here; sed never joins or splits LF lines.
# Support CSI (including colour/erase) and OSC (BEL or ESC-backslash terminated).
strip_terminal_formatting() {
    LC_ALL=C sed -E \
        -e $'s/\033\\][^\033\007]*(\007|\033\\\\)//g' \
        -e $'s/\033\\[[0-?]*[ -/]*[@-~]//g'
}

decode_records() {
    local numbered line_number clean kind section text prefix display
    local marker_pattern='^section_(start|end):[0-9]+:([A-Za-z0-9_.-]+)(\[[^][]*\])?('
    marker_pattern+=$'\r'
    marker_pattern+='.*)?$'
    while IFS= read -r numbered; do
        line_number=${numbered%%$'\t'*}
        clean=${numbered#*$'\t'}
        # A CR immediately before LF belongs to the line ending, not a display reset.
        clean=${clean%$'\r'}
        kind=line
        section=
        if [[ $clean =~ $marker_pattern ]]; then
            kind=section_${BASH_REMATCH[1]}
            section=${BASH_REMATCH[2]}
            prefix=${clean%%$'\r'*}
            text=$prefix
            if [[ $clean == *$'\r'* ]]; then
                display=${clean##*$'\r'}
                if [ -n "$display" ]; then
                    text+=" $display"
                fi
            fi
        else
            if [[ $clean =~ ^section_(start|end)(:|$) ]]; then
                kind=malformed_marker
                # Retain a broken marker's prefix so the report can explain the warning.
                text=${clean//$'\r'/ }
            else
                # Progress updates overwrite the current physical line on the terminal.
                text=${clean##*$'\r'}
            fi
        fi
        printf '%s\t%s\t%s\t%s\n' "$line_number" "$kind" "$section" "$text"
    done
}

if ! number_raw_lines | strip_terminal_formatting | decode_records; then
    printf 'Invalid input: log normalisation failed.\n' >&2
    exit 2
fi
