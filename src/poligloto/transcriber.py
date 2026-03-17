from dataclasses import dataclass
from typing import TYPE_CHECKING

import torch
import whisper

if TYPE_CHECKING:
    from pathlib import Path


@dataclass
class Segment:
    index: int
    start_seconds: float
    end_seconds: float
    text: str


def transcribe(audio_path: Path, model_name: str = "small") -> list[Segment]:
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = whisper.load_model(model_name, device=device)
    result = model.transcribe(str(audio_path), task="transcribe", verbose=False)

    return [
        Segment(
            index=i + 1,
            start_seconds=seg["start"],
            end_seconds=seg["end"],
            text=seg["text"].strip(),
        )
        for i, seg in enumerate(result["segments"])
    ]
