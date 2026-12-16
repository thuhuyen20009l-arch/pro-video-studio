# Lesson 09 — Color and export: fps, resolution, codec

## Objective

Settle fps, resolution, and codec per the brief, then verify the exported file with ffprobe instead of trusting its filename.

## Measurable output

- An exported file meeting the brief's parameters, with an ffprobe report.

## Tools

- FFmpeg for export; `ffprobe` for verification.
- `code/postprocess.sh` for the normalization and subtitle-muxing loop.

## Pass criteria

- ffprobe numbers match the brief: vertical/horizontal orientation, fps, codec, and duration.

## Common mistakes

- Exporting the wrong orientation versus the brief.
- Believing the file is right because it is named right, without running ffprobe.
- Over-applying effects/color until the picture breaks or the rhythm drifts.

## Settle export parameters before editing

Export parameters belong in the brief from the start (see Lesson 01). Exporting with wrong parameters costs a redo, especially when a platform requires a fixed aspect ratio.

## Resolution by viewing direction

- **Vertical (phone):** 720×1280 for a light file, 1080×1920 for a sharper one when the machine can manage it.
- **Horizontal:** 1280×720 or 1920×1080.
- Keep the exact aspect ratio; never stretch the picture to fit the frame.

## fps: frames per second

- 24/25/30 fps: film and natural speech video.
- 60 fps: fast motion (games, sports) that needs visibly smoother playback.
- Key point: the exported file's fps must meet the target, measured with ffprobe. **Do not confuse a preview/virtual machine's fps with the file's true fps:** a choppy preview on a weak machine does not mean the exported file is choppy, and conversely a 60 fps file watched on a 30 Hz screen is still 60 fps in the file. Only ffprobe answers this question.

## Codec and file size

- Common publishing standard: H.264 video in an MP4 container, AAC audio.
- Balance size and sharpness: start from stable quality (for example CRF around 18–26 depending on needed sharpness), a medium-slow preset (medium/veryfast on a weak machine), then measure the real file size. The example clip in this repository stays under 2 MB for 6 seconds at 720×1280.
- Never claim one parameter set is "right for every platform": check the current requirements of where you will publish, then verify with ffprobe.

## Color, at a sufficient level

- Make sure the subject is lit enough and separates from the background; avoid pictures too dark to read on a phone.
- Avoid heavy color grading that makes skin strange or text blurry. Keep one consistent style across the whole video instead of a different look per scene.

## Verification with ffprobe

After exporting, always run:

```bash
ffprobe -hide_banner -i your-file.mp4
```

Compare: resolution, fps (`r_frame_rate`/`avg_frame_rate`), duration, presence of the wanted video/audio/subtitle streams, and the correct codec. Record the result in the project's QA log.

## End-of-lesson exercise

Export your video at the brief's parameters, run ffprobe, and copy the result into QA. You pass when every measured parameter matches the brief; if it does not, fix the export step and measure again — never edit the numbers in the report.

---

## Next lesson

- Previous: [Lesson 08 — Subtitles: from speech recognition to a single layer](08-subtitles.md)
- Next: [Lesson 10 — QA: review frames yourself, fix faults, learn from real metrics](10-qa-and-learning-from-metrics.md)
- Related: [Stage-by-stage exercises](../exercises.md) · [Tool matrix](../tools.md)
