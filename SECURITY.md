# Security policy

This repository contains teaching documents and lightweight scripts (FFmpeg/Python) that run on the learner's machine. There is no server, database, or user account in this repository.

## Never put in an issue or PR

- Passwords, tokens, API keys, cookies, or any secret.
- Email addresses, phone numbers, private machine paths, or logs containing unfiltered personal information.

If an example needs a config file, use placeholder values such as `your-api-key-here`.

## Reporting a vulnerability

If a script in this repository has a flaw that could harm the machine running it (for example deleting or reading files outside the paths the user specified), open an issue titled only "security report" with a short description that contains **no real data**, to get instructions for sending details safely. Never paste secrets or personal data into a public issue.

## Scope

- Scripts in `code/` and `examples/` only read/write the paths the runner passes to them.
- Runners are responsible for reading `tools.md` to know which tools need separate API keys, and for each asset's usage rights.
