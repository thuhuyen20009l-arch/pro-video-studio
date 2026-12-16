# Bài tập theo từng chặng

Mỗi chặng có một sản phẩm cụ thể và tiêu chí đạt đo được. Chưa đạt thì làm lại chặng đó, đừng nhảy sang chặng sau.

## Chặng 0 — Đọc hiểu quy trình

- Sản phẩm: tự kể lại đủ 7 khâu (brief → kịch bản → storyboard → tiền kỳ → dựng → hậu kỳ tiếng/phụ đề → xuất bản/QA) bằng lời của mình.
- Đạt khi: kể đúng thứ tự, nói được vì sao phải kiểm tra trước khi giao.

## Chặng 1 — Brief một trang

- Sản phẩm: điền `templates/brief.md` cho một video thật của bạn.
- Đạt khi: có đủ người xem mục tiêu, một thông điệp chính, định dạng dọc/ngang, thời lượng mục tiêu và một mốc tham khảo được phân tích hợp pháp (xem bài 01).

## Chặng 2 — Kịch bản đọc được trong thời gian mục tiêu

- Sản phẩm: kịch bản theo `templates/script.md`, đọc thành tiếng bấm giờ.
- Đạt khi: thời gian đọc thật lệch không quá 15% so với thời lượng mục tiêu; không có câu nào phải nín hơi giữa chừng một cách bất tự nhiên.

## Chặng 3 — Storyboard và shot-list

- Sản phẩm: bảng shot-list theo `templates/shot-list.csv`, mỗi cảnh một dòng.
- Đạt khi: người khác nhìn bảng là dựng lại được video mà không cần hỏi thêm; mọi cảnh đều ghi rõ nguồn hình/tiếng.

## Chặng 4 — Dựng clip test chuyển động thật

- Sản phẩm: clip 5–10 giây có vật thể hoặc camera chuyển động, chạy `examples/mini-film/make_test_clip.sh` rồi tự làm phiên bản của riêng mình.
- Đạt khi: trích 3 frame (đầu/giữa/cuối) đều thấy chuyển động khác nhau; không có khung nào bị vật chắn mất tâm điểm; chữ nằm gọn trong khung.

## Chặng 5 — Hậu kỳ tiếng đo được

- Sản phẩm: file đã qua `code/postprocess.sh`.
- Đạt khi: báo cáo đo lại ghi rõ mean/max volume; không clipping (max volume dưới 0 dB, lý tưởng quanh −1 dB hoặc thấp hơn); nghe bằng tai thấy giọng rõ hơn nhạc nền.

## Chặng 6 — Phụ đề đúng mốc, một lớp

- Sản phẩm: file `.srt` qua được `code/validate_srt.py` (exit code 0).
- Đạt khi: validator xanh; mở video thấy đúng một lớp phụ đề; đọc soát thủ công không sót câu.

## Chặng 7 — Xuất bản có bằng chứng

- Sản phẩm: file cuối kèm kết quả ffprobe (độ phân giải, fps, thời lượng, có đủ stream hình và tiếng).
- Đạt khi: số đo khớp mục tiêu đã ghi trong brief ở bài 01.

## Chặng 8 — QA và rút kinh nghiệm

- Sản phẩm: checklist `templates/qa-checklist.md` đã điền cho video của bạn.
- Đạt khi: mọi dòng đều có đánh dấu đạt/chưa đạt kèm ghi chú; lỗi tìm thấy được sửa và kiểm lại, không để lại dòng "chưa kiểm".

## Năm lỗi kinh điển cần tránh

1. **Ảnh tĩnh giả dạng video.** Một ảnh đứng yên để năm giây không phải cảnh phim. Cảnh thật cần chuyển động: vật di chuyển, camera dịch, hoặc ít nhất là nhịp hình có chủ đích. Kiểm chứng bằng cách trích 3 frame cách nhau — giống hệt nhau là trượt.
2. **Giọng đọc quá chậm.** Lời đọc chậm hơn nhịp nói tự nhiên khiến người xem bỏ. Đọc thử bấm giờ ở chặng 2; nếu thừa thời gian, cắt chữ chứ đừng kéo nhịp.
3. **Phụ đề chồng hai lớp.** Thường do vừa nhúng phụ đề cứng vào hình vừa thêm phụ đề mềm. Chỉ giữ một lớp: hoặc nhúng trong file xuất, hoặc để file phụ đề rời — kiểm bằng cách xem frame giữa cảnh có thoại.
4. **Nhân vật/chủ thể bị vật chắn.** Cây, biển báo, vật trang trí nằm giữa đường camera là lỗi khung hình, không phải "chi tiết phong phú". Tự xem frame ở mọi mốc trước khi giao.
5. **Nhầm fps máy ảo với fps điện thoại thật.** Số fps đo trên máy render yếu (đặc biệt render phần mềm không GPU) không đại diện cho máy người xem. Chỉ khẳng định fps của file xuất bằng ffprobe, và fps trải nghiệm thật phải kiểm trên thiết bị thật.
