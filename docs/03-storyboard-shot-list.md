# Bài 03 — Storyboard và shot-list

## Mục tiêu

Vẽ được từng cảnh và lập shot-list đủ rõ để biết cảnh nào dựng ra sao, theo thứ tự nào.

## Đầu ra đo được

- Storyboard gọn cho mọi cảnh quan trọng.
- Shot-list điền đủ từng cảnh của video.

## Công cụ

- `templates/shot-list.csv` trong repo.
- Giấy hoặc công cụ vẽ storyboard đơn giản.

## Tiêu chí đạt

- Người khác nhìn shot-list là dựng được đúng thứ tự cảnh mà không cần hỏi lại bạn.

## Lỗi thường gặp

- Storyboard vẽ đẹp nhưng thiếu shot-list nên lúc dựng vẫn phải đoán.
- Một cảnh dài không chia nhỏ thành các shot quay/dựng được.

## Storyboard là gì?

Storyboard là bản vẽ (hoặc mô tả khung hình) của từng cảnh theo thứ tự thời gian. Shot-list là bảng liệt kê từng cảnh: cảnh đó quay/dựng bằng gì, máy ở đâu, chủ thể làm gì, dài bao lâu, dùng tài sản nào.

Hai thứ này giúp thấy trước vấn đề: cảnh nào trống, cảnh nào bị chắn, chữ có tràn khung không — trước khi tốn công dựng.

## Cách làm storyboard gọn

1. Chia kịch bản thành từng cảnh theo mỗi thay đổi hình ảnh.
2. Mỗi cảnh vẽ một khung: chủ thể ở đâu, hướng nhìn của người xem nằm ở đâu, chữ (nếu có) đặt chỗ nào.
3. Ghi chú chuyển động: camera tĩnh hay di chuyển, chủ thể đi từ đâu tới đâu, vật nào tuyệt đối không được nằm giữa đường nhìn.
4. Đánh dấu vùng an toàn: trên điện thoại dọc, phần chữ và phụ đề nằm ở vùng giữa-dưới; tránh sát bốn mép.

## Shot-list

Dùng `templates/shot-list.csv`. Mỗi dòng một cảnh, gồm: số cảnh, thời lượng, mô tả hình, chuyển động camera, âm thanh, chữ/phụ đề, và nguồn tài sản.

Quy tắc đo được:

- Tổng thời lượng các cảnh cộng lại phải khớp thời lượng mục tiêu trong brief (dung sai nhỏ).
- Cảnh nào cũng có chuyển động nhìn thấy được: chủ thể di chuyển, camera dịch/chuyển góc, hoặc ít nhất nhịp hình thay đổi có chủ đích. Cảnh đứng yên hoàn toàn chỉ chấp nhận khi là khoảng lặng có lý do rõ ràng.
- Không cảnh nào để vật thể chắn tâm điểm ở khung giữa cảnh.

## Bài tập cuối bài

Làm storyboard và shot-list cho video ở bài 02. Đưa cho một người khác đọc bảng và hỏi: "Bạn có dựng lại được video này không?" Nếu họ còn phải hỏi thêm nhiều câu, bảng chưa đạt — bổ sung tới khi không cần hỏi.

---

## Bài tiếp theo

- Bài trước: [Bài 02 — Kịch bản](02-kich-ban.md)
- Bài tiếp theo: [Bài 04 — Tiền kỳ: tài sản và quyền dùng](04-tien-ky-tai-san-va-quyen.md)
- Liên quan: [Bài tập theo từng chặng](../exercises.md) · [Ma trận công cụ](../tools.md)
