# Bài 10 — QA: tự xem frame, sửa lỗi, học từ số liệu thật

## Mục tiêu

Tự xem lại frame đầu/giữa/cuối, sửa lỗi ở gốc, và học từ số liệu thật sau khi đăng thay vì cảm tính.

## Đầu ra đo được

- Checklist QA điền đủ, không còn mục trống, kèm bằng chứng (ffprobe, frame, validator, loudness).

## Công cụ

- `templates/qa-checklist.md` trong repo.
- FFmpeg để trích frame; `ffprobe` và validator ở các bài 07–09.

## Tiêu chí đạt

- Mọi lỗi phát hiện đều đã sửa và xem lại; video chỉ gọi là xong khi đủ bằng chứng như mục dưới.

## Lỗi thường gặp

- Bỏ qua QA vì lệnh chạy không báo lỗi (lệnh không lỗi không có nghĩa hình đúng).
- Vá tạm bằng cách che lỗi thay vì sửa ở gốc.
- Sửa nhiều biến số cùng lúc sau khi đăng nên không biết cái nào có tác dụng.

## QA là khâu bắt buộc, không phải bước cuối cho có

Phần lớn lỗi nhìn thấy được của video (chữ tràn, vật chắn chủ thể, phụ đề chồng lớp, cảnh đứng yên) chỉ lộ ra khi xem lại frame. QA tốt tốn vài phút; bỏ QA tốn một bản làm lại.

## Vòng QA chuẩn

1. **Xem frame đầu / giữa / cuối** của từng cảnh quan trọng (trích bằng FFmpeg, ví dụ ở các mốc 0.5s, giữa clip, cuối clip):

   ```bash
   ffmpeg -ss 0.5 -i video.mp4 -frames:v 1 frame-dau.png
   ffmpeg -ss 3   -i video.mp4 -frames:v 1 frame-giua.png
   ffmpeg -ss 5.5 -i video.mp4 -frames:v 1 frame-cuoi.png
   ```

2. **Đối chiếu checklist** `templates/qa-checklist.md`: khung hình không bị chắn, chữ không tràn/cắt, chỉ một lớp phụ đề, phụ đề hiện đúng lúc tiếng vang, tiếng không vỡ, thời lượng khớp brief.
3. **Nghe lại** bằng loa điện thoại nếu có thể: giọng rõ, nhạc không át tiếng.
4. **Sửa ở gốc** (sửa cảnh/kịch bản/thông số xuất) rồi chạy lại khâu liên quan và xem lại frame. Không vá tạm bằng cách che lỗi.
5. **Ghi log** kết quả ffprobe, loudness đo lại và validator phụ đề vào thư mục QA của dự án.

## Học từ số liệu thật sau khi đăng

Đăng xong, số liệu thật (lượt xem, thời gian xem trung bình, điểm thoát ở đâu, bình luận lặp lại) đáng tin hơn mọi cảm tính. Cách học có hệ thống:

- Ghi lại một dự đoán trước khi đăng: đoạn nào giữ chân người xem, đoạn nào yếu.
- Sau đăng, đối chiếu: điểm rơi xem có trùng đoạn yếu đã đoán không? Bình luận có chỉ cùng một lỗi (âm thanh, phụ đề, nhịp) không?
- Chỉ sửa một biến số rõ ràng cho video kế, rồi so với video trước. Sửa nhiều thứ cùng lúc thì không biết cái nào có tác dụng.
- Lỗi kỹ thuật lặp lại (ví dụ phụ đề sai mốc) phải thành mục trong checklist QA của mọi video sau, không chỉ sửa một lần.

## Khi nào mới gọi là "xong"

Video đạt khi có đủ bằng chứng: file xuất đúng thông số đo bằng ffprobe, frame đã tự xem và đạt checklist, phụ đề qua validator, âm lượng đo lại đạt. Chưa có một trong các bằng chứng đó thì báo cáo trung thực là "chưa kiểm chứng phần đó", làm tiếp tới khi đủ.

## Bài tập cuối bài

Chạy trọn vòng QA cho video của bạn và điền checklist có bằng chứng kèm theo. Đạt khi không còn mục nào trống và mọi lỗi phát hiện đều đã sửa và xem lại.

---

## Bài tiếp theo

- Bài trước: [Bài 09 — Màu sắc và xuất bản: fps, độ phân giải, codec](09-mau-va-xuat-ban.md)
- Bài tiếp theo: xem [bằng chứng ví dụ mini-film](../examples/mini-film/EVIDENCE.md) và mục lục ở [README](../README.md) để chạy trọn vòng một lần nữa.
- Liên quan: [Bài tập theo từng chặng](../exercises.md) · [Ma trận công cụ](../tools.md)
