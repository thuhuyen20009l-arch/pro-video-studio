# Stage-by-stage exercises

Each stage has a concrete deliverable and measurable pass criteria. If a stage does not pass, redo that stage — do not jump ahead.

## Stage 0 — Understand the workflow

- Deliverable: retell all 7 stages (brief → script → storyboard → pre-production → build → audio/subtitle post-production → export/QA) in your own words.
- Pass when: you tell them in the right order and can say why checking comes before delivery.

## Stage 1 — One-page brief

- Deliverable: complete `templates/brief.md` for one real video of yours.
- Pass when: it contains the target audience, one main message, vertical/horizontal format, target duration, and one legally analyzed reference sample (see Lesson 01).

## Stage 2 — Script readable within the target time

- Deliverable: a script per `templates/script.md`, read aloud and timed.
- Pass when: real reading time misses the target duration by no more than 15%; no sentence forces an unnatural mid-sentence breath hold.

## Stage 3 — Storyboard and shot list

- Deliverable: a shot-list table per `templates/shot-list.csv`, one row per scene.
- Pass when: another person reading the table can rebuild the video without asking more; every scene states its image/sound source clearly.

## Stage 4 — Build a test clip with real motion

- Deliverable: a 5–10 second clip with a moving object or moving camera — run `examples/mini-film/make_test_clip.sh`, then make your own version.
- Pass when: 3 extracted frames (start/middle/end) all show different motion; no frame loses the focal point behind an object; text sits neatly inside the frame.

## Stage 5 — Measurable audio post-production

- Deliverable: a file processed through `code/postprocess.sh`.
- Pass when: the re-measure report states mean/max volume clearly; no clipping (max volume below 0 dB, ideally around −1 dB or lower); by ear, the voice is clearer than the background music.

## Stage 6 — Subtitles at the right timestamps, one layer

- Deliverable: an `.srt` file passing `code/validate_srt.py` (exit code 0).
- Pass when: the validator is green; opening the video shows exactly one subtitle layer; a manual proofread misses no sentence.

## Stage 7 — Export with evidence

- Deliverable: the final file plus ffprobe results (resolution, fps, duration, presence of video and audio streams).
- Pass when: measured numbers match the targets recorded in the brief from Lesson 01.

## Stage 8 — QA and takeaways

- Deliverable: the `templates/qa-checklist.md` checklist completed for your video.
- Pass when: every line is marked pass/fail with a note; faults found are fixed and re-checked, with no line left as "not checked".

## Five classic faults to avoid

1. **A still photo pretending to be video.** One frozen image held for five seconds is not a film scene. A real scene needs motion: a moving subject, a moving camera, or at least a deliberate visual rhythm. Verify by extracting 3 spaced frames — identical frames mean failure.
2. **Narration too slow.** Copy slower than natural speech makes viewers leave. Test-read and time it at Stage 2; if there is spare time, cut words instead of dragging the pace.
3. **Doubled subtitle layers.** Usually from both hard-burning subtitles into the picture and adding a soft subtitle layer. Keep exactly one layer: burned into the export, or a separate subtitle file — check by viewing a frame with dialogue.
4. **Subject blocked by an object.** A tree, sign, or decoration sitting between camera and subject is a framing fault, not "rich detail". Review frames at every timestamp before delivery.
5. **Confusing a virtual machine's fps with a real phone's fps.** Numbers measured on a weak software-render machine do not represent the viewer's machine. Only claim the exported file's fps from ffprobe, and verify real playback fps on a real device.
