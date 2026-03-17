from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from poligloto.transcriber import Segment


def _format_timestamp(seconds: float) -> str:
    """Convert float seconds to SRT timestamp format: HH:MM:SS,mmm"""
    total_ms = int(seconds * 1000)
    ms = total_ms % 1000
    total_s = total_ms // 1000
    s = total_s % 60
    m = (total_s // 60) % 60
    h = total_s // 3600
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def segments_to_srt(segments: list[Segment]) -> str:
    blocks = []
    for seg in segments:
        start = _format_timestamp(seg.start_seconds)
        end = _format_timestamp(seg.end_seconds)
        blocks.append(f"{seg.index}\n{start} --> {end}\n{seg.text}\n")
    return "\n".join(blocks)
