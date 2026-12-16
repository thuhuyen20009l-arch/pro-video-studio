# Tự dựng video như một xưởng phim chuyên nghiệp

[![10 bài học](https://img.shields.io/badge/10_bài_học-FFmpeg_%2B_Python-2563eb)](docs/01-brief-va-mau-tham-khao.md) [![Không cần GPU](https://img.shields.io/badge/GPU-không_cần-16a34a)](#cần-gì-để-bắt-đầu) [![License MIT](https://img.shields.io/github/license/thuhuyen20009l-arch/pro-video-studio)](#giấy-phép)

![Ảnh bìa repo: ba khung hình clip mẫu dọc theo thời gian](assets/cover.jpg)

Clip mẫu trong repo (file `examples/mini-film/sample.mp4`) là clip test tự sinh để học quy trình hậu kỳ và QA; hộp cam di chuyển trái → giữa → phải là chuyển động có chủ đích để kiểm khung hình và mốc thời gian, không phải phim mẫu thành phẩm.

## English summary

**Pro Video Studio** is a Vietnamese-language, step-by-step course for making a video from start to finish the way a small film studio works: write a brief, script, storyboard and shot list, gather assets with clear usage rights, build scenes, assemble a timeline, clean up audio, time subtitles, export, and run a measurable QA pass before publishing. It is written for beginners making vertical short videos or horizontal YouTube videos, and for creators whose videos keep failing on basics such as static-looking frames, unnatural narration, double subtitle layers, or text overflowing the frame.

The course has 10 lessons in [`docs/`](docs/) (01 brief → 02 script → 03 storyboard/shot list → 04 pre-production/assets → 05 building scenes with code → 06 timeline → 07 audio → 08 subtitles → 09 colour/export → 10 QA and metrics), plus exercises with pass/fail criteria in [`exercises.md`](exercises.md). The tested core needs only FFmpeg and Python 3 — no GPU and no paid services — and includes a subtitle validator ([`code/validate_srt.py`](code/validate_srt.py)) and a post-processing script ([`code/postprocess.sh`](code/postprocess.sh)).

Try the built-in example in a few minutes:

```bash
bash examples/mini-film/make_test_clip.sh
python3 code/validate_srt.py examples/mini-film/subtitles.srt
```

Honest limits: the example clip is a self-generated QA test clip (720×1280, 30 fps), not a finished film. Tools such as Blender, Three.js, HyperFrames, Remotion and Whisper are taught at workflow/principle level in the lessons and [`tools.md`](tools.md); they were not deeply run as part of this repository. Heavy AI video generators still need separate GPU/API capacity. The lessons below are in Vietnamese.

Repo này dạy quy trình làm một video từ đầu tới cuối theo cách làm việc của một xưởng phim nhỏ: có brief rõ ràng, kịch bản, storyboard, shot-list, dựng cảnh, dựng timeline, xử lý tiếng, phụ đề, xuất bản và vòng kiểm tra chất lượng (QA) tự xem lại trước khi giao.

Mọi bài học đều đi kèm tiêu chí "đạt hay chưa đạt" đo được. Repo không hứa biến người mới thành đạo diễn lớn sau một buổi, và không hứa mọi công cụ AI đều chạy trên máy yếu. Phần lõi dùng FFmpeg và Python nhẹ, không cần GPU.

## Ai học được?

- Người mới muốn làm video ngắn dọc cho mạng xã hội hoặc video ngang cho YouTube.
- Creator đã biết dựng cơ bản nhưng video vẫn hay bị lỗi: hình tĩnh như ảnh, giọng đọc chậm hoặc rè, phụ đề chồng lớp, chữ tràn khung, nhân vật bị che khuất.
- Người muốn tự dựng video bằng code (FFmpeg, timeline dạng code) thay vì chỉ kéo thả thủ công.

## Cần gì để bắt đầu?

Phần lõi của repo chỉ cần:

- Máy tính còn trống vài trăm MB để chứa clip thử.
- [FFmpeg](https://ffmpeg.org/download.html) — công cụ lõi cho hậu kỳ, chuẩn hóa âm lượng, ghép phụ đề và xuất bản. Chạy nhẹ, không cần GPU.
- Python 3 — dùng cho validator phụ đề trong `code/`. Không cần thư viện ngoài.

Các công cụ tùy chọn như Blender, Three.js, HyperFrames, Remotion hay Whisper được nhắc trong giáo trình và `tools.md`. Chúng không phải điều kiện tiên quyết: học xong phần lõi trước, thêm công cụ sau khi đã hiểu quy trình.

## Lộ trình học theo thứ tự

| Bài | Chủ đề | Học xong làm được gì |
|---|---|---|
| 01 | Brief và mẫu tham khảo | Viết được yêu cầu gọn trong một trang, phân tích mẫu hợp pháp mà không sao chép |
| 02 | Kịch bản | Viết lời đọc theo nhịp nói tự nhiên, ước lượng thời lượng |
| 03 | Storyboard và shot-list | Vẽ được từng cảnh, biết cảnh nào quay/dựng ra sao |
| 04 | Tiền kỳ: tài sản và quyền dùng | Gom đủ hình, tiếng, nhạc, font và biết quyền dùng của từng thứ |
| 05 | Dựng cảnh bằng code | Đặt camera, ánh sáng, chuyển động có nhịp chuẩn bị–tới đích, khung hình không bị chắn |
| 06 | Dựng timeline | Xếp cảnh, chữ và tiếng thành một dòng thời gian có thứ tự |
| 07 | Âm thanh | Giọng đọc tự nhiên, nhạc nền không át tiếng, loudness đo được, không clipping |
| 08 | Phụ đề | Phụ đề đúng mốc thời gian, một lớp duy nhất, đối chiếu với kịch bản |
| 09 | Màu và xuất bản | Chọn đúng fps, độ phân giải dọc/ngang, codec; kiểm bằng ffprobe |
| 10 | QA và học từ số liệu | Tự xem frame đầu/giữa/cuối, sửa lỗi, rút kinh nghiệm từ lượt đăng trước |

Đọc bài theo thứ tự 01 → 10. Mỗi bài ở thư mục `docs/`. Bài tập kèm tiêu chí đạt nằm ở `exercises.md`.

## Chạy ví dụ đầu tiên trong vài phút

Ví dụ `examples/mini-film/` tự sinh một clip test dọc 720×1280, 6 giây, bằng nguồn hợp pháp (hình và tiếng đều do máy tự tạo), rồi chạy trọn vòng hậu kỳ:

```bash
# 1. Tạo clip test tự sinh
bash examples/mini-film/make_test_clip.sh

# 2. Kiểm tra file phụ đề mẫu
python3 code/validate_srt.py examples/mini-film/subtitles.srt

# 3. Chuẩn hóa âm lượng + ghép phụ đề + in báo cáo ffprobe
bash code/postprocess.sh \
  examples/mini-film/out/clip_raw.mp4 \
  examples/mini-film/out/clip_final.mp4 \
  examples/mini-film/subtitles.srt

# 4. Trích frame để tự xem ở ba mốc
mkdir -p examples/mini-film/out/qa
for t in 0.5 3 5.5; do
  ffmpeg -y -ss $t -i examples/mini-film/out/clip_final.mp4 -frames:v 1 examples/mini-film/out/qa/frame_$t.png
done
```

Mở ba ảnh vừa trích và tự trả lời: chữ có tràn khung không? Phụ đề có một lớp duy nhất không? Tâm điểm có bị che không? Trả lời được cả ba mới tính là đạt bài đầu.

Muốn tạo khung thư mục cho một dự án phim mới:

```bash
bash code/new_project.sh ten-du-an
```

## Tiêu chí học xong một bài

- Làm được sản phẩm của bài đó mà không nhìn lời giải mẫu.
- Đo được bằng số hoặc bằng mắt đã kiểm: thời lượng, fps, độ phân giải, mức âm lượng, mốc phụ đề, frame trích xem.
- Nói được phần nào mình chưa kiểm chứng được trên máy của mình. Đây là thói quen quan trọng nhất của xưởng phim: không báo "đã xong" khi chưa có bằng chứng.

## Giới hạn trung thực

- Phần lõi FFmpeg/Python trong repo chạy nhẹ trên máy yếu, không cần GPU. Các ví dụ đóng gói đã được chạy thử và kiểm bằng ffprobe cùng validator phụ đề trong lượt tạo repo.
- Generator video AI nặng (tạo chuyển động giống người thật bằng model lớn) thường cần GPU riêng hoặc API trả phí. Repo này dạy quy trình để dùng chúng đúng chỗ khi có điều kiện, chứ không thay thế phần cứng đó.
- Blender/Three.js, HyperFrames/Remotion và Whisper được trình bày nguyên tắc và vị trí trong quy trình. Muốn dùng sâu cần cài đặt riêng theo tài liệu chính thức của từng công cụ; repo ghi rõ công cụ nào đã kiểm chứng tại chỗ và công cụ nào chưa.
- Chỉ tải nội dung khi được phép tải, chỉ dùng nhạc, hình, tiếng và font có quyền dùng. Chi tiết ở bài 04 và `tools.md`.

## Cấu trúc repo

```text
docs/          10 bài học theo quy trình xưởng phim
templates/     brief, kịch bản, shot-list và checklist QA dùng ngay
code/          script hậu kỳ FFmpeg, validator SRT, script tạo khung dự án
examples/      mini-film: ví dụ trọn vòng từ kịch bản tới file xuất
exercises.md   bài tập từng chặng kèm tiêu chí đạt
tools.md       ma trận công cụ theo khâu, máy yếu hay cần GPU/API
LICENSE        giấy phép MIT cho toàn bộ repo
assets/          ảnh bìa dùng ở đầu README và khi chia sẻ repo
```

## Chia sẻ repo này

Repo được viết để người khác học được mà không cần gặp tác giả: cứ gửi link repo cho người đang tập làm video, chỉ họ tới mục "Chạy ví dụ đầu tiên trong vài phút" là chạy được bài đầu. Nếu repo giúp ích, hãy star để đánh dấu đã học và fork khi muốn sửa thành phiên bản của riêng mình.

Một câu giới thiệu copy được:

> Repo tiếng Việt dạy dựng video như một xưởng phim nhỏ: brief, kịch bản, storyboard, dựng cảnh bằng code, tiếng, phụ đề, xuất bản và QA đo được bằng FFmpeg/Python nhẹ, không cần GPU cho phần lõi.

Hãy chia sẻ ở nơi được phép giới thiệu repo học tập và chỉ chia sẻ khi bạn thật sự thấy repo hữu ích; đừng đăng lặp nhiều nơi cùng một nội dung. Người học có kết quả thật từ bài tập mới là cách repo lan truyền bền nhất.

## Giấy phép

MIT — xem file `LICENSE`. Nội dung bài viết trong repo là chữ viết gốc phục vụ mục đích giảng dạy; các đường dẫn tới tài liệu chính thức của công cụ chỉ để học viên tra cứu thêm.
