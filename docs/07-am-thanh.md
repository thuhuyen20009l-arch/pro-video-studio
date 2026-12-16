# Bài 07 — Âm thanh: giọng tự nhiên, nhạc nền, chuẩn hóa âm lượng

## Tốc độ đọc tự nhiên

Giọng đọc quá chậm làm video lê thê; quá nhanh làm người nghe mệt. Cách kiểm đơn giản và đáng tin nhất: **đọc aloud** kịch bản và bấm giờ.

- Đọc toàn bộ kịch bản với nhịp tự nhiên như đang kể cho một người nghe.
- Đo thời gian. Nếu lệch quá khoảng 15% so với thời lượng mục tiêu, sửa kịch bản (cắt câu thừa hoặc thêm câu) thay vì ép tốc độ phát.
- Nếu phải tăng tốc giọng đã thu, chỉ tăng nhẹ và nghe lại; tăng tốc mạnh làm giọng méo và mất tự nhiên. Nghe thử một đoạn bằng loa điện thoại trước khi chốt.

## Phân lớp âm thanh

1. **Giọng (quan trọng nhất):** phải rõ trên loa điện thoại nhỏ.
2. **Nhạc nền:** thấp hơn giọng rõ rệt, không có lời át giọng. Giảm nhạc ở đoạn có giọng quan trọng.
3. **Hiệu ứng:** chỉ dùng khi phục vụ cảnh; tránh chồng nhiều hiệu ứng cùng lúc.

## Chuẩn hóa âm lượng (loudnorm)

Các nền tảng và tai nghe khác nhau xử lý âm lượng khác nhau. Chuẩn hóa về một mức chung giúp tiếng không quá nhỏ và không vỡ.

Repo dùng bước hậu kỳ có sẵn trong `code/postprocess.sh`:

- Đo và đưa độ lớn trung bình (loudness) về khoảng **-14 LUFS**, đỉnh không vượt **-1.5 dBTP** (I=-14, TP=-1.5, LRA=11). Đây là mức phổ biến cho video đăng mạng xã hội; khi cần mức của một nền tảng cụ thể, tra yêu cầu của nền tảng đó tại thời điểm đăng.
- Sau khi xử lý, **đo lại** bằng `volumedetect` và metadata loudnorm để xác nhận, chứ không tin vào cảm giác.
- Nếu file không có luồng tiếng, script dừng lại và báo rõ — không đoán mò.

## Chống vỡ tiếng (clipping)

- Tiếng vỡ xuất hiện khi đỉnh âm lượng vượt ngưỡng. Giữ đỉnh thấp hơn 0 dB, lý tưởng nhất là có khoảng đệm (headroom) khoảng 1–1.5 dB.
- Nếu nghe thấy rè khi giọng to, giảm gain ở bước trộn thay vì tăng compressor mạnh.

## Bài tập cuối bài

Thu/đọc thử giọng cho video của bạn, bấm giờ đối chiếu kịch bản, trộn nhạc nền thấp hơn giọng, chạy `code/postprocess.sh` và đọc log đo lại. Đạt khi: thời lượng đọc khớp mục tiêu trong dung sai đã chọn, loudness đo lại gần mức đích, không vỡ tiếng khi nghe loa điện thoại.
