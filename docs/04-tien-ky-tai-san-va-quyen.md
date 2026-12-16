# Bài 04 — Tiền kỳ: tài sản và quyền dùng

## Mục tiêu

Gom đủ hình, tiếng, nhạc và font trước khi dựng, và biết quyền dùng của từng thứ.

## Đầu ra đo được

- Thư mục dự án đủ bốn nhóm tài sản cần dùng.
- Mỗi tài sản ghi rõ nguồn và quyền dùng.

## Công cụ

- `bash code/new_project.sh <ten-du-an>` để tạo khung thư mục chuẩn.
- Danh sách tài sản ở mục dưới.

## Tiêu chí đạt

- Vào khâu dựng không bị thiếu file giữa chừng; mọi tài sản đều có nguồn và quyền dùng rõ ràng.

## Lỗi thường gặp

- Dựng rồi mới đi tìm nhạc, font hay tiếng nên bị chờ nhau.
- Dùng tài sản không rõ quyền vì thấy sẵn trên mạng.

## Tiền kỳ là khâu chuẩn bị trước khi dựng

Trước khi mở phần mềm dựng, gom đủ mọi thứ video cần và chốt quyền dùng của từng thứ. Thiếu bước này, video hay bị dừng giữa chừng vì thiếu tiếng, sai font, hoặc phải thay nhạc ở phút cuối.

## Danh sách tài sản cần chốt

- **Hình/cảnh:** quay tự tạo, cảnh 3D tự dựng, hay hình được phép dùng. Ghi nguồn từng mục trong shot-list.
- **Tiếng:** giọng đọc tự thu hoặc giọng tổng hợp có quyền dùng; nhạc nền; hiệu ứng âm thanh. Ghi quyền cho từng file.
- **Chữ:** font có quyền dùng thương mại hoặc font mở; nội dung chữ trên màn hình và phụ đề.
- **Logo/nhận diện:** file gốc, đúng phiên bản được phép dùng.

## Quyền dùng là thói quen, không phải thủ tục

1. Chỉ dùng tài sản do bạn tự tạo, tài sản mở có giấy phép cho phép, hoặc tài sản đã được chủ sở hữu cho phép.
2. "Xem được trên mạng" không đồng nghĩa "dùng lại được". Video mẫu, nhạc hay hình trên mạng xã hội vẫn thuộc về người đăng.
3. Công cụ tải nội dung (ví dụ yt-dlp) chỉ nên dùng với nội dung bạn được phép tải về phân tích. Tải được một file không tạo ra quyền dùng lại file đó trong sản phẩm của bạn.
4. Ghi nguồn và loại giấy phép ngay trong thư mục dự án. Khi đổi nhạc, đổi hình ở phút cuối, vẫn tra lại được quyền của bản thay thế.
5. Với nội dung do máy tự sinh (hình test, tiếng tone, cảnh dựng bằng code), quyền dùng do bạn kiểm soát ngay từ đầu — đây là lý do ví dụ trong repo dùng toàn bộ nguồn tự sinh.

## Tổ chức thư mục dự án

Dùng `code/new_project.sh ten-du-an` để tạo khung thư mục chuẩn (brief, kịch bản, storyboard, tài sản theo loại, dựng, phụ đề, xuất bản, QA). Giữ file gốc và file đã xử lý tách riêng; file xuất cuối luôn nằm ở thư mục exports và có báo cáo kiểm tra đi kèm.

## Bài tập cuối bài

Tạo một dự án bằng script, gom đủ tài sản cho video của bạn và ghi nguồn/quyền từng mục vào shot-list. Đạt khi không còn mục nào ghi "chưa rõ nguồn".

---

## Bài tiếp theo

- Bài trước: [Bài 03 — Storyboard và shot-list](03-storyboard-shot-list.md)
- Bài tiếp theo: [Bài 05 — Dựng cảnh và quay/giả lập bằng code](05-dung-canh-bang-code.md)
- Liên quan: [Bài tập theo từng chặng](../exercises.md) · [Ma trận công cụ](../tools.md)
