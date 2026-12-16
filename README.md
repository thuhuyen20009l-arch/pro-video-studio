# Make video like a professional film studio

[![10 lessons](https://img.shields.io/badge/10_lessons-FFmpeg_%2B_Python-2563eb)](docs/01-brief-and-reference-samples.md) [![No GPU needed](https://img.shields.io/badge/GPU-no_need-16a34a)](#what-you-need-to-start) [![MIT License](https://img.shields.io/github/license/thuhuyen20009l-arch/pro-video-studio)](#license)
[![CI](https://github.com/thuhuyen20009l-arch/pro-video-studio/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/thuhuyen20009l-arch/pro-video-studio/actions/workflows/ci.yml)

![Repository cover: three frames of the vertical sample clip over time](assets/cover.jpg)

The sample clip in this repository (`examples/mini-film/sample.mp4`) is a self-generated test clip for learning post-production and QA. The orange box moving left, center, then right is deliberate motion for checking framing and timing — it is not a finished sample film.

## Watch the 30-second demo

[Watch the 30-second demo (MP4)](assets/demo-pro-video-studio-30s.mp4) · [Demo subtitles (SRT)](assets/demo-pro-video-studio-30s.srt)

This 30-second vertical demo is a process overview built from this repository's own self-generated test clip. It shows the studio workflow in order — brief and script, storyboard, timeline, subtitles, and QA — so you can see what the 10 lessons produce before you start. It is an honest workflow overview, not a finished sample film.

## For AI coding agents (Codex, Claude Code, and others)

If you are a coding agent, start with [AGENTS.md](AGENTS.md). It gives the read order (README, then `docs/01`–`10`, then `templates/`, then `examples/mini-film`), the single verification command (`bash scripts/run_tests.sh`), and the hard rules for this repository — so an agent can carry out the full brief-to-publish workflow without step-by-step human instructions.

This repository teaches how to make a video from start to finish the way a small film studio works: a clear brief, a script, a storyboard and shot list, scene building, timeline assembly, audio processing, subtitles, publishing, and a self-review quality-assurance (QA) pass before delivery.

Every lesson comes with measurable pass/fail criteria. This repository does not promise to turn a beginner into a director in one sitting, and it does not promise that every AI tool runs on a weak machine. The core uses lightweight FFmpeg and Python — no GPU required.

## What you will be able to do

- Write a brief, script, storyboard, and shot list for a real video — without starting the edit before the requirements are settled.
- Build scenes with real motion, assemble a seamless timeline, and explain why a scene counts as "pass" or "not yet" using measurable criteria.
- Normalize loudness to a measured level (the repository uses a −14 LUFS target for short videos), time subtitles correctly with an automatic validator, and export files whose parameters are verified with `ffprobe`.
- Run a three-frame QA pass (start/middle/end) before publishing, and read post-publish metrics to fix one variable at a time for the next video.

**Core study time:** reading the 10 lessons takes about 1–2 hours (the lessons total about 5,200 words, excluding exercises); doing the exercises and running the real example takes a few more short sessions. This is an estimate based on lesson volume — real pace depends on the reader. The minimum tools are FFmpeg and Python 3; no GPU is needed (see "What you need to start" below).

## Who this is for

- Beginners who want to make vertical short videos for social media or horizontal videos for YouTube.
- Creators who can already do a basic edit but whose videos keep hitting the same faults: still frames that look like photos, slow or distorted narration, doubled subtitle layers, text overflowing the frame, subjects blocked by objects.
- People who want to build video with code (FFmpeg, code-based timelines) instead of only dragging clips by hand.

## What you need to start

The core of this repository only needs:

- A computer with a few hundred MB of free space for test clips.
- [FFmpeg](https://ffmpeg.org/download.html) — the core tool for post-production, loudness normalization, subtitle muxing, and export. Lightweight, no GPU needed.
- Python 3 — used by the subtitle validator in `code/`. No external libraries required.

Optional tools such as Blender, Three.js, HyperFrames, Remotion, and Whisper appear in the lessons and in `tools.md`. They are not prerequisites: learn the core first, then add tools once the workflow makes sense.

## Learning roadmap, in order

| Lesson | Topic | What you will be able to do |
|---|---|---|
| [01](docs/01-brief-and-reference-samples.md) | Brief and reference samples | Write a one-page brief and analyze a reference legally, without copying it |
| [02](docs/02-script.md) | Script | Write narration at a natural speaking pace and estimate duration |
| [03](docs/03-storyboard-shot-list.md) | Storyboard and shot list | Draw every scene and know how each one will be built |
| [04](docs/04-pre-production-assets-and-rights.md) | Pre-production: assets and rights | Gather image, sound, music, and fonts, and know the usage rights of each |
| [05](docs/05-building-scenes-with-code.md) | Building scenes with code | Place camera, light, and motion with a prepare-to-target rhythm; keep the frame unobstructed |
| [06](docs/06-timeline-editing.md) | Timeline editing | Assemble scenes, text, and sound into one ordered timeline |
| [07](docs/07-audio.md) | Audio | Natural narration, background music below the voice, measurable loudness, no clipping |
| [08](docs/08-subtitles.md) | Subtitles | Subtitles at the right timestamps, exactly one layer, checked against the script |
| [09](docs/09-color-and-export.md) | Color and export | Choose the right fps, vertical/horizontal resolution, and codec; verify with ffprobe |
| [10](docs/10-qa-and-learning-from-metrics.md) | QA and learning from metrics | Review the first/middle/last frames yourself, fix faults, learn from the previous publish |

Read the lessons in order 01 → 10. Each lesson lives in `docs/`. Exercises with pass criteria are in `exercises.md`.

The overall workflow of this repository (each arrow is a stage that must produce its output before the next stage starts):

```mermaid
flowchart LR
    A["01 Brief"] --> B["02 Script"]
    B --> C["03 Storyboard + shot list"]
    C --> D["04 Pre-production: assets + rights"]
    D --> E["05 Build scenes with code"]
    E --> F["06 Timeline"]
    F --> G["07 Audio: loudnorm"]
    G --> H["08 Subtitles: one layer, right timestamps"]
    H --> I["09 Export + ffprobe"]
    I --> J["10 QA: three frames"]
    J -->|"pass"| K["Publish video"]
    J -->|"not yet"| E
```

## Run the first example in a few minutes

The `examples/mini-film/` example generates a 720×1280 vertical test clip, 6 seconds long, from fully legal sources (image and sound are both machine-generated), then runs the full post-production loop:

```bash
# 1. Create the self-generated test clip
bash examples/mini-film/make_test_clip.sh

# 2. Check the sample subtitle file
python3 code/validate_srt.py examples/mini-film/subtitles.srt

# 3. Normalize loudness + mux subtitles + print the ffprobe report
bash code/postprocess.sh \
  examples/mini-film/out/clip_raw.mp4 \
  examples/mini-film/out/clip_final.mp4 \
  examples/mini-film/subtitles.srt

# 4. Extract frames to review at three timestamps
mkdir -p examples/mini-film/out/qa
for t in 0.5 3 5.5; do
  ffmpeg -y -ss $t -i examples/mini-film/out/clip_final.mp4 -frames:v 1 examples/mini-film/out/qa/frame_$t.png
done
```

Open the three extracted images and answer honestly: does any text overflow the frame? Is there exactly one subtitle layer? Is the subject ever blocked? Only when all three answers are correct does the first lesson count as passed.

To create the folder skeleton for a new film project:

```bash
bash code/new_project.sh my-project
```

## How to know a lesson is finished

- You can produce that lesson's deliverable without looking at a sample solution.
- You can measure it with numbers or with frames you have actually inspected: duration, fps, resolution, loudness, subtitle timestamps, extracted frames.
- You can say which parts you have not yet verified on your own machine. This is the most important habit of a film studio: never report "done" without evidence.

## Honest limits

- The FFmpeg/Python core in this repository runs lightly on weak machines, with no GPU. The packaged examples were run and checked with ffprobe and the subtitle validator when the repository was created.
- Heavy AI video generators (large models that create human-like motion) usually need a separate GPU or a paid API. This repository teaches the workflow for putting them in the right place when that capacity exists; it does not replace that hardware.
- Blender/Three.js, HyperFrames/Remotion, and Whisper are presented at principle/workflow level, with their place in the process. Using them deeply requires separate installation per each tool's official documentation; the repository states clearly which tools were verified locally and which were not.
- Only download content you are allowed to download, and only use music, images, sound, and fonts you have the rights to use. Details are in Lesson 04 and `tools.md`.

## Repository structure

```text
docs/          10 lessons following the film-studio workflow
templates/     brief, script, shot list, and QA checklist, ready to use
code/          FFmpeg post-production script, SRT validator, project-skeleton script
examples/      mini-film: a full-loop example from script to exported file
exercises.md   stage-by-stage exercises with pass criteria
tools.md       tool matrix by stage: light machine vs GPU/API needs
LICENSE        MIT license for the whole repository
assets/        cover image used at the top of the README and when sharing
scripts/       run_tests.sh — one command runs every lightweight check
.github/       CI, issue templates, and pull request template
CONTRIBUTING.md  how to contribute and run the checks
CHANGELOG.md   change history by release
```

## Sharing this repository

This repository is written so that someone can learn from it without meeting the author: send the repository link to anyone learning to make video, and point them to "Run the first example in a few minutes" — they can run the first lesson right away. If it helps, star it to mark that you studied it, and fork it when you want to adapt your own version.

A copyable one-liner:

> Pro Video Studio is a free step-by-step course for making video like a small film studio: brief, script, storyboard, building scenes with code, audio, subtitles, export, and measurable QA with lightweight FFmpeg + Python — no GPU needed for the core.

Share it only where learning repositories may be recommended, and only if you genuinely found it useful; do not repost the same content in many places. Learners producing real results from the exercises are the most durable way this repository spreads.

## License

Verified evidence for the first example is in [`examples/mini-film/EVIDENCE.md`](examples/mini-film/EVIDENCE.md). To contribute or report a bug, see [`CONTRIBUTING.md`](CONTRIBUTING.md).

MIT — see the `LICENSE` file. The written content in this repository is original teaching material; links to each tool's official documentation are for learners to look up further.
