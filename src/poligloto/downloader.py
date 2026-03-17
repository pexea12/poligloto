import tempfile
from pathlib import Path

import yt_dlp


def download_audio(url: str) -> Path:
    """Download audio from a YouTube URL. Returns path to the downloaded MP3 file."""
    tmpdir = Path(tempfile.mkdtemp(prefix="poligloto_"))
    output_template = str(tmpdir / "%(id)s.%(ext)s")

    ydl_opts = {
        "outtmpl": output_template,
        "quiet": True,
        "no_warnings": True,
        "format": "bestaudio/best",
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            },
        ],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        video_id = info["id"]

    candidates = list(tmpdir.glob(f"{video_id}.*"))
    if not candidates:
        msg = f"Downloaded file not found in {tmpdir}"
        raise FileNotFoundError(msg)
    return candidates[0]


def download_video(url: str) -> Path:
    """Download video from a YouTube URL. Returns path to the downloaded MP4 file."""
    tmpdir = Path(tempfile.mkdtemp(prefix="poligloto_"))
    output_template = str(tmpdir / "%(id)s.%(ext)s")

    ydl_opts: dict = {
        "outtmpl": output_template,
        "quiet": True,
        "no_warnings": True,
        "format": "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best",
        "merge_output_format": "mp4",
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        video_id = info["id"]

    candidates = list(tmpdir.glob(f"{video_id}.*"))
    if not candidates:
        msg = f"Downloaded video not found in {tmpdir}"
        raise FileNotFoundError(msg)
    return candidates[0]
