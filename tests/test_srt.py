from poligloto.srt import _format_timestamp, segments_to_srt
from poligloto.transcriber import Segment


def test_format_timestamp_zero() -> None:
    assert _format_timestamp(0.0) == "00:00:00,000"


def test_format_timestamp_minutes() -> None:
    assert _format_timestamp(90.5) == "00:01:30,500"


def test_format_timestamp_hours() -> None:
    assert _format_timestamp(3661.25) == "01:01:01,250"


def test_segments_to_srt() -> None:
    segments = [
        Segment(index=1, start_seconds=0.0, end_seconds=2.5, text="Hello world"),
        Segment(index=2, start_seconds=2.5, end_seconds=5.0, text="Second line"),
    ]
    result = segments_to_srt(segments)
    assert "1\n00:00:00,000 --> 00:00:02,500\nHello world" in result
    assert "2\n00:00:02,500 --> 00:00:05,000\nSecond line" in result
