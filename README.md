# Poligloto

Generate translated SRT subtitles from a YouTube video or local video file using [OpenAI Whisper](https://github.com/openai/whisper) for transcription and [DeepL](https://www.deepl.com) for translation.

## Requirements

- [devbox](https://www.jetify.com/devbox)
- A [DeepL API key](https://www.deepl.com/en/pro-api) (free tier available)

## Setup

```bash
devbox shell   # Downloads Python 3.14, uv, ffmpeg and installs all dependencies
```

Set your DeepL API key:

```bash
export DEEPL_API_KEY=your_key_here
# or copy .env.example to .env and fill it in
```

## Usage

```bash
poligloto <YouTube URL or local file> <target language>
```

**Examples:**

```bash
# YouTube video → English subtitles
poligloto "https://www.youtube.com/watch?v=..." English

# Local video file → English subtitles
poligloto /path/to/video.mp4 English

# Specify output file and use a larger model for better accuracy
poligloto "https://www.youtube.com/watch?v=..." English --output my_video.srt --model medium

# Also extract on-screen title cards via OCR
poligloto /path/to/video.mp4 English --ocr
```

### Options

| Option | Default | Description |
|--------|---------|-------------|
| `--output / -o` | `output.srt` | Output SRT file path |
| `--model / -m` | `small` | Whisper model size: `tiny`, `base`, `small`, `medium`, `large` |
| `--keep-audio` | off | Keep the intermediate MP3 file after processing |
| `--deepl-api-key` | `$DEEPL_API_KEY` | DeepL API key (falls back to env var) |
| `--ocr` | off | Extract on-screen text from silent title card frames |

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
