# Verified evidence for the mini-film example

This page separates two kinds of content in the repository: **what was actually run and measured** in this example, and **what is taught at principle level** for learners to do next. The numbers below were re-measured from `sample.mp4` in this folder with the commands listed; your machine may differ slightly depending on FFmpeg version.

## Verified (actually run on the repository's sample file)

### File parameters — `ffprobe`

Command: `ffprobe -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,duration -show_entries stream_tags=language -show_entries format=duration,size examples/mini-film/sample.mp4`

| Item | Measured result |
|---|---|
| Video | H.264, 720x1280, 30 fps, 6.000 seconds |
| Audio | AAC, 6.014 seconds |
| Subtitles | mov_text, one subtitle stream, language tag `eng` |
| File size | 159,400 bytes |

### Loudness — loudnorm and volumedetect

Loudnorm measure command: `ffmpeg -i examples/mini-film/sample.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null -`

- `input_i`: **-13.96 LUFS** (this repository's target for short video is -14 LUFS)
- `input_tp`: **-4.87 dB** (true peak, never reaches 0 dB, so no clipping)
- `volumedetect`: mean_volume -13.3 dB, max_volume -4.9 dB

### Subtitles — validator

Command: `python3 code/validate_srt.py examples/mini-film/subtitles.srt`

- Result: **PASS - 3 cues, 0 warnings**, exit code 0.
- Extracting the subtitle stream back out of `sample.mp4` returns the same three English lines.
- Full automatic validator suite: 12/12 pass (`python3 code/test_validate_srt.py`), including edge cases for minutes/seconds above 59, three-digit hours, a missing time arrow, and end time equal to start time.

### Picture — three QA frames reviewed by eye

Three frames extracted from `sample.mp4` at 0.5s / 3s / 5.5s, combined in [`qa_contact_sheet.jpg`](qa_contact_sheet.jpg):

![Three-frame QA contact sheet: orange box at left (0.5 seconds), center (3 seconds), then right (5.5 seconds); MINI FILM STUDIO title and timecode uncut](qa_contact_sheet.jpg)

Reviewed directly against the image: the box sits at **left, then center, then right** over time (deliberate motion for checking framing and timing — this is a self-generated QA test clip, not a finished sample film); the "MINI FILM STUDIO" title and the timecode do not overflow or get cut.

### Re-running everything

```bash
bash scripts/run_tests.sh
```

This command runs the validator tests, syntax-checks every shell script, validates the sample subtitles, and ffprobes `sample.mp4`. GitHub Actions (CI) runs exactly this command on every push/pull request.

## Principle level only (not deeply run in this repository)

The tools below are taught for their place in the workflow and their usage principles in `docs/` and `tools.md`. This repository does **not** claim to have run them deeply on this weak machine:

- Blender, Three.js — 3D scene/motion building (Lesson 05 presents camera, light, and motion principles).
- HyperFrames, Remotion — code-built video at framework level.
- Whisper — speech-to-subtitle recognition; the sample `.srt` in this example is hand-written for deterministic testing, not Whisper output.
- yt-dlp and heavy AI video generators — separate installation required; heavy generators usually need the learner's own GPU or paid API.

To use any of these deeply, install it per its official documentation, run your own evidence, and only then call it "verified" on your machine.
