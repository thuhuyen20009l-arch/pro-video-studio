# AGENTS.md

Entry point for AI coding agents (Codex, Claude Code, and similar tools).
When asked to make or edit a video with this repository, follow this file.

## Goal

Make video the way a small professional film studio works, with measurable QA:

brief -> script -> storyboard/shot list -> pre-production -> build scenes ->
timeline -> audio/loudness -> subtitles -> verified export -> QA -> publish

## Read in this order

1. `README.md`
2. `docs/01-brief-and-reference-samples.md` through
   `docs/10-qa-and-learning-from-metrics.md`, in order
3. `templates/brief.md`, `templates/script.md`,
   `templates/shot-list.csv`, `templates/qa-checklist.md`
4. `examples/mini-film/` (`README.md`, `script.md`, `storyboard.md`,
   `shot-list.csv`, `subtitles.srt`, `EVIDENCE.md`, `sample.mp4`,
   `make_test_clip.sh`)
5. Only as needed: `tools.md` (optional tools), `exercises.md` (drills),
   `CONTRIBUTING.md` (repo edits), `CHANGELOG.md` (history)

## What the agent does instead of the human

- Fills the brief, script, and shot list from `templates/` — no edit starts
  before the brief is settled.
- Builds scenes and assembles the timeline with FFmpeg + Python
  (`code/new_project.sh`, `code/postprocess.sh`).
- Validates subtitles with `code/validate_srt.py`: one layer only, correct
  timestamps, no overlaps, checked against the script.
- Measures loudness (short-video target: -14 LUFS), fps, resolution, and
  codec with `ffprobe` before publishing. Never guess these values.
- Runs the three-frame QA pass (start / middle / end), fixes one variable
  at a time, and re-checks.

## Verify — the only command

```bash
bash scripts/run_tests.sh
```

1. Subtitle-validator unit tests (`code/test_validate_srt.py`)
2. `bash -n` syntax check on every shell script
3. Validator on `examples/mini-film/subtitles.srt`
4. `ffprobe` on `examples/mini-film/sample.mp4` (h264, 720x1280)

All four steps must pass before any change is reported as done.

## Hard rules

- English only in tracked text. Do not add Vietnamese.
- Never invent credentials, awards, user counts, metrics, or results that
  were not actually run. Separate what is tested here (the FFmpeg/Python
  core: validator, loudness, export, QA on the sample clip) from what is
  taught at principle level only (Blender, Three.js, HyperFrames, Remotion,
  Whisper, yt-dlp, and AI video generators that need a GPU or a paid API).
  Never claim a principle-only tool ran when it did not.
- The sample clip is a self-generated test clip for post-production and QA.
  Do not present it as a finished sample film.
- No emails, phone numbers, private file paths, or secrets in tracked
  files. Check `git status` and `git diff` before every commit.
- After any change: run the tests above and inspect the relevant frames
  or clip yourself before saying it is done. Report the exact result
  (pass/fail, counts, blocker) instead of a general claim.

## Deliverable for a video task

Brief, script, shot list, storyboard notes, build commands, validated
subtitles, measured loudness, `ffprobe`-verified export parameters, and
the three QA frames with a pass / not-yet verdict per measurable criterion.
