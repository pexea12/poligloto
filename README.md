# Poligloto

Generate translated SRT subtitles from any YouTube video using [OpenAI Whisper](https://github.com/openai/whisper) — fully local, no API key required.

## Requirements

- [devbox](https://www.jetify.com/devbox)

## Setup

```bash
devbox shell   # Downloads Python 3.14, uv, ffmpeg and installs all dependencies
```

## Usage

```bash
poligloto <YouTube URL> <target language>
```

**Examples:**

```bash
# Finnish video → English subtitles (saved to output.srt)
poligloto "https://www.youtube.com/watch?v=..." English

# Specify output file and use a larger model for better accuracy
poligloto "https://www.youtube.com/watch?v=..." English --output my_video.srt --model medium
```

### Options

| Option | Default | Description |
|--------|---------|-------------|
| `--output / -o` | `output.srt` | Output SRT file path |
| `--model / -m` | `small` | Whisper model size: `tiny`, `base`, `small`, `medium`, `large` |
| `--keep-audio` | off | Keep the intermediate MP3 file after processing |

### Model sizes

| Model | RAM needed | Speed | Quality |
|-------|-----------|-------|---------|
| tiny | ~1 GB | fastest | lowest |
| base | ~1 GB | fast | low |
| **small** | ~2 GB | good | good (default) |
| medium | ~5 GB | slower | very good |
| large | ~10 GB | slowest | best |

## Limitations

Whisper translates natively **to English only**. For other target languages, the audio is transcribed in its original language instead.

## Development

```bash
devbox run test       # Run tests
devbox run lint       # Lint and format check
devbox run typecheck  # Type check
```
