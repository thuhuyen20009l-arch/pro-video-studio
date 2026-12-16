#!/usr/bin/env bash
# Chạy toàn bộ kiểm tra nhẹ của repo bằng một lệnh: bash scripts/run_tests.sh
# Dừng ngay với mã thoát khác 0 nếu một bước hỏng; in rõ từng bước đã đạt.
set -euo pipefail
cd "$(dirname "$0")/.."

fail() { echo "THẤT BẠI ở bước: $1" >&2; exit 1; }

echo "== Bước 1/4: test validator phụ đề (python3 code/test_validate_srt.py) =="
python3 code/test_validate_srt.py || fail "test_validate_srt.py"
echo "ĐẠT: Bước 1/4"

echo "== Bước 2/4: kiểm tra cú pháp mọi script shell =="
for sh in code/*.sh examples/mini-film/*.sh; do
  bash -n "$sh" || fail "bash -n $sh"
  echo "  ĐẠT: bash -n $sh"
done
echo "ĐẠT: Bước 2/4"

echo "== Bước 3/4: validator trên phụ đề mẫu trong repo =="
python3 code/validate_srt.py examples/mini-film/subtitles.srt || fail "validate_srt.py subtitles.srt"
echo "ĐẠT: Bước 3/4"

echo "== Bước 4/4: kiểm tra sample.mp4 bằng ffprobe (nếu file tồn tại) =="
if [ -f examples/mini-film/sample.mp4 ]; then
  PROBE="$(ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,width,height -of csv=p=0 examples/mini-film/sample.mp4)" || fail "ffprobe sample.mp4"
  echo "  ffprobe video: $PROBE"
  echo "$PROBE" | grep -q "720" || fail "sample.mp4 không đúng khổ 720"
  echo "$PROBE" | grep -q "1280" || fail "sample.mp4 không đúng khổ 1280"
  echo "ĐẠT: Bước 4/4"
else
  echo "  Bỏ qua: chưa có examples/mini-film/sample.mp4 (chạy make_test_clip.sh để tạo)."
  echo "ĐẠT: Bước 4/4 (bỏ qua có chủ đích)"
fi

echo ""
echo "TẤT CẢ KIỂM TRA ĐẠT."
