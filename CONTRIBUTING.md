# Contributing to Pro Video Studio

This repository teaches video making through the film-studio workflow. Every contribution is welcome — fixing a typo, repairing a broken link, adding an exercise, or improving a script is equally valuable.

## Run the checks before submitting

One command runs every lightweight check (validator tests, shell syntax, validator on the sample file, ffprobe on the sample clip):

```bash
bash scripts/run_tests.sh
```

The script stops with a non-zero exit code if a step fails. GitHub Actions (CI) runs exactly this command on every push and pull request — run it on your own machine first to save a round-trip wait.

## How to work

- Branch from `main` with a short name: `fix/...`, `docs/...`, `feat/...` (for example `docs/fix-link-in-lesson-08`).
- Write short, imperative commit messages in English — consistent within one pull request. The repository's `git log` is a sufficient style sample.
- One pull request fixes one main thing; do not mix a content fix with a large restructuring in the same PR.
- Keep the lessons' voice: state "pass or not yet" with measurable criteria, and never over-claim what has not been verified.

## Acceptable scope

- Fix, extend, and clarify existing content; add verification-evidence files for the examples.
- Fix scripts together with tests proving the new behavior (especially `code/validate_srt.py`).
- Never copy course, book, or other people's copyrighted documentation into this repository.
- Never add testimonials, titles, or user numbers that have no evidence.

## Absolutely never in this repository

- Mail, passwords, tokens, API keys, or any secret — including in issues, PRs, or example files.
- Email addresses, phone numbers, absolute paths on a personal machine, or any third party's personal information.
- Unnecessary large files (locally generated test clips stay outside the repository; see `.gitignore`).

If a secret slips into a commit, report it at once with an issue that says only "a secret needs handling" (without quoting the secret) to get instructions for removal and rotation.
