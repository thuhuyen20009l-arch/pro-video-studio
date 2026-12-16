# Checklist QA — (điền tên video)

Điền sau khi tự xem frame và nghe lại. Mỗi mục ghi kết quả kèm bằng chứng (file/log/mốc giây), không đánh dấu suông.

## Hình

- [ ] Frame đầu/giữa/cuối đã trích và tự xem. Bằng chứng: `07_qa/`
- [ ] Tâm điểm không bị vật thể chắn ở các frame đã xem.
- [ ] Chữ trên hình không tràn, không cắt, không sát mép khó đọc.
- [ ] Cảnh có chuyển động nhìn thấy được (trừ khoảng lặng có ghi trong shot-list).

## Tiếng

- [ ] Giọng đọc tốc độ tự nhiên; thời lượng đọc đối chiếu kịch bản: ___ giây.
- [ ] Nhạc nền thấp hơn giọng, nghe rõ trên loa điện thoại.
- [ ] Loudness đo lại sau chuẩn hóa (volumedetect/loudnorm): ___ LUFS, đỉnh ___ dBTP. Log: ___
- [ ] Không vỡ tiếng khi nghe lại.

## Phụ đề

- [ ] SRT qua validator (`validate_srt.py`), mã thoát: ___
- [ ] Nghe thử vài câu: chữ hiện đúng lúc tiếng vang, đúng chính tả theo kịch bản.
- [ ] Chỉ một lớp phụ đề duy nhất trong mọi frame đã xem.

## File xuất

- [ ] ffprobe: phân giải ___ x ___, fps ___, thời lượng ___ giây, đủ các luồng hình/tiếng/phụ đề.
- [ ] Codec đúng brief (ví dụ H.264 + AAC trong MP4).
- [ ] Dung lượng file: ___ MB.

## Kết luận

- [ ] ĐẠT — đủ bằng chứng kèm theo.
- [ ] CHƯA ĐẠT — lý do và việc sửa tiếp: ___
