# Tool matrix by stage

| Stage | Tool | Runs lightly on a weak machine? | Needs external GPU/API? | Verification note |
|---|---|---|---|---|
| Core post-production: assembly, loudness, subtitles, export | FFmpeg | Yes | No | Verified in this repository with the `examples/mini-film` example and the `code/postprocess.sh` script |
| SRT subtitle checking | Pure Python 3 (validator in `code/`) | Yes | No | Verified with `code/test_validate_srt.py` |
| Project folder skeleton | Bash + templates | Yes | No | The `code/new_project.sh` script works out of the box |
| 3D scenes, objects, virtual camera | Blender, Three.js | Depends on level | Not mandatory; heavy rendering needs a strong machine/GPU | This repository presents scene-building principles in Lesson 05; deep installation and rendering depend on your machine and are not part of the verified core |
| Code-built timelines | HyperFrames, Remotion | Depends on the project | Not mandatory | This repository presents principles in Lesson 06 so they also apply with conventional editing software; install per each tool's official documentation |
| Automatic subtitles from speech | Whisper | Small models run on CPU; large models need a strong machine | Not mandatory (can run locally) | Lesson 08 teaches the Whisper-then-script-check process; no subtitle draft is trusted by default |
| Downloading content for analysis | yt-dlp | Yes | No | Only for content you are allowed to download; downloading a public sample grants no commercial reuse rights |
| Heavy AI video generators | AI motion/character generation models | No, except very light ones | Usually need a separate GPU or paid API | Optional at an advanced stage; not a prerequisite of this repository's workflow |

## How to read this table

- The "verified in this repository" column only asserts what was actually run here: FFmpeg post-production, the Python validator, and the mini-film example.
- For Blender/Three.js, HyperFrames/Remotion, and Whisper, this repository teaches their place in the workflow and how to verify their output; results on your machine depend on your installation and hardware.
- No tool in the table makes a video "good" by itself. Quality comes from the workflow: a correct brief, scenes with real motion, measurable audio, a single subtitle layer, and a frame-review QA loop before delivery.
