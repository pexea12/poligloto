import re
import subprocess
import tempfile
from pathlib import Path

import bidi

# python-bidi<0.5 exposes get_display at bidi.algorithm; easyocr expects bidi.get_display
if not hasattr(bidi, "get_display"):
    from bidi.algorithm import get_display as _get_display

    bidi.get_display = _get_display  # type: ignore[attr-defined]

import easyocr

from poligloto.transcriber import Segment

_OCR_CONFIDENCE_THRESHOLD = 0.3

# Lazy singleton — loaded once on first use
_reader: easyocr.Reader | None = None


def _get_reader() -> easyocr.Reader:
    global _reader  # noqa: PLW0603
    if _reader is None:
        _reader = easyocr.Reader(["en"], verbose=False)
    return _reader


def detect_silent_segments(
    audio_path: Path,
    min_duration: float = 1.0,
) -> list[tuple[float, float]]:
    cmd = [
        "ffmpeg",
        "-i",
        str(audio_path),
        "-af",
        f"silencedetect=noise=-30dB:d={min_duration}",
        "-f",
        "null",
        "-",
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, check=False)  # noqa: S603
    output = result.stderr  # ffmpeg writes filter output to stderr

    starts = [float(m) for m in re.findall(r"silence_start: ([\d.]+)", output)]
    ends = [float(m) for m in re.findall(r"silence_end: ([\d.]+)", output)]

    return list(zip(starts, ends, strict=False))


def extract_frame(video_path: Path, timestamp: float) -> Path:
    tmpdir = Path(tempfile.mkdtemp(prefix="poligloto_frame_"))
    frame_path = tmpdir / "frame.png"
    cmd = [
        "ffmpeg",
        "-ss",
        str(timestamp),
        "-i",
        str(video_path),
        "-frames:v",
        "1",
        str(frame_path),
        "-y",
    ]
    subprocess.run(cmd, capture_output=True, check=True)  # noqa: S603
    return frame_path


def ocr_frame(frame_path: Path) -> str:
    reader = _get_reader()
    detections = reader.readtext(str(frame_path))
    texts = [text for _, text, confidence in detections if confidence > _OCR_CONFIDENCE_THRESHOLD]
    return " ".join(texts).strip()


def extract_title_segments(
    audio_path: Path,
    video_path: Path,
) -> list[tuple[float, float, str]]:
    silent_ranges = detect_silent_segments(audio_path)
    raw_segments: list[tuple[float, float, str]] = []

    for start, end in silent_ranges:
        midpoint = (start + end) / 2
        frame_path = extract_frame(video_path, midpoint)
        try:
            text = ocr_frame(frame_path)
        finally:
            frame_path.unlink(missing_ok=True)
            frame_path.parent.rmdir()

        if text:
            raw_segments.append((start, end, text))

    return raw_segments


def raw_to_segments(
    raw: list[tuple[float, float, str]],
    index_offset: int = 0,
) -> list[Segment]:
    return [
        Segment(index=index_offset + i + 1, start_seconds=start, end_seconds=end, text=text)
        for i, (start, end, text) in enumerate(raw)
    ]
