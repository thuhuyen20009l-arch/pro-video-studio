# Bài 05 — Dựng cảnh và quay/giả lập bằng code

## Mục tiêu

Đặt camera, ánh sáng và chuyển động có nhịp chuẩn bị–tới đích, giữ khung hình không bị chắn và chữ nằm trong vùng an toàn.

## Đầu ra đo được

- Clip từng cảnh có chuyển động thật, xem được bằng frame trích ra.

## Công cụ

- FFmpeg `lavfi` cho ví dụ tự sinh; editor timeline nếu dựng thủ công.
- Blender, Three.js được nhắc ở mức nguyên tắc trong `tools.md` — đọc ma trận công cụ trước khi chọn.

## Tiêu chí đạt

- Xem frame từng cảnh: chuyển động có đầu và đích rõ, chủ thể không bị vật chắn, chữ không tràn vùng an toàn.

## Lỗi thường gặp

- Cảnh đứng yên như ảnh tĩnh vì thiếu chuyển động có chủ đích.
- Vật trang trí chắn chủ thể hoặc chắn chữ.
- Chữ đặt sát mép khung, bị cắt khi xuất hoặc đổi nền tảng.

## Nguyên tắc chung của một cảnh đạt

Một cảnh "ra chất phim" không cần nhiều hiệu ứng. Nó cần bốn thứ đúng: chủ thể rõ, camera có chủ đích, chuyển động có nhịp, ánh sáng đủ đọc được hình.

## Camera

- Quyết định trước: máy tĩnh, máy bám theo chủ thể, hay máy di chuyển tạo chiều sâu.
- Tâm điểm của cảnh phải nhìn thấy liên tục. Trước khi dựng, đảm bảo không vật trang trí nào nằm trên đường giữa camera và chủ thể — lỗi chắn tâm điểm là lỗi khung hình phổ biến nhất và chỉ thấy được khi xem frame.
- Trong cảnh 3D bằng code (Blender, Three.js), hãy kiểm tra khung hình dọc (điện thoại) và ngang ngay từ bản thử đầu; khung dọc hẹp hơn nhiều và dễ mất chủ thể ở mép.

## Chuyển động có nhịp

Chuyển động giống người thật không đến từ việc mọi thứ di chuyển cùng tốc độ. Nhịp chuẩn gồm ba đoạn:

1. **Chuẩn bị:** chủ thể hơi chùng xuống trước khi nhảy, camera khựng rất nhẹ trước khi pan.
2. **Tới đích:** phần chính của chuyển động diễn ra nhanh, dứt khoát.
3. **Thả lỏng (easing):** tới đích thì chậm dần, không dừng khựng đột ngột.

Khi dựng bằng code, dùng hàm easing (ví dụ ease-out cho đoạn tới đích) thay cho tốc độ hằng số. Khi dùng clip có sẵn, cắt tại điểm chuyển động đẹp nhất thay vì ôm trọn clip dài.

Cảnh đứng yên hoàn toàn không phải chuyển động. Kiểm chứng: trích frame đầu và cuối cảnh; hai frame giống hệt nhau nghĩa là cảnh đó chưa đạt, trừ khoảng lặng có chủ đích đã ghi trong shot-list.

## Ánh sáng

- Chủ thể phải tách khỏi nền: nguồn sáng chính chiếu vào chủ thể, nền tối hoặc sáng hơn ở mức vừa đủ.
- Cảnh 3D tự dựng bằng khối hình cơ bản dễ trông thô. Bù lại bằng bố cục có chiều sâu (vật ở nhiều lớp trước/sau), ánh sáng tạo khối và chuyển động tốt; nói thẳng giới hạn này thay vì khẳng định "như phim thật" khi chưa đạt.
- Kiểm tra độ sáng trên đúng thiết bị xem mục tiêu khi có thể; ảnh chụp kiểm chứng trên máy render không đại diện cho mọi màn hình.

## Vùng an toàn cho chữ

Chữ tiêu đề và phụ đề để trong vùng giữa khung, tránh sát mép trên/dưới vì nền tảng có thể phủ nút bấm và ghi chú riêng. Chữ quá dài phải ngắt dòng trước khi xuất, không để tràn khung.

## Bài tập cuối bài

Dựng một cảnh/cảnh test 5–10 giây bằng code hoặc phần mềm của bạn: có chuyển động theo nhịp chuẩn bị–tới đích, camera không để vật chắn tâm điểm. Trích 3 frame đầu/giữa/cuối và tự xem. Đạt khi ba frame khác nhau rõ, tâm điểm luôn nhìn thấy, chữ không tràn.

---

## Bài tiếp theo

- Bài trước: [Bài 04 — Tiền kỳ: tài sản và quyền dùng](04-tien-ky-tai-san-va-quyen.md)
- Bài tiếp theo: [Bài 06 — Dựng trên timeline](06-dung-timeline.md)
- Liên quan: [Bài tập theo từng chặng](../exercises.md) · [Ma trận công cụ](../tools.md)
