"""
LLM helpers: topic extraction and prompt enrichment.

This module is optional. If OPEN_AI_API_KEY is not set, we fall back to naive templates.
"""
from __future__ import annotations

import os
from typing import List, Dict, Any

from .credentials import get_open_ai_api_key

try:
    import openai  # type: ignore
except Exception:
    openai = None  # type: ignore


SYSTEM_PROMPT = (
    "You are a video director specializing in men's health education. "
    "Given a transcript beat, produce a vivid but safe visual description. "
    "Prefer educational, tasteful imagery (anatomy diagrams, symbolic motifs). Avoid NSFW."
)


def enrich_prompts_with_llm(beats: List[Dict[str, Any]]) -> List[str]:
    """
    For each beat, ask the LLM to provide a better visual prompt.
    Fallback: return text itself with a style suffix.
    """
    key = get_open_ai_api_key() or os.environ.get("OPENAI_API_KEY")
    if not key or openai is None:
        # Fallback to simple styling
        prompts = []
        for b in beats:
            text = str(b.get("text", "")).strip()
            base = text or "Men's health education"
            styled = (
                f"{base}. cinematic, educational, medical illustration, clean lighting, high detail"
            )
            prompts.append(styled)
        return prompts

    # Minimal streaming-free client use (compatible with openai>=1.0)
    client = openai.OpenAI(api_key=key)
    prompts: List[str] = []
    for b in beats:
        text = str(b.get("text", "")).strip()
        user = f"Beat: {text}\nReturn 1 visual description prompt only."
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user},
            ],
            temperature=0.8,
            max_tokens=120,
        )
        choice = resp.choices[0].message.content.strip() if resp.choices else text
        prompts.append(choice or text)
    return prompts
