#!/usr/bin/env bash
# Create a self-generated test clip with FFmpeg lavfi: vertical 720x1280, 30fps, 6 seconds.
# Picture: solid color background + an orange box sliding across (overlay) + a title text.
# Sound: a self-generated sine tone at low volume. No external assets at all.
# Usage: bash examples/mini-film/make_test_clip.sh
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
OUT_DIR="$SCRIPT_DIR/out"
OUT_FILE="$OUT_DIR/clip_raw.mp4"

command -v ffmpeg >/dev/null 2>&1 || { echo "ERROR: ffmpeg not found." >&2; exit 2; }

mkdir -p "$OUT_DIR"

# The orange box uses overlay: x='80+55*t' -> t=0: x=80; t=6: x=410.
# The box is 180px wide, so its right edge reaches at most 410+180=590 < 720: always inside the frame.
# The drawtext timecode uses %{pts:hms} to prove that every frame differs.
ffmpeg -y \
  -f lavfi -i "color=c=0x123456:s=720x1280:r=30:d=6" \
  -f lavfi -i "color=c=orange:s=180x180:r=30:d=6" \
  -f lavfi -i "sine=frequency=523.25:sample_rate=44100:d=6" \
  -filter_complex "[0:v][1:v]overlay=x='80+55*t':y=560:eof_action=pass,drawtext=text='MINI FILM STUDIO':fontsize=44:fontcolor=white:x=(w-text_w)/2:y=240,drawtext=text='%{pts\:hms}':fontsize=36:fontcolor=yellow:x=(w-text_w)/2:y=1000[vout];[2:a]volume=0.15[aout]" \
  -map "[vout]" -map "[aout]" \
  -c:v libx264 -preset veryfast -crf 26 -pix_fmt yuv420p \
  -c:a aac -b:a 96k -ar 44100 \
  -t 6 \
  "$OUT_FILE"

echo ""
echo "Created: $OUT_FILE"
ffprobe -hide_banner -i "$OUT_FILE" 2>&1 | grep -E "Duration|Stream" || true
