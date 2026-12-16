# Lesson 08 — Subtitles: from speech recognition to a single layer

## Objective

Produce subtitles at the right timestamps, in exactly one layer, that can be checked against the script.

## Measurable output

- An SRT subtitle file that passes this repository's validator.
- An exported video carrying exactly one subtitle layer.

## Tools

- `python3 code/validate_srt.py <file.srt>` in this repository.
- The sample file `examples/mini-film/subtitles.srt` for comparison.

## Pass criteria

- The validator exits with code 0; watching the video, subtitles appear exactly as the speech sounds, with no double layer.

## Common mistakes

- Subtitles merged twice, so text lands on text.
- Timestamps drifting from the script because nobody compared them.
- Lines too long or cues too long for the viewer to read in time.

## Good subtitles take a video further

Many viewers watch muted. Subtitles at the right timestamps with the right words let viewers follow along without sound.

## The mandatory two-step process

1. **Automatic recognition:** use Whisper (a light model on a weak machine) or an equivalent recognizer to draft timed subtitles from the video's speech. This draft usually contains errors, especially with accented speech and proper names.
2. **Check against the script:** open the settled script and correct the draft sentence by sentence. This step cannot be skipped: machines mishear proper names, accents, and homophones. Only after correction does it count as usable subtitles.

If the script already exists and the narration reads it correctly, subtitles can be created directly from the script and then timed to the voice — you still have to listen back to align the timing.

## SRT format

Each cue consists of: a sequence number, one timing line `HH:MM:SS,mmm --> HH:MM:SS,mmm`, and one or two lines of text. This repository's `code/validate_srt.py` checks automatically:

- Sequence numbers are continuous and in order.
- Times are valid; start precedes end within a cue.
- A later cue never starts before the earlier cue ends (no time overlap).
- No cue is empty of text.
- Warnings when a text line is too long or a cue runs too long.

Run: `python3 code/validate_srt.py path-to-subtitles.srt` (add `--strict` to turn warnings into errors). Exit code 0 means pass; 1 means errors remain; 2 means a usage error or missing file.

## Exactly one subtitle layer

The classic fault: subtitles already "burned" into the picture at the edit step, then an SRT layer added again at export. The result is two text layers on top of each other, blurred and mistimed.

Rule: choose **one** method only — burned into the picture **or** a separate subtitle stream. For platforms that support separate subtitles, prefer the separate stream so viewers can toggle them. Verify by viewing a subtitled frame: exactly one text layer is visible.

## End-of-lesson exercise

Create subtitles for your video from automatic recognition, check and correct them against the script, run the validator until it exits 0, and mux them into a test video. You pass when: the validator passes, any spoken sentence appears on screen exactly as it sounds, and only one text layer shows in every frame.

---

## Next lesson

- Previous: [Lesson 07 — Audio: natural voice, background music, loudness normalization](07-audio.md)
- Next: [Lesson 09 — Color and export: fps, resolution, codec](09-color-and-export.md)
- Related: [Stage-by-stage exercises](../exercises.md) · [Tool matrix](../tools.md)
