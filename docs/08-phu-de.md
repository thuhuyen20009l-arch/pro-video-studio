# Bài 08 — Phụ đề: từ máy nhận diện tới một lớp duy nhất

## Mục tiêu

Làm phụ đề đúng mốc thời gian, chỉ một lớp duy nhất, và đối chiếu được với kịch bản.

## Đầu ra đo được

- File phụ đề SRT qua được validator của repo.
- Bản video xuất chỉ có một lớp phụ đề duy nhất.

## Công cụ

- `python3 code/validate_srt.py <file.srt>` trong repo.
- File mẫu `examples/mini-film/subtitles.srt` để đối chiếu.

## Tiêu chí đạt

- Validator trả mã thoát 0; xem video thấy phụ đề hiện đúng lúc tiếng vang, không chồng hai lớp.

## Lỗi thường gặp

- Phụ đề bị ghép hai lần nên chữ chồng chữ.
- Mốc thời gian lệch so với kịch bản vì không đối chiếu.
- Dòng quá dài hoặc khối quá lâu khiến người xem không đọc kịp.

## Phụ đề tốt giúp video đi xa hơn

Nhiều người xem tắt tiếng. Phụ đề đúng mốc, đúng chữ giúp người xem theo dõi mà không cần tiếng.

## Quy trình hai bước bắt buộc

1. **Nhận diện tự động:** dùng Whisper (bản nhẹ trên máy yếu) hoặc công cụ nhận diện tương đương để tạo bản nháp có mốc thời gian từ tiếng trong video. Bản nháp này thường có lỗi, nhất là với tiếng Việt và tên riêng.
2. **Đối chiếu kịch bản:** mở kịch bản đã chốt, sửa nháp theo từng câu. Bước này không bỏ được: máy nghe sai tên riêng, sai dấu, sai từ đồng âm. Sửa xong mới coi là phụ đề dùng được.

Nếu kịch bản đã có sẵn và giọng đọc đọc đúng kịch bản, có thể tạo phụ đề trực tiếp từ kịch bản rồi căn mốc theo giọng — vẫn phải nghe lại để căn thời gian.

## Định dạng SRT

Mỗi khối gồm: số thứ tự, một dòng thời gian `HH:MM:SS,mmm --> HH:MM:SS,mmm`, và một hoặc hai dòng chữ. Repo có `code/validate_srt.py` kiểm tra tự động:

- Số thứ tự liên tục và đúng thứ tự.
- Thời gian hợp lệ, thời điểm bắt đầu trước kết thúc.
- Khối sau không bắt đầu trước khi khối trước kết thúc (không chồng thời gian).
- Không khối nào trống chữ.
- Cảnh báo khi một dòng chữ quá dài hoặc một khối kéo quá lâu.

Chạy: `python3 code/validate_srt.py duong-dan-phu-de.srt` (thêm `--strict` để biến cảnh báo thành lỗi). Thoát mã 0 là đạt; 1 là còn lỗi; 2 là sai cách gọi hoặc không thấy file.

## Một lớp phụ đề duy nhất

Lỗi kinh điển: phụ đề đã được "cháy" vào hình ở bước dựng (burn-in), rồi lại chèn thêm phụ đề SRT ở bước xuất. Kết quả là hai lớp chữ chồng nhau, nhòe và lệch mốc.

Quy tắc: chọn **một** cách duy nhất — cháy vào hình **hoặc** luồng phụ đề rời. Với bản đăng nền tảng hỗ trợ phụ đề rời, ưu tiên luồng rời để người xem tắt/bật được. Kiểm tra bằng cách xem frame có phụ đề: chỉ thấy một lớp chữ.

## Bài tập cuối bài

Tạo phụ đề cho video của bạn từ nhận diện tự động, đối chiếu và sửa theo kịch bản, chạy validator tới khi thoát mã 0, mux vào video thử. Đạt khi: validator đạt, nghe một câu bất kỳ thì chữ hiện đúng lúc câu đó vang lên, và chỉ có một lớp chữ trong mọi frame.

---

## Bài tiếp theo

- Bài trước: [Bài 07 — Âm thanh: giọng tự nhiên, nhạc nền, chuẩn hóa âm lượng](07-am-thanh.md)
- Bài tiếp theo: [Bài 09 — Màu sắc và xuất bản: fps, độ phân giải, codec](09-mau-va-xuat-ban.md)
- Liên quan: [Bài tập theo từng chặng](../exercises.md) · [Ma trận công cụ](../tools.md)
