#!/usr/bin/env python3
"""Test tu tao du lieu tam cho validate_srt.py. Chay: python3 code/test_validate_srt.py"""
from __future__ import annotations
import subprocess, sys, tempfile, unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
VALIDATOR = HERE / "validate_srt.py"
sys.path.insert(0, str(HERE))
import validate_srt  # noqa: E402

GOOD = """1
00:00:00,000 --> 00:00:02,000
Xin chao, day la phu de mau.

2
00:00:02,500 --> 00:00:04,000
Dong thu hai khong chong dong truoc.
"""

OVERLAP = """1
00:00:00,000 --> 00:00:03,000
Khoi mot.

2
00:00:02,000 --> 00:00:04,000
Khoi hai chong khoi mot.
"""

MISSING_TEXT = """1
00:00:00,000 --> 00:00:02,000

2
00:00:02,500 --> 00:00:04,000
Co chu.
"""

OUT_OF_ORDER = """1
00:00:05,000 --> 00:00:07,000
Khoi nay den truoc trong file.

2
00:00:01,000 --> 00:00:03,000
Khoi nay lech thu tu thoi gian.
"""

BAD_INDEX = """1
00:00:00,000 --> 00:00:02,000
Mot.

3
00:00:02,500 --> 00:00:04,000
So thu tu bi nhay.
"""


MINUTES_OVER_59 = """1
00:60:00,000 --> 00:60:02,000
Phut vuot qua 59.

2
00:61:00,000 --> 00:61:02,000
Sai ca hai khoi.
"""

HOURS_THREE_DIGITS = """1
100:00:00,000 --> 100:00:02,000
Gio ba chu so, dinh dang SRT dung hai chu so.
"""

MISSING_ARROW = """1
00:00:00,000 -> 00:00:02,000
Thieu mui ten dung chuan.

2
00:00:02,500 --> 00:00:04,000
Khoi nay dung.
"""

EQUAL_START_END = """1
00:00:01,000 --> 00:00:01,000
Ket thuc trung voi bat dau.
"""


class ValidateLogicTests(unittest.TestCase):
    def test_good_passes(self):
        errors, warnings, cues = validate_srt.validate_text(GOOD)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])
        self.assertEqual(len(cues), 2)

    def test_overlap_fails(self):
        errors, _, _ = validate_srt.validate_text(OVERLAP)
        self.assertTrue(any("chồng" in e.lower() or "overlap" in e.lower() for e in errors), errors)

    def test_missing_text_fails(self):
        errors, _, _ = validate_srt.validate_text(MISSING_TEXT)
        self.assertTrue(errors, errors)

    def test_out_of_order_fails(self):
        errors, _, _ = validate_srt.validate_text(OUT_OF_ORDER)
        self.assertTrue(errors, errors)

    def test_bad_index_fails(self):
        errors, _, _ = validate_srt.validate_text(BAD_INDEX)
        self.assertTrue(errors, errors)

    def test_minutes_over_59_fails(self):
        errors, _, _ = validate_srt.validate_text(MINUTES_OVER_59)
        self.assertTrue(errors, errors)

    def test_three_digit_hours_fails(self):
        errors, _, _ = validate_srt.validate_text(HOURS_THREE_DIGITS)
        self.assertTrue(errors, errors)

    def test_missing_arrow_fails(self):
        errors, _, _ = validate_srt.validate_text(MISSING_ARROW)
        self.assertTrue(errors, errors)

    def test_end_equals_start_fails(self):
        errors, _, _ = validate_srt.validate_text(EQUAL_START_END)
        self.assertTrue(errors, errors)


class CliExitCodeTests(unittest.TestCase):
    def run_cli(self, content):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "t.srt"
            p.write_text(content, encoding="utf-8")
            r = subprocess.run([sys.executable, str(VALIDATOR), str(p)],
                               capture_output=True, text=True)
            return r.returncode, r.stdout + r.stderr

    def test_cli_good_exit_0(self):
        code, out = self.run_cli(GOOD)
        self.assertEqual(code, 0, out)

    def test_cli_bad_exit_1(self):
        code, out = self.run_cli(OVERLAP)
        self.assertEqual(code, 1, out)

    def test_cli_missing_file_exit_2(self):
        r = subprocess.run([sys.executable, str(VALIDATOR), "/tmp/khong-ton-tai-12345.srt"],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 2, r.stdout + r.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2)
