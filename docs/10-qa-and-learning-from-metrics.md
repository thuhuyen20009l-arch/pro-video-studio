# Lesson 10 — QA: review frames yourself, fix faults, learn from real metrics

## Objective

Review the start/middle/end frames yourself, fix faults at the root, and learn from real post-publish metrics instead of feelings.

## Measurable output

- A completed QA checklist with no empty items, plus evidence (ffprobe, frames, validator, loudness).

## Tools

- `templates/qa-checklist.md` in this repository.
- FFmpeg to extract frames; `ffprobe` and the validator from Lessons 07–09.

## Pass criteria

- Every fault found has been fixed and re-checked; a video counts as finished only with complete evidence as below.

## Common mistakes

- Skipping QA because the command reported no error (no error does not mean the picture is right).
- Patching over a fault instead of fixing it at the root.
- Changing many variables at once after publishing, so nobody knows which one worked.

## QA is a mandatory stage, not a formality at the end

Most visible video faults (overflowing text, an object blocking the subject, doubled subtitles, a frozen scene) only appear when frames are reviewed. Good QA takes minutes; skipping QA costs a remake.

## The standard QA loop

1. **View the start / middle / end frames** of every important scene (extracted with FFmpeg, for example at 0.5s, the clip middle, and the clip end):

   ```bash
   ffmpeg -ss 0.5 -i video.mp4 -frames:v 1 frame-start.png
   ffmpeg -ss 3   -i video.mp4 -frames:v 1 frame-middle.png
   ffmpeg -ss 5.5 -i video.mp4 -frames:v 1 frame-end.png
   ```

2. **Check against the checklist** `templates/qa-checklist.md`: frame unobstructed, text not overflowing or cut, exactly one subtitle layer, subtitles appear as the speech sounds, audio not clipping, duration matching the brief.
3. **Listen again** on a phone speaker when possible: voice clear, music not covering the voice.
4. **Fix at the root** (fix the scene/script/export parameters), re-run the related stage, and review frames again. Never patch over a fault.
5. **Log** ffprobe results, re-measured loudness, and subtitle validator output into the project's QA folder.

## Learning from real metrics after publishing

After publishing, real metrics (views, average watch time, where viewers drop off, repeated comments) beat any feeling. The systematic way to learn:

- Record a prediction before publishing: which part holds viewers, which part is weak.
- After publishing, compare: did the drop-off point match the predicted weak part? Do comments point at the same fault (audio, subtitles, pacing)?
- Fix only one clear variable for the next video, then compare against the previous one. Changing many things at once means not knowing what worked.
- A repeated technical fault (for example mistimed subtitles) must become a permanent item in every later video's QA checklist, not a one-time fix.

## When a video counts as "finished"

A video passes when the evidence is complete: an exported file meeting ffprobe-measured parameters, frames reviewed by you and passing the checklist, subtitles passing the validator, re-measured loudness up to target. Missing any one of those, the honest report is "that part is not yet verified" — keep working until the evidence is complete.

## End-of-lesson exercise

Run the full QA loop for your video and complete the checklist with evidence attached. You pass when no item is left empty and every fault found has been fixed and re-checked.

---

## Next lesson

- Previous: [Lesson 09 — Color and export: fps, resolution, codec](09-color-and-export.md)
- Next: see the [mini-film example evidence](../examples/mini-film/EVIDENCE.md) and the table of contents in the [README](../README.md) to run the full loop once more.
- Related: [Stage-by-stage exercises](../exercises.md) · [Tool matrix](../tools.md)
