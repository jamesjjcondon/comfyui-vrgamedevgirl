"""
Lightweight editing/compositing helpers.

For MVP these functions save and load simple timelines. Heavy compositing can be
performed in ComfyUI or via ffmpeg outside this module.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import List, Dict, Any


@dataclass
class TimelineItem:
    kind: str  # "image", "video", "audio", "title"
    path: str
    start: float
    duration: float
    transform: Dict[str, Any]


@dataclass
class Timeline:
    fps: int
    width: int
    height: int
    items: List[TimelineItem]

    def to_json(self, out_path: str | Path) -> str:
        out = Path(out_path)
        out.parent.mkdir(parents=True, exist_ok=True)
        with out.open("w", encoding="utf-8") as f:
            json.dump(
                {
                    "fps": self.fps,
                    "width": self.width,
                    "height": self.height,
                    "items": [asdict(i) for i in self.items],
                },
                f,
                ensure_ascii=False,
                indent=2,
            )
        return str(out)


def build_simple_timeline_from_storyboard(
    storyboard_json_path: str | Path,
    fps: int = 30,
    width: int = 1920,
    height: int = 1080,
) -> Timeline:
    """
    Draft: turn a storyboard into an empty timeline with placeholders.
    """
    data = json.loads(Path(storyboard_json_path).read_text(encoding="utf-8"))
    items: List[TimelineItem] = []
    for shot in data.get("shots", []):
        start = float(shot.get("start", 0.0))
        duration = float(shot.get("duration", 3.0))
        items.append(
            TimelineItem(
                kind="title",
                path="",
                start=start,
                duration=duration,
                transform={
                    "text": shot.get("text", ""),
                    "prompt": shot.get("prompt", ""),
                },
            )
        )
    return Timeline(fps=fps, width=width, height=height, items=items)
