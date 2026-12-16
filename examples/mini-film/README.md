# Ví dụ mini-film — chạy trọn vòng trong vài phút

Ví dụ này tự sinh toàn bộ hình và tiếng bằng FFmpeg `lavfi`. Không cần tải tài sản nào, không cần GPU, không cần khóa API.

## Các bước

```bash
# ở thư mục gốc của repo
bash examples/mini-film/make_test_clip.sh
python3 code/validate_srt.py examples/mini-film/subtitles.srt
bash code/postprocess.sh \
  examples/mini-film/out/clip_raw.mp4 \
  examples/mini-film/out/clip_final.mp4 \
  examples/mini-film/subtitles.srt

mkdir -p examples/mini-film/out/qa
for t in 0.5 3 5.5; do
  ffmpeg -y -ss $t -i examples/mini-film/out/clip_final.mp4 -frames:v 1 examples/mini-film/out/qa/frame_$t.png
done
```

Mở ba frame vừa trích: hộp cam phải ở ba vị trí khác nhau (trái, giữa, phải), tiêu đề và đồng hồ thời gian không tràn khung, không bị cắt. Đó là vòng QA đầu tiên của xưởng phim, thu nhỏ trong 6 giây.

## Kết quả đã kiểm chứng khi tạo repo

- `sample.mp4` trong thư mục này là bản cuối của ví dụ (hình 720x1280, 30 fps, khoảng 6 giây, có luồng tiếng AAC và luồng phụ đề mov_text, dung lượng dưới 2 MB).
- Âm lượng đo lại sau chuẩn hóa loudnorm quanh mức đích -14 LUFS (kiểm bằng `volumedetect` và metadata loudnorm do `code/postprocess.sh` in ra).
- Phụ đề mẫu qua `code/validate_srt.py` với mã thoát 0 và trích lại từ file cuối vẫn giữ đúng ba câu tiếng Việt.

Số đo chính xác còn tùy phiên bản FFmpeg trên máy của bạn; hãy chạy lại và đọc log trên máy mình thay vì tin vào số trong tài liệu này.

## Bài học thật từ lần chạy đầu

Bản thử đầu dùng `drawbox` với biểu thức `x='80+55*t'` và hộp cam **không xuất hiện** trong frame đã trích. Sau khi tự xem frame, ví dụ được sửa sang cách `overlay` với cùng biểu thức vị trí và hộp cam di chuyển đúng mốc. Đây đúng là lý do bài 10 bắt buộc tự xem frame: lệnh chạy không lỗi không có nghĩa hình đã đúng.
