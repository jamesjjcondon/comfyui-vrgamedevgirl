"""
Storyboard schema and utilities to turn transcript/beats into a shot list.

This module is model-agnostic. It chooses visual strategies per shot
(stock/generative/static) and emits a JSON structure that can be used by ComfyUI
or a Python compositor.
"""
from __future__ import annotations

import json
import math
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import List, Dict, Any, Optional


@dataclass
class Shot:
    index: int
    start: float
    end: float
    duration: float
    text: str
    visual_strategy: str  # one of: "stock", "sdxl_still", "svd_img2vid", "animatediff"
    identity: bool
    prompt: str
    negative_prompt: str = ""
    aspect: str = "16:9"  # or "9:16"
    notes: str = ""


@dataclass
class Storyboard:
    transcript: str
    shots: List[Shot]
    profile: str  # "Draft" | "Quality" | "Ultra"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "transcript": self.transcript,
            "profile": self.profile,
            "shots": [asdict(s) for s in self.shots],
        }

    def to_json(self, out_path: str | Path) -> str:
        out = Path(out_path)
        out.parent.mkdir(parents=True, exist_ok=True)
        with out.open("w", encoding="utf-8") as f:
            json.dump(self.to_dict(), f, ensure_ascii=False, indent=2)
        return str(out)


DEFAULT_NEGATIVE = (
    "lowres, bad anatomy, blurry, text artifacts, watermark, nsfw"
)


def _default_prompt_for_text(text: str, symbolic: bool) -> str:
    base = text.strip()
    if not base:
        base = "Men's health education"
    if symbolic:
        style = (
            "symbolic, clean infographic, depth, volumetric lighting, cinematic composition, "
            "scientific visual motifs, tasteful, educational"
        )
    else:
        style = (
            "literal depiction, cinematic, realistic, sharp, medical illustration quality, "
            "studio lighting, 35mm photograph"
        )
    return f"{base}. {style}."


def naive_beats_from_transcript(transcript: str, target_seconds: float) -> List[Dict[str, Any]]:
    """
    Split transcript into approximate beats by sentence, target total duration.
    """
    parts = [p.strip() for p in transcript.replace("\n", " ").split(".") if p.strip()]
    if not parts:
        parts = [transcript.strip()] if transcript.strip() else ["Men's health education"]

    n = len(parts)
    per = max(2.0, float(target_seconds) / max(1, n))

    beats: List[Dict[str, Any]] = []
    t = 0.0
    for i, p in enumerate(parts):
        start = t
        end = t + per
        beats.append({
            "index": i,
            "start": round(start, 3),
            "end": round(end, 3),
            "duration": round(per, 3),
            "text": p,
        })
        t = end
    return beats


def build_storyboard(
    transcript: str,
    beats: Optional[List[Dict[str, Any]]] = None,
    *,
    profile: str = "Quality",
    symbolic_ratio: float = 0.5,  # 0.0 literal, 1.0 symbolic
    aspect: str = "16:9",
    enable_identity: bool = False,
) -> Storyboard:
    """
    Create a Storyboard choosing shot strategies based on profile and symbolic_ratio.
    """
    transcript = (transcript or "").strip()

    if not beats:
        beats = naive_beats_from_transcript(transcript, target_seconds=55.0)

    shots: List[Shot] = []
    for b in beats:
        idx = int(b["index"]) if "index" in b else len(shots)
        text = str(b.get("text", "")).strip()
        start = float(b.get("start", 0.0))
        end = float(b.get("end", start + max(2.0, float(b.get("duration", 3.0)))))
        duration = max(0.5, end - start)

        symbolic = (idx % 2 == 1) if symbolic_ratio >= 0.5 else False
        strategy = "sdxl_still"
        if profile in ("Quality", "Ultra"):
            # Hero shots animated every 3rd beat
            if idx % 3 == 0:
                strategy = "svd_img2vid"
        if symbolic_ratio >= 0.9:
            strategy = "animatediff"

        prompt = _default_prompt_for_text(text, symbolic)
        shot = Shot(
            index=idx,
            start=round(start, 3),
            end=round(end, 3),
            duration=round(duration, 3),
            text=text,
            visual_strategy=strategy,
            identity=bool(enable_identity and idx % 4 == 0),
            prompt=prompt,
            negative_prompt=DEFAULT_NEGATIVE,
            aspect=aspect,
            notes="",
        )
        shots.append(shot)

    return Storyboard(transcript=transcript, shots=shots, profile=profile)
