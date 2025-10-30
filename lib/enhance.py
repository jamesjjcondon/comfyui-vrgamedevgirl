"""
Enhancement stubs: upscale and interpolate wrappers.

These functions are designed to be optional. If external tools (Real-ESRGAN, RIFE)
are not installed, the stubs simply return the input paths.
"""
from __future__ import annotations

from pathlib import Path
from typing import Optional


def upscale_with_realesrgan(input_path: str | Path, scale: int = 2) -> str:
    """
    Placeholder for Real-ESRGAN CLI or Python wrapper.
    Returns output path (or input if unavailable).
    """
    inp = Path(input_path)
    if not inp.exists():
        raise FileNotFoundError(inp)
    # TODO: integrate realesrgan inference here
    return str(inp)


def interpolate_with_rife(input_video: str | Path, target_fps: int = 60) -> str:
    """
    Placeholder for RIFE interpolation step.
    Returns output path (or input if unavailable).
    """
    inp = Path(input_video)
    if not inp.exists():
        raise FileNotFoundError(inp)
    # TODO: integrate RIFE inference here
    return str(inp)
