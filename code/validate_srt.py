#!/usr/bin/env python3
"""SRT validator with no external libraries.

Checks:
- cue numbers are sequential and in order
- timestamp format HH:MM:SS,mmm --> HH:MM:SS,mmm
- start precedes end within the same cue
- cues do not overlap in time and increase monotonically
- no cue has empty text

Exit codes:
  0 = pass (no errors; warnings may exist)
  1 = errors remain (or warnings when running with --strict)
  2 = usage error or unreadable file
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass

TS_RE = re.compile(
    r"^(\d{2}):(\d{2}):(\d{2})[,.](\d{3})\s+-->\s+(\d{2}):(\d{2}):(\d{2})[,.](\d{3})\s*$"
)
INDEX_RE = re.compile(r"^\d+$")


@dataclass
class Cue:
    index_line: str
    start_ms: int
    end_ms: int
    text: str
    first_line_no: int


def to_ms(h: str, m: str, s: str, ms: str) -> int:
    return ((int(h) * 60 + int(m)) * 60 + int(s)) * 1000 + int(ms)


def validate_text(content: str):
    """Return (errors, warnings, cues)."""
    errors: list[str] = []
    warnings: list[str] = []
    cues: list[Cue] = []

    text = content.replace("\r\n", "\n").replace("\r", "\n")
    if not text.strip():
        return ["Empty file: no subtitle cues found."], warnings, cues

    # Split on blank lines, keeping track of starting line numbers roughly.
    blocks = re.split(r"\n\s*\n", text.strip())
    expected_index = 1
    prev_end = None
    prev_start = None

    # Compute line numbers for nicer messages.
    cursor = 0
    all_lines = text.split("\n")
    for bi, block in enumerate(blocks, start=1):
        if not block.strip():
            continue
        lines = [ln.rstrip() for ln in block.split("\n")]
        # locate first line of this block in all_lines from cursor
        start_line_no = cursor + 1
        for j, ln in enumerate(all_lines[cursor:]):
            if lines and ln.rstrip() == lines[0]:
                start_line_no = cursor + j + 1
                cursor = cursor + j + len(lines)
                break
        else:
            cursor += len(lines)

        if len(lines) < 2:
            errors.append(f"Line {start_line_no}: cue #{bi} is missing its timestamp line or its text.")
            continue

        index_line = lines[0].strip()
        if not INDEX_RE.match(index_line):
            errors.append(f"Line {start_line_no}: first line must be a cue number, got: {index_line!r}")
        else:
            got = int(index_line)
            if got != expected_index:
                errors.append(
                    f"Line {start_line_no}: cue number out of sequence (expected {expected_index}, got {got})."
                )
            expected_index = got + 1

        m = TS_RE.match(lines[1].strip())
        if not m:
            errors.append(f"Line {start_line_no + 1}: invalid timestamp format: {lines[1]!r}")
            continue

        # Minutes/seconds must be within 00-59; the two-digit regex still accepts 60-99.
        if int(m.group(2)) > 59 or int(m.group(3)) > 59 or int(m.group(6)) > 59 or int(m.group(7)) > 59:
            errors.append(f"Line {start_line_no + 1}: minutes/seconds above 59: {lines[1]!r}")
            continue

        start_ms = to_ms(*m.group(1, 2, 3, 4))
        end_ms = to_ms(*m.group(5, 6, 7, 8))

        if end_ms <= start_ms:
            errors.append(f"Line {start_line_no}: end time is not after start time.")
        if prev_start is not None and start_ms < prev_start:
            errors.append(f"Line {start_line_no}: cue goes backward in time versus the previous cue.")
        if prev_end is not None and start_ms < prev_end:
            errors.append(f"Line {start_line_no}: cue overlaps in time with the previous cue (overlap).")

        body_lines = lines[2:]
        body = "\n".join(body_lines).strip()
        if not body:
            errors.append(f"Line {start_line_no}: subtitle cue has empty text.")
        else:
            if end_ms > start_ms and (end_ms - start_ms) > 7000:
                warnings.append(f"Line {start_line_no}: cue longer than 7 seconds; consider splitting it.")
            for bl in body_lines:
                if len(bl) > 42:
                    warnings.append(f"Line {start_line_no}: one line is too long ({len(bl)} characters); break it shorter.")
                    break
            if len(body_lines) > 2:
                warnings.append(f"Line {start_line_no}: cue has more than 2 text lines.")

        cues.append(Cue(index_line=index_line, start_ms=start_ms, end_ms=end_ms,
                        text=body, first_line_no=start_line_no))
        prev_start = start_ms
        prev_end = end_ms

    if not cues and not errors:
        errors.append("No subtitle cue could be parsed.")
    return errors, warnings, cues


def main(argv):
    strict = False
    paths = []
    for arg in argv[1:]:
        if arg == "--strict":
            strict = True
        elif arg in ("-h", "--help"):
            print(__doc__.strip())
            return 2
        elif arg.startswith("-"):
            print(f"Error: unknown option: {arg}", file=sys.stderr)
            print("Usage: python3 validate_srt.py [--strict] path-to-file.srt", file=sys.stderr)
            return 2
        else:
            paths.append(arg)
    if len(paths) != 1:
        print("Usage: python3 validate_srt.py [--strict] path-to-file.srt", file=sys.stderr)
        return 2
    path = paths[0]
    try:
        with open(path, "r", encoding="utf-8-sig") as f:
            content = f.read()
    except (OSError, UnicodeDecodeError) as e:
        print(f"Error: cannot read file {path}: {e}", file=sys.stderr)
        return 2

    errors, warnings, cues = validate_text(content)
    for w in warnings:
        print(f"WARNING: {w}")
    for e in errors:
        print(f"ERROR: {e}")
    if errors:
        print(f"RESULT: FAIL - {len(errors)} errors, {len(warnings)} warnings, {len(cues)} cues.")
        return 1
    if strict and warnings:
        print(f"RESULT: FAIL (--strict) - 0 errors, {len(warnings)} warnings, {len(cues)} cues.")
        return 1
    print(f"RESULT: PASS - {len(cues)} cues, {len(warnings)} warnings.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
