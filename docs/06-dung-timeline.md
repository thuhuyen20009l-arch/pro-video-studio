# Bài 06 — Dựng trên timeline

## Mục tiêu

Xếp cảnh, chữ và tiếng thành một dòng thời gian đúng thứ tự để video liền mạch từ đầu đến cuối.

## Đầu ra đo được

- Timeline chạy trọn mạch video: hình, tiếng và chữ khớp nhau.

## Công cụ

- Editor thường hoặc timeline dạng code (FFmpeg), tuỳ quy trình bạn chọn ở bài 05.

## Tiêu chí đạt

- Xem liền một mạch từ đầu đến cuối không hụt, không chồng lớp ngoài ý muốn.

## Timeline là nơi các cảnh gặp nhau

Sau khi cảnh đã ổn, xếp các cảnh theo thứ tự kịch bản trên timeline. Dù dựng bằng phần mềm kéo-thả thông thường hay bằng code (HyperFrames, Remotion và các công cụ tương đương), nguyên tắc vẫn giống nhau.

## Thứ tự việc trên timeline

1. Đặt cảnh theo đúng shot-list. Tổng thời lượng phải khớp brief trước khi tinh chỉnh từng giây.
2. Cắt cảnh tại điểm chuyển động đẹp nhất, không ôm clip dài thừa.
3. Đặt tiếng trước khi chốt hình: giọng đọc quyết định nhịp cắt. Nếu giọng dài hơn cảnh, sửa cảnh hoặc kịch bản; đừng ép giọng chạy nhanh bất thường để vừa cảnh.
4. Đặt nhạc và hiệu ứng dưới giọng. Nhạc nền phải nhỏ hơn tiếng người đủ rõ khi nghe ở loa điện thoại.
5. Chữ trên màn hình và phụ đề chỉ chèn ở khâu cuối, một lớp duy nhất (xem bài 08).

## Dùng được cho cả editor thường và dựng bằng code

- **Editor thường:** kéo cảnh lên timeline, cắt, nối xuôi là chạy được. Mọi quy tắc trong repo (brief, kịch bản, storyboard, QA theo frame) áp dụng nguyên vẹn.
- **Dựng bằng code:** mỗi cảnh là một khối có thời lượng, vị trí, chuyển động khai báo rõ ràng. Lợi thế là sửa một số là đổi được cả video, và kiểm tra lại bằng cách chạy lại. Nhược điểm là cần học cấu trúc công cụ; repo chỉ dùng ví dụ FFmpeg tự chạy được làm chuẩn, còn HyperFrames/Remotion chỉ nêu nguyên tắc.

## Lỗi thường gặp

- Cảnh đứng yên lặp lại dài mà không có lý do.
- Đổi cảnh giữa câu nói, làm câu bị cụt.
- Chữ/phụ đề đã cháy vào hình (burn-in) rồi lại chèn thêm một lớp phụ đề nữa — phụ đề bị chồng lớp, nhìn nhòe và sai mốc.
- Tổng thời lượng lệch brief mà không ai cộng lại.

## Bài tập cuối bài

Dựng timeline cho video của bạn theo shot-list. Đạt khi: tổng thời lượng khớp brief, không câu nói nào bị cắt giữa chừng, chỉ có một lớp phụ đề duy nhất ở bản xuất.

---

## Bài tiếp theo

- Bài trước: [Bài 05 — Dựng cảnh và quay/giả lập bằng code](05-dung-canh-bang-code.md)
- Bài tiếp theo: [Bài 07 — Âm thanh: giọng tự nhiên, nhạc nền, chuẩn hóa âm lượng](07-am-thanh.md)
- Liên quan: [Bài tập theo từng chặng](../exercises.md) · [Ma trận công cụ](../tools.md)
