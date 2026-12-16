#!/usr/bin/env python3
"""Self-made tests for validate_srt.py. Run: python3 code/test_validate_srt.py"""
from __future__ import annotations
import subprocess, sys, tempfile, unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
VALIDATOR = HERE / "validate_srt.py"
sys.path.insert(0, str(HERE))
import validate_srt  # noqa: E402

GOOD = """1
00:00:00,000 --> 00:00:02,000
Hello, this is a sample subtitle.

2
00:00:02,500 --> 00:00:04,000
The second line does not overlap.
"""

OVERLAP = """1
00:00:00,000 --> 00:00:03,000
First cue.

2
00:00:02,000 --> 00:00:04,000
Second cue overlaps the first.
"""

MISSING_TEXT = """1
00:00:00,000 --> 00:00:02,000

2
00:00:02,500 --> 00:00:04,000
Has text.
"""

OUT_OF_ORDER = """1
00:00:05,000 --> 00:00:07,000
This cue comes first in the file.

2
00:00:01,000 --> 00:00:03,000
This cue is out of time order.
"""

BAD_INDEX = """1
00:00:00,000 --> 00:00:02,000
One.

3
00:00:02,500 --> 00:00:04,000
Number skipped.
"""


MINUTES_OVER_59 = """1
00:60:00,000 --> 00:60:02,000
Minutes above 59.

2
00:61:00,000 --> 00:61:02,000
Both cues are wrong.
"""

HOURS_THREE_DIGITS = """1
100:00:00,000 --> 100:00:02,000
Three-digit hours; SRT format uses two digits.
"""

MISSING_ARROW = """1
00:00:00,000 -> 00:00:02,000
Missing the standard arrow.

2
00:00:02,500 --> 00:00:04,000
This cue is correct.
"""

EQUAL_START_END = """1
00:00:01,000 --> 00:00:01,000
End equals start.
"""


class ValidateLogicTests(unittest.TestCase):
    def test_good_passes(self):
        errors, warnings, cues = validate_srt.validate_text(GOOD)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])
        self.assertEqual(len(cues), 2)

    def test_overlap_fails(self):
        errors, _, _ = validate_srt.validate_text(OVERLAP)
        self.assertTrue(any("overlap" in e.lower() for e in errors), errors)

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
        r = subprocess.run([sys.executable, str(VALIDATOR), "/tmp/does-not-exist-12345.srt"],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 2, r.stdout + r.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2)
