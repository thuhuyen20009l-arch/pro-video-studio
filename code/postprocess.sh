#!/usr/bin/env bash
# Hau ky: chuan hoa am luong bang loudnorm, do lai, tuy chon ghep phu de SRT, in bao cao ffprobe.
# Dung: bash code/postprocess.sh input.mp4 output.mp4 [phu-de.srt]
set -euo pipefail

if [ "$#" -lt 2 ] || [ "$#" -gt 3 ]; then
  echo "Dung: bash code/postprocess.sh input.mp4 output.mp4 [phu-de.srt]" >&2
  exit 2
fi

INPUT="$1"
OUTPUT="$2"
SUBS="${3:-}"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

command -v ffmpeg >/dev/null 2>&1 || { echo "LOI: khong tim thay ffmpeg trong PATH." >&2; exit 2; }
command -v ffprobe >/dev/null 2>&1 || { echo "LOI: khong tim thay ffprobe trong PATH." >&2; exit 2; }

if [ ! -f "$INPUT" ]; then
  echo "LOI: khong thay file dau vao: $INPUT" >&2
  exit 2
fi

# Kiem tra luong tieng truoc khi xu ly.
AUDIO_COUNT="$(ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$INPUT" | grep -c . || true)"
if [ -z "$AUDIO_COUNT" ] || [ "$AUDIO_COUNT" -eq 0 ]; then
  echo "LOI: file dau vao khong co luong tieng de chuan hoa. Hay them tieng truoc khi chay script nay." >&2
  exit 1
fi

mkdir -p "$(dirname "$OUTPUT")"

if [ -n "$SUBS" ]; then
  if [ ! -f "$SUBS" ]; then
    echo "LOI: khong thay file phu de: $SUBS" >&2
    exit 2
  fi
  # Kiem tra phu de truoc khi ghep; dung validator di kem neu co python3.
  if command -v python3 >/dev/null 2>&1 && [ -f "$SCRIPT_DIR/validate_srt.py" ]; then
    echo "== Kiem tra phu de =="
    python3 "$SCRIPT_DIR/validate_srt.py" "$SUBS"
  fi
  echo "== Ghep phu de (mov_text) + chuan hoa am luong (loudnorm I=-14 TP=-1.5 LRA=11) =="
  ffmpeg -y -i "$INPUT" -i "$SUBS" \
    -map 0:v:0 -map 0:a:0 -map 1:0 \
    -c:v copy -c:a aac -b:a 128k -ar 48000 -c:s mov_text \
    -metadata:s:s:0 language=vie \
    -af "loudnorm=I=-14:TP=-1.5:LRA=11" \
    "$OUTPUT"
else
  echo "== Chuan hoa am luong (loudnorm I=-14 TP=-1.5 LRA=11) =="
  ffmpeg -y -i "$INPUT" \
    -map 0:v:0 -map 0:a:0 \
    -c:v copy -c:a aac -b:a 128k -ar 48000 \
    -af "loudnorm=I=-14:TP=-1.5:LRA=11" \
    "$OUTPUT"
fi

echo ""
echo "== Do lai am luong bang volumedetect =="
ffmpeg -hide_banner -i "$OUTPUT" -af volumedetect -f null - 2>&1 | grep -E "mean_volume|max_volume" || true

echo ""
echo "== Do lai loudness bang loudnorm (print_format=json) =="
ffmpeg -hide_banner -i "$OUTPUT" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | tail -n 20 || true

echo ""
echo "== Bao cao ffprobe =="
PROBE_FILE="${OUTPUT}.probe.txt"
ffprobe -hide_banner -i "$OUTPUT" 2>&1 | tee "$PROBE_FILE"

echo ""
echo "Da xong: $OUTPUT"
echo "Bao cao ffprobe da luu tai: $PROBE_FILE"
