#!/usr/bin/env bash
# Run every lightweight repository check with one command: bash scripts/run_tests.sh
# Stops immediately with a non-zero exit code if a step fails; prints each passing step clearly.
set -euo pipefail
cd "$(dirname "$0")/.."

fail() { echo "FAIL at step: $1" >&2; exit 1; }

echo "== Step 1/4: subtitle validator tests (python3 code/test_validate_srt.py) =="
python3 code/test_validate_srt.py || fail "test_validate_srt.py"
echo "PASS: Step 1/4"

echo "== Step 2/4: syntax-check every shell script =="
for sh in code/*.sh examples/mini-film/*.sh; do
  bash -n "$sh" || fail "bash -n $sh"
  echo "  PASS: bash -n $sh"
done
echo "PASS: Step 2/4"

echo "== Step 3/4: validator on the sample subtitles in the repository =="
python3 code/validate_srt.py examples/mini-film/subtitles.srt || fail "validate_srt.py subtitles.srt"
echo "PASS: Step 3/4"

echo "== Step 4/4: check sample.mp4 with ffprobe (if the file exists) =="
if [ -f examples/mini-film/sample.mp4 ]; then
  PROBE="$(ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,width,height -of csv=p=0 examples/mini-film/sample.mp4)" || fail "ffprobe sample.mp4"
  echo "  ffprobe video: $PROBE"
  echo "$PROBE" | grep -q "720" || fail "sample.mp4 is not 720 wide"
  echo "$PROBE" | grep -q "1280" || fail "sample.mp4 is not 1280 high"
  echo "PASS: Step 4/4"
else
  echo "  Skipped: examples/mini-film/sample.mp4 does not exist yet (run make_test_clip.sh to create it)."
  echo "PASS: Step 4/4 (intentional skip)"
fi

echo ""
echo "ALL CHECKS PASSED."
