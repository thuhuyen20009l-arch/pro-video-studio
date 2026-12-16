# Bài 09 — Màu sắc và xuất bản: fps, độ phân giải, codec

## Mục tiêu

Chốt đúng fps, độ phân giải và codec theo brief, rồi kiểm chứng file xuất bằng ffprobe thay vì tin vào tên file.

## Đầu ra đo được

- File xuất đúng thông số của brief kèm báo cáo ffprobe.

## Công cụ

- FFmpeg để xuất; `ffprobe` để kiểm chứng.
- `code/postprocess.sh` cho vòng chuẩn hoá và ghép phụ đề.

## Tiêu chí đạt

- Số đo ffprobe khớp brief: khổ dọc/ngang, fps, codec và thời lượng.

## Lỗi thường gặp

- Xuất sai khổ dọc/ngang so với brief.
- Tin rằng file đúng vì đặt tên đúng mà không chạy ffprobe.
- Thêm lớp hiệu ứng/màu làm quá tay khiến hình vỡ hoặc lệch nhịp.

## Chốt thông số xuất trước khi dựng

Thông số xuất nên nằm trong brief ngay từ đầu (xem bài 01). Xuất sai thông số tốn công làm lại, nhất là khi nền tảng yêu cầu tỉ lệ khung hình cố định.

## Độ phân giải theo hướng xem

- **Dọc (điện thoại):** 720x1280 cho bản nhẹ, 1080x1920 cho bản nét hơn khi máy đủ sức.
- **Ngang:** 1280x720 hoặc 1920x1080.
- Giữ đúng tỉ lệ; không kéo giãn hình để vừa khung.

## fps: khung hình mỗi giây

- 24/25/30 fps: phim và video nói tự nhiên.
- 60 fps: chuyển động nhanh (game, thể thao) cần mượt rõ rệt.
- Quan trọng: fps của file xuất phải đúng mục tiêu, đo bằng ffprobe. **Đừng nhầm fps của máy ảo/màn hình xem trước với fps thật của file:** bản xem trước trên máy yếu chạy giật không có nghĩa file xuất bị giật, và ngược lại file 60fps xem trên màn hình 30 vẫn là 60 trong file. Chỉ ffprobe mới trả lời câu hỏi này.

## Codec và dung lượng

- Chuẩn đăng mạng phổ biến: video H.264 trong container MP4, tiếng AAC.
- Vừa dung lượng vừa nét: bắt đầu từ chất lượng ổn định (ví dụ CRF khoảng 18–26 tùy độ nét cần), preset chậm vừa (medium/veryfast trên máy yếu), rồi đo dung lượng thật. Clip ví dụ trong repo giữ dưới 2 MB cho 6 giây 720x1280.
- Không khẳng định một bộ thông số "đúng cho mọi nền tảng": tra yêu cầu hiện hành của nơi định đăng rồi đối chiếu bằng ffprobe.

## Màu sắc ở mức vừa đủ

- Đảm bảo chủ thể đủ sáng và tách nền; tránh hình bị tối khó đọc trên điện thoại.
- Tránh chỉnh màu quá tay làm da người lạ, chữ nhòe. Giữ một phong cách nhất quán trong cả video thay vì mỗi cảnh một kiểu.

## Kiểm chứng bằng ffprobe

Sau khi xuất, luôn chạy:

```bash
ffprobe -hide_banner -i ten-file.mp4
```

Đối chiếu: độ phân giải, fps (`r_frame_rate`/`avg_frame_rate`), thời lượng, có đủ luồng hình/tiếng/phụ đề mong muốn, codec đúng. Ghi kết quả vào log QA của dự án.

## Bài tập cuối bài

Xuất video của bạn đúng thông số trong brief, chạy ffprobe và chép kết quả vào QA. Đạt khi mọi thông số đo được khớp brief; nếu lệch, sửa bước xuất và đo lại, không sửa số trong báo cáo.

---

## Bài tiếp theo

- Bài trước: [Bài 08 — Phụ đề: từ máy nhận diện tới một lớp duy nhất](08-phu-de.md)
- Bài tiếp theo: [Bài 10 — QA: tự xem frame, sửa lỗi, học từ số liệu thật](10-qa-va-hoc-tu-so-lieu.md)
- Liên quan: [Bài tập theo từng chặng](../exercises.md) · [Ma trận công cụ](../tools.md)
