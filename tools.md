# Ma trận công cụ theo khâu

| Khâu | Công cụ | Chạy nhẹ trên máy yếu? | Cần GPU/API ngoài? | Ghi chú kiểm chứng |
|---|---|---|---|---|
| Hậu kỳ lõi: ghép, chuẩn âm lượng, phụ đề, xuất bản | FFmpeg | Có | Không | Đã kiểm chứng trong repo bằng ví dụ `examples/mini-film` và script `code/postprocess.sh` |
| Kiểm tra file phụ đề SRT | Python 3 thuần (validator trong `code/`) | Có | Không | Đã kiểm chứng bằng `code/test_validate_srt.py` |
| Tạo khung thư mục dự án | Bash + templates | Có | Không | Script `code/new_project.sh` dùng được ngay |
| Cảnh 3D, vật thể, camera ảo | Blender, Three.js | Tùy mức độ | Không bắt buộc; render nặng cần máy mạnh/GPU | Repo trình bày nguyên tắc dựng cảnh ở bài 05; việc cài và render sâu tùy máy, không nằm trong phần lõi đã kiểm chứng |
| Dựng timeline bằng code | HyperFrames, Remotion | Tùy dự án | Không bắt buộc | Repo trình bày nguyên tắc ở bài 06 để áp dụng cả khi dùng phần mềm dựng thường; cài đặt theo tài liệu chính thức của từng công cụ |
| Phụ đề tự động từ tiếng | Whisper | Bản mô hình nhỏ chạy được trên CPU; mô hình lớn cần máy mạnh | Không bắt buộc (chạy cục bộ được) | Bài 08 dạy quy trình Whisper rồi đối chiếu kịch bản; không có bản phụ đề nào được tin mặc định |
| Tải nội dung về phân tích | yt-dlp | Có | Không | Chỉ dùng cho nội dung được phép tải; tải mẫu công khai không cấp quyền dùng lại thương mại |
| Generator video AI nặng | Model tạo chuyển động/nhân vật bằng AI | Không, trừ bản rất nhẹ | Thường cần GPU riêng hoặc API trả phí | Tùy chọn ở giai đoạn nâng cao; không phải điều kiện tiên quyết của quy trình trong repo |

## Cách đọc bảng này

- Cột "Đã kiểm chứng trong repo" chỉ khẳng định những gì đã chạy thật tại chỗ: FFmpeg hậu kỳ, validator Python và ví dụ mini-film.
- Với Blender/Three.js, HyperFrames/Remotion, Whisper: repo dạy vị trí của chúng trong quy trình và cách kiểm chứng đầu ra; kết quả trên máy của bạn phụ thuộc cài đặt và phần cứng.
- Không công cụ nào trong bảng tự nó làm video "hay". Chất lượng đến từ quy trình: brief đúng, cảnh có chuyển động thật, tiếng đo được, phụ đề một lớp, và vòng QA xem frame trước khi giao.
