# Mini-film example — run the full loop in a few minutes

This example generates all image and sound with FFmpeg `lavfi`. No downloads, no GPU, no API keys.

## Steps

```bash
# at the repository root
bash examples/mini-film/make_test_clip.sh
python3 code/validate_srt.py examples/mini-film/subtitles.srt
bash code/postprocess.sh \
  examples/mini-film/out/clip_raw.mp4 \
  examples/mini-film/out/clip_final.mp4 \
  examples/mini-film/subtitles.srt

mkdir -p examples/mini-film/out/qa
for t in 0.5 3 5.5; do
  ffmpeg -y -ss $t -i examples/mini-film/out/clip_final.mp4 -frames:v 1 examples/mini-film/out/qa/frame_$t.png
done
```

Open the three extracted frames: the orange box must sit in three different positions (left, center, right), the title and timecode must not overflow or get cut. That is the studio's first QA loop, shrunk into 6 seconds.

## Verified results when the repository was created

- `sample.mp4` in this folder is the finished example file (720x1280 picture, 30 fps, about 6 seconds, with an AAC audio stream and a mov_text subtitle stream, under 2 MB).
- Loudness re-measured after loudnorm normalization sits around the −14 LUFS target (checked with `volumedetect` and the loudnorm metadata printed by `code/postprocess.sh`).
- The sample subtitles pass `code/validate_srt.py` with exit code 0, and extracting them back from the final file keeps the same three English lines.

Exact numbers depend on the FFmpeg version on your machine; re-run and read your own log instead of trusting the numbers in this document.

## A real lesson from the first run

The first attempt used `drawbox` with the expression `x='80+55*t'`, and the orange box **did not appear** in the extracted frames. After reviewing the frames, the example was fixed to use `overlay` with the same position expression, and the box now moves at the right timestamps. This is exactly why Lesson 10 requires reviewing frames yourself: a command that runs without error does not mean the picture is right.
