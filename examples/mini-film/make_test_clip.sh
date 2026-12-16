#!/usr/bin/env bash
# Tao clip test tu sinh bang FFmpeg lavfi: doc 720x1280, 30fps, 6 giay.
# Hinh: nen mau + hop cam truot ngang (overlay) + chu tieu de khong dau (de moi may deu hien thi duoc).
# Tieng: tone sine tu sinh o am luong thap. Khong dung bat ky tai san ben ngoai nao.
# Dung: bash examples/mini-film/make_test_clip.sh
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
OUT_DIR="$SCRIPT_DIR/out"
OUT_FILE="$OUT_DIR/clip_raw.mp4"

command -v ffmpeg >/dev/null 2>&1 || { echo "LOI: khong tim thay ffmpeg." >&2; exit 2; }

mkdir -p "$OUT_DIR"

# Hop cam dung overlay: x='80+55*t' -> t=0: x=80; t=6: x=410.
# Hop rong 180 nen mep phai toi da 410+180=590 < 720, luon con trong khung.
# drawtext chuoi dong thoi gian dung %{pts:hms} de kiem chung moi frame khac nhau.
ffmpeg -y \
  -f lavfi -i "color=c=0x123456:s=720x1280:r=30:d=6" \
  -f lavfi -i "color=c=orange:s=180x180:r=30:d=6" \
  -f lavfi -i "sine=frequency=523.25:sample_rate=44100:d=6" \
  -filter_complex "[0:v][1:v]overlay=x='80+55*t':y=560:eof_action=pass,drawtext=text='XUONG PHIM MINI':fontsize=44:fontcolor=white:x=(w-text_w)/2:y=240,drawtext=text='%{pts\:hms}':fontsize=36:fontcolor=yellow:x=(w-text_w)/2:y=1000[vout];[2:a]volume=0.15[aout]" \
  -map "[vout]" -map "[aout]" \
  -c:v libx264 -preset veryfast -crf 26 -pix_fmt yuv420p \
  -c:a aac -b:a 96k -ar 44100 \
  -t 6 \
  "$OUT_FILE"

echo ""
echo "Da tao: $OUT_FILE"
ffprobe -hide_banner -i "$OUT_FILE" 2>&1 | grep -E "Duration|Stream" || true
