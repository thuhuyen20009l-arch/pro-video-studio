#!/usr/bin/env python3
"""Validator SRT không cần thư viện ngoài.

Kiểm tra:
- số thứ tự khối đúng dần và đúng thứ tự
- định dạng thời gian HH:MM:SS,mmm --> HH:MM:SS,mmm
- thời điểm bắt đầu trước kết thúc trong cùng một khối
- các khối không chồng thời gian và tăng dần
- không khối nào trống chữ

Mã thoát:
  0 = đạt (không lỗi; có thể có cảnh báo)
  1 = còn lỗi (hoặc có cảnh báo khi chạy --strict)
  2 = sai cách gọi hoặc không đọc được file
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
        return ["File trống, không có khối phụ đề nào."], warnings, cues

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
            errors.append(f"Dòng {start_line_no}: khối #{bi} thiếu dòng thời gian hoặc thiếu chữ.")
            continue

        index_line = lines[0].strip()
        if not INDEX_RE.match(index_line):
            errors.append(f"Dòng {start_line_no}: dòng đầu tiên phải là số thứ tự, gặp: {index_line!r}")
        else:
            got = int(index_line)
            if got != expected_index:
                errors.append(
                    f"Dòng {start_line_no}: số thứ tự lệch thứ tự (chờ đợi {expected_index}, gặp {got})."
                )
            expected_index = got + 1

        m = TS_RE.match(lines[1].strip())
        if not m:
            errors.append(f"Dòng {start_line_no + 1}: định dạng thời gian sai: {lines[1]!r}")
            continue

        # Phút/giây phải trong khoảng 00-59; regex hai chữ số vẫn nhận 60-99.
        if int(m.group(2)) > 59 or int(m.group(3)) > 59 or int(m.group(6)) > 59 or int(m.group(7)) > 59:
            errors.append(f"Dòng {start_line_no + 1}: phút/giây vượt quá 59: {lines[1]!r}")
            continue

        start_ms = to_ms(*m.group(1, 2, 3, 4))
        end_ms = to_ms(*m.group(5, 6, 7, 8))

        if end_ms <= start_ms:
            errors.append(f"Dòng {start_line_no}: thời điểm kết thúc không sau bắt đầu.")
        if prev_start is not None and start_ms < prev_start:
            errors.append(f"Dòng {start_line_no}: khối đi ngược thời gian so với khối trước.")
        if prev_end is not None and start_ms < prev_end:
            errors.append(f"Dòng {start_line_no}: khối chồng thời gian với khối trước (overlap).")

        body_lines = lines[2:]
        body = "\n".join(body_lines).strip()
        if not body:
            errors.append(f"Dòng {start_line_no}: khối phụ đề trống chữ.")
        else:
            if end_ms > start_ms and (end_ms - start_ms) > 7000:
                warnings.append(f"Dòng {start_line_no}: khối kéo dài trên 7 giây, nên chia nhỏ.")
            for bl in body_lines:
                if len(bl) > 42:
                    warnings.append(f"Dòng {start_line_no}: một dòng quá dài ({len(bl)} ký tự), nên ngắt ngắn hơn.")
                    break
            if len(body_lines) > 2:
                warnings.append(f"Dòng {start_line_no}: khối có trên 2 dòng chữ.")

        cues.append(Cue(index_line=index_line, start_ms=start_ms, end_ms=end_ms,
                        text=body, first_line_no=start_line_no))
        prev_start = start_ms
        prev_end = end_ms

    if not cues and not errors:
        errors.append("Không phân tích được khối phụ đề nào.")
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
            print(f"Lỗi: tùy chọn không biết: {arg}", file=sys.stderr)
            print("Dùng: python3 validate_srt.py [--strict] đường-dẫn.srt", file=sys.stderr)
            return 2
        else:
            paths.append(arg)
    if len(paths) != 1:
        print("Dùng: python3 validate_srt.py [--strict] đường-dẫn.srt", file=sys.stderr)
        return 2
    path = paths[0]
    try:
        with open(path, "r", encoding="utf-8-sig") as f:
            content = f.read()
    except (OSError, UnicodeDecodeError) as e:
        print(f"Lỗi: không đọc được file {path}: {e}", file=sys.stderr)
        return 2

    errors, warnings, cues = validate_text(content)
    for w in warnings:
        print(f"CẢNH BÁO: {w}")
    for e in errors:
        print(f"LỖI: {e}")
    if errors:
        print(f"KẾT QUẢ: THẤT BẠI - {len(errors)} lỗi, {len(warnings)} cảnh báo, {len(cues)} khối.")
        return 1
    if strict and warnings:
        print(f"KẾT QUẢ: THẤT BẠI (--strict) - 0 lỗi, {len(warnings)} cảnh báo, {len(cues)} khối.")
        return 1
    print(f"KẾT QUẢ: ĐẠT - {len(cues)} khối, {len(warnings)} cảnh báo.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
