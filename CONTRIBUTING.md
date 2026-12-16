# Đóng góp cho Pro Video Studio

Repo này dạy dựng video theo quy trình xưởng phim. Mọi đóng góp đều được chào đón — sửa lỗi chính tả, sửa link hỏng, bổ sung bài tập, hay cải thiện script đều quý như nhau.

## Chạy kiểm tra trước khi gửi

Một lệnh chạy toàn bộ kiểm tra nhẹ (test validator, cú pháp shell, validator trên file mẫu, ffprobe trên clip mẫu):

```bash
bash scripts/run_tests.sh
```

Script dừng với mã thoát khác 0 nếu một bước hỏng. CI trên GitHub chạy đúng lệnh này cho mọi push và pull request — hãy chạy ở máy mình trước để đỡ một vòng chờ.

## Cách làm việc

- Tạo nhánh từ `main` với tên ngắn gọn: `fix/...`, `docs/...`, `feat/...` (ví dụ `docs/sua-link-bai-08`).
- Thông điệp commit viết ngắn gọn, dạng mệnh lệnh, tiếng Việt hoặc tiếng Anh — nhất quán trong một pull request. Nhìn `git log` của repo là đủ mẫu.
- Mỗi pull request sửa một việc chính; đừng gộp sửa nội dung với đổi cấu trúc lớn trong cùng một PR.
- Giữ giọng văn của các bài học: nói rõ "đạt hay chưa đạt" bằng tiêu chí đo được, không tuyên bố quá mức những gì chưa kiểm chứng.

## Phạm vi chấp nhận được

- Sửa lỗi, bổ sung và làm rõ nội dung đã có; thêm file bằng chứng kiểm chứng cho ví dụ.
- Sửa script kèm test chứng minh hành vi mới (đặc biệt là `code/validate_srt.py`).
- Không chép nội dung khoá học, sách hay tài liệu có bản quyền của người khác vào repo.
- Không thêm testimonial, danh hiệu hay số liệu người dùng không có bằng chứng.

## Tuyệt đối không đưa vào repo

- Thư, mật khẩu, token, khoá API hay bất kỳ secret nào — kể cả trong issue, PR hay file ví dụ.
- Email, số điện thoại, đường dẫn tuyệt đối trên máy cá nhân hay thông tin cá nhân của người thứ ba.
- File lớn không cần thiết (clip thử tự sinh ở bản địa thì để ngoài repo; xem `.gitignore`).

Nếu lỡ đưa secret vào commit, hãy báo ngay bằng issue chỉ ghi "có secret cần xử lý" (không trích lại secret) để được hướng dẫn gỡ và xoay khoá.
