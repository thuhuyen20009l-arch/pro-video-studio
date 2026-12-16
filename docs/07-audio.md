# Lesson 07 — Audio: natural voice, background music, loudness normalization

## Objective

Make narration sound natural, keep background music below the voice, and normalize loudness to a measured level instead of guessing by ear.

## Measurable output

- An audio track normalized with loudnorm and re-measurable with numbers.

## Tools

- FFmpeg (`loudnorm`, `volumedetect`) and `code/postprocess.sh` in this repository.

## Pass criteria

- Re-measured numbers reach the target settled in the brief (this repository uses a −14 LUFS target for short videos), with no clipping.

## Common mistakes

- Guessing loudness by ear, then raising gain until the sound clips.
- Background music louder than the narration.
- Voice stretched slow or sped up unnaturally to fit the duration.

## Natural narration speed

Narration that is too slow drags; too fast tires the listener. The simplest, most reliable check: **read the script aloud** and time it.

- Read the whole script at a natural pace, as if telling it to one listener.
- Measure the time. If it misses the target duration by more than about 15%, fix the script (cut or add sentences) instead of forcing playback speed.
- If you must speed up already-recorded voice, do it slightly and listen again; heavy speeding distorts the voice and sounds unnatural. Test-listen on a phone speaker before finalizing.

## Sound layers

1. **Voice (most important):** must be clear on a small phone speaker.
2. **Background music:** clearly below the voice, with no lyrics competing with it. Duck the music where the voice carries important lines.
3. **Effects:** only when they serve the scene; avoid stacking many effects at once.

## Loudness normalization (loudnorm)

Platforms and headphones handle loudness differently. Normalizing to one common level keeps sound neither too quiet nor clipped.

This repository uses the ready-made post-production step in `code/postprocess.sh`:

- Measure and bring average loudness to about **−14 LUFS**, with peaks no higher than **−1.5 dBTP** (I=-14, TP=-1.5, LRA=11). This is a common level for social-media video; when a specific platform's level is required, check that platform's current requirement at publish time.
- After processing, **re-measure** with `volumedetect` and loudnorm metadata to confirm — do not trust the feeling.
- If the file has no audio stream, the script stops and says so clearly — no guessing.

## Preventing clipping

- Clipping appears when peaks exceed the ceiling. Keep peaks below 0 dB, ideally with about 1–1.5 dB of headroom.
- If loud voice sounds harsh, lower the gain at the mixing step instead of pushing a compressor hard.

## End-of-lesson exercise

Record or test-read the voice for your video, time it against the script, mix background music below the voice, run `code/postprocess.sh`, and read the re-measure log. You pass when: reading duration matches the target within the chosen tolerance, re-measured loudness is near the target, and there is no clipping when listened to on a phone speaker.

---

## Next lesson

- Previous: [Lesson 06 — Timeline editing](06-timeline-editing.md)
- Next: [Lesson 08 — Subtitles: from speech recognition to a single layer](08-subtitles.md)
- Related: [Stage-by-stage exercises](../exercises.md) · [Tool matrix](../tools.md)
