import os
from pathlib import Path
from typing import Annotated

import typer

from poligloto.downloader import download_audio, download_video, extract_audio
from poligloto.ocr import extract_title_segments
from poligloto.srt import segments_to_srt
from poligloto.transcriber import Segment, transcribe
from poligloto.translator import translate

app = typer.Typer(help="Generate translated SRT subtitles from a YouTube video or local file.")


@app.command()
def main(
    source: Annotated[str, typer.Argument(help="YouTube URL or path to a local video file")],
    language: Annotated[str, typer.Argument(help="Target language, e.g. 'English', 'Spanish'")],
    output: Annotated[
        Path,
        typer.Option("--output", "-o", help="Output SRT file path"),
    ] = Path("output.srt"),
    model: Annotated[
        str,
        typer.Option("--model", "-m", help="Whisper model: tiny, base, small, medium, large"),
    ] = "small",
    keep_audio: Annotated[
        bool,
        typer.Option("--keep-audio/--no-keep-audio", help="Keep intermediate audio file"),
    ] = False,
    deepl_api_key: Annotated[
        str | None,
        typer.Option("--deepl-api-key", help="DeepL API key (or set DEEPL_API_KEY env var)"),
    ] = None,
    ocr: Annotated[
        bool,
        typer.Option("--ocr/--no-ocr", help="Extract on-screen text from silent frames via OCR"),
    ] = False,
) -> None:
    api_key = deepl_api_key or os.environ.get("DEEPL_API_KEY")
    if not api_key:
        typer.echo(
            "Error: DeepL API key required. Use --deepl-api-key or set DEEPL_API_KEY.",
            err=True,
        )
        raise typer.Exit(code=1)

    source_path = Path(source)
    if source_path.exists():
        typer.echo(f"Extracting audio from: {source}")
        audio_path = extract_audio(source_path)
        video_path: Path | None = source_path if ocr else None
    else:
        typer.echo(f"Downloading audio from: {source}")
        audio_path = download_audio(source)
        video_path = None
        if ocr:
            typer.echo("Downloading video for OCR...")
            video_path = download_video(source)

    typer.echo(f"Transcribing using Whisper model '{model}'...")
    segments: list[Segment] = transcribe(audio_path, model_name=model)

    if ocr and video_path is not None:
        typer.echo("Extracting on-screen text from silent frames...")
        raw_ocr = extract_title_segments(audio_path, video_path)
        ocr_segments = [
            Segment(index=0, start_seconds=start, end_seconds=end, text=text)
            for start, end, text in raw_ocr
        ]
        segments = sorted(segments + ocr_segments, key=lambda s: s.start_seconds)
        for i, seg in enumerate(segments):
            seg.index = i + 1

    typer.echo(f"Translating {len(segments)} segments to '{language}' via DeepL...")
    texts = translate([seg.text for seg in segments], language, api_key)
    for seg, translated_text in zip(segments, texts, strict=True):
        seg.text = translated_text

    srt_content = segments_to_srt(segments)
    output.write_text(srt_content, encoding="utf-8")
    typer.echo(f"SRT written to: {output}")

    if not keep_audio:
        audio_path.unlink(missing_ok=True)
    if video_path is not None and not keep_audio and video_path != source_path:
        video_path.unlink(missing_ok=True)
