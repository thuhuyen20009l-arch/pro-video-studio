# Changelog

All notable changes to this repository are recorded here, following [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and releases follow [Semantic Versioning](https://semver.org/) at release level.

## [Unreleased]

## [0.2.0] - 2026-12-16

### Added

- Professional-standard structure for all 10 lessons in `docs/`: Objective — Measurable output — Tools — Pass criteria — Common mistakes — Next lesson, with cross-links between lessons (the lessons were previously unlinked orphans).
- README first screen with measurable learning outcomes, core study time, minimum tools, a linked table of contents to all 10 lessons, a Mermaid workflow diagram, and a CI status badge.
- Repository infrastructure: `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, issue templates (bug report, lesson question), and a pull request template.
- `scripts/run_tests.sh`: one command runs every lightweight check; GitHub Actions (`.github/workflows/ci.yml`) runs it on every push/PR.
- `examples/mini-film/EVIDENCE.md` with a three-frame QA contact sheet: verified parts separated from principle-only material.
- Extra validator tests for edge cases: minutes/seconds above 59, three-digit hours, missing time arrow, end time equal to start time.
- Full English conversion: every reader-facing file (README, all 10 lessons, templates, exercises, tool matrix, example, scripts, and governance files) is now in English, with the sample subtitles and burned-in sample-clip text in English.

### Fixed

- The subtitle validator now errors when minutes/seconds exceed 59 (previously the two-digit regex accepted 60–99 and computed wrong timestamps). Behavior is pinned by tests.

### Verified

- `bash scripts/run_tests.sh` passes in full: 12/12 validator tests, syntax of every shell script, validator on the sample subtitles, ffprobe on the 720×1280 sample clip.

## [0.1.0] - 2026-12-16

### Added

- First release: 10 lessons following the film-studio workflow (`docs/01`–`10`), brief/script/shot-list/QA-checklist templates (`templates/`), an FFmpeg post-production script, an SRT subtitle validator with tests, a project-skeleton script (`code/`), a full-loop example (`examples/mini-film/`) with a 720×1280, 30 fps sample clip, plus `exercises.md`, `tools.md`, and the MIT license.

### Verified

- Validator tests 8/8 passed; the sample clip re-measured at loudness around the −14 LUFS target; three QA frames reviewed at 0.5s/3s/5.5s.

[Unreleased]: https://github.com/thuhuyen20009l-arch/pro-video-studio/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/thuhuyen20009l-arch/pro-video-studio/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/thuhuyen20009l-arch/pro-video-studio/releases/tag/v0.1.0
