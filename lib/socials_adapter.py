"""
Adapter for integrating an external `/socials` repo that generates transcript and .ass subtitles.

This module provides two primary utilities:
- parse_ass_to_beats: convert an .ass subtitle file into a normalized list of beat dicts
- load_beats_from_socials: optional wrapper to call an external CLI/module in /socials

Dependencies: pysubs2
"""
from __future__ import annotations

import json
import os
import shlex
import subprocess
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import List, Dict, Any, Optional

try:
    import pysubs2  # type: ignore
except Exception as e:  # pragma: no cover - informative import error for setup
    pysubs2 = None  # noqa: N816


@dataclass
class Beat:
    index: int
    start: float  # seconds
    end: float    # seconds
    text: str

    @property
    def duration(self) -> float:
        return max(0.0, float(self.end) - float(self.start))


def parse_ass_to_beats(ass_path: str | Path) -> List[Dict[str, Any]]:
    """
    Parse an Advanced SubStation Alpha (.ass) file into a list of beats.

    Each beat is a dict with keys: index, start, end, text, duration
    """
    if pysubs2 is None:
        raise RuntimeError(
            "pysubs2 is not installed. Install with `pip install pysubs2`."
        )

    ass_path = Path(ass_path)
    if not ass_path.exists():
        raise FileNotFoundError(f".ass file not found: {ass_path}")

    subs = pysubs2.load(str(ass_path))
    beats: List[Beat] = []
    for i, line in enumerate(subs):
        # Skip non-dialogue lines
        if not hasattr(line, "start") or not hasattr(line, "end"):
            continue
        text = (getattr(line, "text", "") or "").strip()
        start_s = float(line.start) / 1000.0
        end_s = float(line.end) / 1000.0
        beats.append(Beat(index=i, start=start_s, end=end_s, text=text))

    return [
        {
            "index": b.index,
            "start": round(b.start, 3),
            "end": round(b.end, 3),
            "duration": round(b.duration, 3),
            "text": b.text,
        }
        for b in beats
        if b.duration > 0.0
    ]


def save_beats_json(beats: List[Dict[str, Any]], out_path: str | Path) -> str:
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8") as f:
        json.dump(beats, f, ensure_ascii=False, indent=2)
    return str(out_path)


def load_beats_from_socials(
    input_video_path: str | Path,
    socials_repo_path: str | Path,
    output_ass_path: Optional[str | Path] = None,
    run_command: Optional[str] = None,
    timeout_seconds: int = 900,
) -> List[Dict[str, Any]]:
    """
    Optionally call an external `/socials` pipeline to produce an .ass file, then parse it.

    - input_video_path: path to the source video
    - socials_repo_path: path to the /socials repo (must be present locally)
    - output_ass_path: where the .ass should land (if the external tool allows choosing)
    - run_command: custom shell command to invoke /socials; if None, try a sane default

    Returns normalized beats as a list of dicts.
    """
    input_video_path = Path(input_video_path)
    socials_repo_path = Path(socials_repo_path)

    if not input_video_path.exists():
        raise FileNotFoundError(f"Input video not found: {input_video_path}")
    if not socials_repo_path.exists():
        raise FileNotFoundError(f"/socials repo path not found: {socials_repo_path}")

    if output_ass_path is None:
        output_ass_path = input_video_path.with_suffix(".ass")
    output_ass_path = Path(output_ass_path)

    # Heuristic default command; adjust to your /socials CLI
    if run_command is None:
        # Example: python main.py --input INPUT --out OUTPUT
        candidate = f"python {shlex.quote(str(socials_repo_path / 'main.py'))} --input {shlex.quote(str(input_video_path))} --out {shlex.quote(str(output_ass_path))}"
    else:
        candidate = run_command

    env = os.environ.copy()
    try:
        subprocess.run(
            candidate,
            cwd=str(socials_repo_path),
            shell=True,
            env=env,
            check=True,
            timeout=timeout_seconds,
        )
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"/socials command failed: {e}") from e

    beats = parse_ass_to_beats(output_ass_path)
    return beats
