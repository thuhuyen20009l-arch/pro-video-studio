# Chính sách bảo mật

Repo này gồm tài liệu giảng dạy và các script nhẹ (FFmpeg/Python) chạy trên máy người học. Không có máy chủ, cơ sở dữ liệu hay tài khoản người dùng nào trong repo.

## Không bao giờ đưa vào issue/PR

- Mật khẩu, token, khoá API, cookie hay bất kỳ secret nào.
- Email, số điện thoại, đường dẫn máy riêng hay log chưa lọc thông tin cá nhân.

Nếu một ví dụ cần file cấu hình, hãy dùng giá trị giả lập như `your-api-key-here`.

## Báo cáo lỗ hổng

Nếu phát hiện script trong repo có lỗ hổng làm hại máy người chạy (ví dụ xoá/đọc file ngoài phạm vi người dùng chỉ định), hãy mở issue chỉ ghi "báo cáo bảo mật" kèm mô tả ngắn ***không chứa dữ liệu thật*** để được hướng dẫn cách gửi chi tiết an toàn. Đừng dán secret hay dữ liệu cá nhân vào issue công khai.

## Phạm vi

- Script trong `code/` và `examples/` chỉ đọc/ghi các đường dẫn người chạy truyền vào.
- Người chạy tự chịu trách nhiệm đọc `tools.md` để biết công cụ nào cần khoá API riêng và quyền dùng của từng tài sản.
