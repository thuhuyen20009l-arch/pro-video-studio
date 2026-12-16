#!/usr/bin/env bash
# Post-production: normalize loudness with loudnorm, re-measure, optionally mux an SRT subtitle, print an ffprobe report.
# Usage: bash code/postprocess.sh input.mp4 output.mp4 [subtitles.srt]
set -euo pipefail

if [ "$#" -lt 2 ] || [ "$#" -gt 3 ]; then
  echo "Usage: bash code/postprocess.sh input.mp4 output.mp4 [subtitles.srt]" >&2
  exit 2
fi

INPUT="$1"
OUTPUT="$2"
SUBS="${3:-}"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

command -v ffmpeg >/dev/null 2>&1 || { echo "ERROR: ffmpeg not found in PATH." >&2; exit 2; }
command -v ffprobe >/dev/null 2>&1 || { echo "ERROR: ffprobe not found in PATH." >&2; exit 2; }

if [ ! -f "$INPUT" ]; then
  echo "ERROR: input file not found: $INPUT" >&2
  exit 2
fi

# Check the audio stream before processing.
AUDIO_COUNT="$(ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$INPUT" | grep -c . || true)"
if [ -z "$AUDIO_COUNT" ] || [ "$AUDIO_COUNT" -eq 0 ]; then
  echo "ERROR: input file has no audio stream to normalize. Add audio before running this script." >&2
  exit 1
fi

mkdir -p "$(dirname "$OUTPUT")"

if [ -n "$SUBS" ]; then
  if [ ! -f "$SUBS" ]; then
    echo "ERROR: subtitle file not found: $SUBS" >&2
    exit 2
  fi
  # Validate subtitles before muxing; use the bundled validator when python3 is available.
  if command -v python3 >/dev/null 2>&1 && [ -f "$SCRIPT_DIR/validate_srt.py" ]; then
    echo "== Validating subtitles =="
    python3 "$SCRIPT_DIR/validate_srt.py" "$SUBS"
  fi
  echo "== Muxing subtitles (mov_text) + normalizing loudness (loudnorm I=-14 TP=-1.5 LRA=11) =="
  ffmpeg -y -i "$INPUT" -i "$SUBS" \
    -map 0:v:0 -map 0:a:0 -map 1:0 \
    -c:v copy -c:a aac -b:a 128k -ar 48000 -c:s mov_text \
    -metadata:s:s:0 language=eng \
    -af "loudnorm=I=-14:TP=-1.5:LRA=11" \
    "$OUTPUT"
else
  echo "== Normalizing loudness (loudnorm I=-14 TP=-1.5 LRA=11) =="
  ffmpeg -y -i "$INPUT" \
    -map 0:v:0 -map 0:a:0 \
    -c:v copy -c:a aac -b:a 128k -ar 48000 \
    -af "loudnorm=I=-14:TP=-1.5:LRA=11" \
    "$OUTPUT"
fi

echo ""
echo "== Re-measuring loudness with volumedetect =="
ffmpeg -hide_banner -i "$OUTPUT" -af volumedetect -f null - 2>&1 | grep -E "mean_volume|max_volume" || true

echo ""
echo "== Re-measuring loudness with loudnorm (print_format=json) =="
ffmpeg -hide_banner -i "$OUTPUT" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | tail -n 20 || true

echo ""
echo "== ffprobe report =="
PROBE_FILE="${OUTPUT}.probe.txt"
ffprobe -hide_banner -i "$OUTPUT" 2>&1 | tee "$PROBE_FILE"

echo ""
echo "Done: $OUTPUT"
echo "ffprobe report saved at: $PROBE_FILE"
