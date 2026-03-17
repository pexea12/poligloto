# Poligloto — Claude Code Guide

## Project Overview

Poligloto is a CLI tool that downloads a YouTube video and generates a translated SRT subtitle file using OpenAI Whisper (local, open-source). The primary use case is watching foreign-language videos with English subtitles.

---

## Tech Stack

- **Python 3.14** managed by **uv**
- **devbox** for reproducible dev environment (see `devbox.json`)
- **yt-dlp** — YouTube audio download
- **openai-whisper** — local speech transcription and translation
- **typer** — CLI framework
- **ruff** — linting and formatting
- **ty** (Astral) — type checking
- **pytest** — testing

---

## Project Structure

```
src/poligloto/
  cli.py          # typer CLI entrypoint
  downloader.py   # yt-dlp audio download logic
  transcriber.py  # Whisper transcription/translation
  srt.py          # SRT timestamp formatting and serialization
tests/
  test_srt.py     # Unit tests for SRT formatting
```

---

## Running the Project

```bash
devbox shell                          # Enter dev environment (runs uv sync automatically)
poligloto "https://youtube.com/..." English   # Generate English subtitles
poligloto --help                      # See all options
```

Available devbox scripts:

```bash
devbox run test       # uv run pytest
devbox run lint       # ruff check + format check
devbox run format     # ruff format + fix
devbox run typecheck  # ty check src/poligloto
```

---

## Key Conventions

- Line length: 100 characters
- Always use absolute imports (e.g. `from poligloto.srt import ...`), never relative (e.g. `from .srt import ...`) — enforced by ruff rule `TID252`
- All tools (`pytest`, `ruff`, `ty`) must be invoked via `uv run` or `devbox run` — they are not on the system PATH outside of devbox
- No docstrings on self-evident code; comments only where logic is non-obvious
- Do not use `from __future__ import annotations` — Python 3.14 (PEP 649) evaluates annotations lazily by default, making it unnecessary

**After completing any change, run:**
```bash
devbox run test
devbox run lint
devbox run typecheck
```

---

## Important Limitation

Whisper's built-in `task="translate"` only outputs **English**. For any other target language, the tool falls back to transcribing in the source language. True multi-language translation would require a second-pass translation model.
