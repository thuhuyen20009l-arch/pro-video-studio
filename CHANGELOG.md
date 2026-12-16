# Changelog

Mọi thay đổi đáng chú ý của repo được ghi ở đây, theo định dạng [Keep a Changelog](https://keepachangelog.com/vi/1.1.0/) và repo tuân thủ [Semantic Versioning](https://semver.org/lang/vi/) ở mức bản phát hành.

## [Unreleased]

## [0.2.0] - 2026-12-16

### Added

- README: mục "Học xong bạn làm được gì" với thời gian học phần lõi và công cụ tối thiểu; mục lục 10 bài liên kết trực tiếp tới từng file `docs/`; sơ đồ quy trình Mermaid; badge trạng thái CI.
- Chuẩn cấu trúc cho cả 10 bài `docs/`: Mục tiêu — Đầu ra đo được — Công cụ — Tiêu chí đạt — Lỗi thường gặp — Bài tiếp theo, kèm liên kết qua lại giữa các bài (trước đây các bài chưa liên kết lẫn nhau).
- Mục "English summary" ở đầu README (dịch đúng phạm vi đã kiểm chứng, ghi rõ giới hạn) để người học quốc tế tìm thấy repo.
- Hạ tầng repo: `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, mẫu issue (báo lỗi, hỏi bài học) và mẫu pull request.
- `scripts/run_tests.sh`: một lệnh chạy toàn bộ kiểm tra nhẹ; GitHub Actions (`.github/workflows/ci.yml`) chạy lệnh này trên push/PR.
- `examples/mini-film/EVIDENCE.md` kèm contact sheet ba frame QA: tách bạch phần đã kiểm chứng với phần chỉ ở mức nguyên tắc.
- Test validator bổ sung cho các ca biên: phút/giây vượt 59, giờ ba chữ số, thiếu mũi tên thời gian, kết thúc trùng bắt đầu.

### Fixed

- Validator phụ đề nay báo lỗi khi phút/giây vượt quá 59 (trước đây regex hai chữ số nhận cả 60–99 và tính ra mốc sai).

### Verified

- `bash scripts/run_tests.sh` đạt toàn bộ ở máy tạo repo: 12/12 test validator, cú pháp mọi script shell, validator trên phụ đề mẫu, ffprobe clip mẫu 720×1280.

## [0.1.0] - 2026-12-16

### Added

- Bản đầu tiên: 10 bài học theo quy trình xưởng phim (`docs/01`–`10`), mẫu brief/kịch bản/shot-list/checklist QA (`templates/`), script hậu kỳ FFmpeg, validator phụ đề SRT kèm test, script tạo khung dự án (`code/`), ví dụ trọn vòng `examples/mini-film/` với clip mẫu 720×1280, 30 fps, cùng `exercises.md`, `tools.md` và giấy phép MIT.

### Verified

- Test validator 8/8 đạt; clip mẫu đo lại đạt loudness quanh đích −14 LUFS; ba frame QA tự xem ở các mốc 0,5s/3s/5,5s.

[Unreleased]: https://github.com/thuhuyen20009l-arch/pro-video-studio/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/thuhuyen20009l-arch/pro-video-studio/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/thuhuyen20009l-arch/pro-video-studio/releases/tag/v0.1.0
