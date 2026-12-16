# Bằng chứng đã kiểm chứng của ví dụ mini-film

Trang này tách bạch hai loại nội dung trong repo: **phần đã chạy thật và đo được** ở ví dụ này, và **phần chỉ dạy ở mức nguyên tắc** cho những lần học viên tự làm tiếp. Số đo dưới đây được đo lại từ chính file `sample.mp4` trong thư mục này bằng các lệnh ghi rõ bên dưới; máy của bạn có thể cho số lệch nhẹ tuỳ phiên bản FFmpeg.

## Đã kiểm chứng (chạy thật trên file mẫu của repo)

### Thông số file — `ffprobe`

Lệnh: `ffprobe -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,duration -show_entries format=duration,size examples/mini-film/sample.mp4`

| Hạng mục | Kết quả đo |
|---|---|
| Video | H.264, 720×1280, 30 fps, dài 6,000 giây |
| Tiếng | AAC, dài 6,014 giây |
| Phụ đề | mov_text (một luồng phụ đề trong file xuất) |
| Dung lượng file | 159.520 byte |

### Âm lượng — loudnorm và volumedetect

Lệnh đo loudnorm: `ffmpeg -i examples/mini-film/sample.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null -`

- `input_i`: **−13,96 LUFS** (đích của repo cho video ngắn là −14 LUFS)
- `input_tp`: **−4,87 dB** (đỉnh thật, không chạm 0 dB nên không clipping)
- `volumedetect`: mean_volume −13,3 dB, max_volume −4,9 dB

### Phụ đề — validator

Lệnh: `python3 code/validate_srt.py examples/mini-film/subtitles.srt`

- Kết quả: **ĐẠT — 3 khối, 0 cảnh báo**, mã thoát 0.
- Toàn bộ test tự động của validator: 12/12 đạt (`python3 code/test_validate_srt.py`), gồm các ca biên phút/giây vượt 59, giờ ba chữ số, thiếu mũi tên, kết thúc trùng bắt đầu.

### Hình ảnh — ba frame QA tự xem

Ba frame trích từ `sample.mp4` ở các mốc 0,5s / 3s / 5,5s, ghép trong [`qa_contact_sheet.jpg`](qa_contact_sheet.jpg):

![Contact sheet ba frame QA: hộp cam ở trái (0,5 giây), giữa (3 giây) rồi phải (5,5 giây); tiêu đề và đồng hồ thời gian không bị cắt](qa_contact_sheet.jpg)

Tự xem ảnh và đối chiếu: hộp cam phải ở ba vị trí **trái → giữa → phải** theo thời gian (chuyển động có chủ đích để kiểm khung hình và mốc thời gian — đây là clip test tự sinh cho bài học QA, không phải phim mẫu thành phẩm); tiêu đề "XUONG PHIM MINI" và đồng hồ thời gian không tràn/cắt khung.

### Cách chạy lại toàn bộ

```bash
bash scripts/run_tests.sh
```

Lệnh này chạy test validator, kiểm cú pháp mọi script shell, validator trên phụ đề mẫu và ffprobe trên `sample.mp4`. CI trên GitHub chạy đúng lệnh này cho mọi push/pull request.

## Chỉ ở mức nguyên tắc (chưa chạy sâu trong repo)

Các công cụ dưới đây được dạy về vị trí trong quy trình và nguyên tắc dùng trong `docs/` và `tools.md`. Repo **không** tuyên bố đã chạy chúng trên máy yếu này:

- Blender, Three.js — dựng cảnh/chuyển động 3D (bài 05 trình bày nguyên tắc camera, ánh sáng, chuyển động).
- HyperFrames, Remotion — dựng video bằng code ở mức khung làm việc.
- Whisper — nhận diện tiếng thành phụ đề; file `.srt` mẫu trong ví dụ này được viết tay để kiểm chứng tất định, không phải đầu ra của Whisper.
- yt-dlp và các generator video AI nặng — cần cài đặt riêng; generator nặng thường cần GPU hoặc API trả phí của người học.

Muốn dùng sâu công cụ nào, hãy cài theo tài liệu chính thức của công cụ đó, chạy thử bằng chứng riêng rồi mới coi là "đã kiểm chứng" trên máy của bạn.
