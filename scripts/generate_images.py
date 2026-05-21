#!/usr/bin/env python3
"""
Generates the 5 deck images via OpenAI Images API.

Usage:
    OPENAI_API_KEY=sk-... python3 scripts/generate_images.py

Outputs to assets/images/. Skips files that already exist.

Image model is chosen via env IMAGE_MODEL (default tries gpt-image-2 then
falls back to gpt-image-1). Sizes follow OpenAI's allowed values:
1024x1024, 1024x1536, 1536x1024, "auto".

The key is never written to disk by this script. Caller should source it
inline (export then run, or `OPENAI_API_KEY=... python3 ...`).
"""

from __future__ import annotations

import base64
import json
import os
import sys
import urllib.request
import urllib.error
from pathlib import Path

API_KEY = os.environ.get("OPENAI_API_KEY")
if not API_KEY:
    sys.exit("ERROR: set OPENAI_API_KEY env var (do not commit it).")

ROOT = Path(__file__).resolve().parent.parent
OUTPUT_DIR = ROOT / "assets" / "images"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Pref order: caller-overridden -> gpt-image-2 -> gpt-image-1
MODEL_PREFERENCE = [
    os.environ.get("IMAGE_MODEL"),
    "gpt-image-2",
    "gpt-image-1",
]
MODELS = [m for m in MODEL_PREFERENCE if m]

# Each prompt is grounded in the OpenAI image-gen prompting guide:
# explicit style, composition, lighting, mood, palette, aspect.
PROMPTS: dict[str, tuple[str, str]] = {
    "hero-cover.png": (
        "A wide cinematic editorial photograph of an unfinished Gothic cathedral "
        "rising from a vast quiet desert plain at golden hour. Raw timber "
        "scaffolding wraps the half-built spires; warm sandstone walls catch "
        "low orange sun. A single small human figure in the middle distance "
        "walks toward the cathedral, lending scale. Long shadows. "
        "Warm amber, dust, and bare stone palette. Soft volumetric light. "
        "Contemplative, slightly melancholic mood. No text, no logos. "
        "Wide 3:2 framing.",
        "1536x1024",
    ),
    "ball-of-mud.png": (
        "An isometric close-up technical illustration of a single dense "
        "tangled knot of industrial cabling, ductwork, and pipes — copper, "
        "weathered steel, frayed canvas wraps, with small glowing red status "
        "lights buried inside. The mass is roughly spherical, around the size "
        "of a small car, suspended in an empty void of flat warm beige. "
        "Matte textured finish, painterly shading over technical line work. "
        "No labels, no text, no humans. Centered composition. Square 1:1.",
        "1024x1024",
    ),
    "transition-act-1.png": (
        "A wide landscape editorial illustration at dusk: a vast empty "
        "industrial harbor with cranes idle, a single freighter docked but "
        "still unloaded. Storm clouds gathering low on the horizon. "
        "Muted blue-gray palette with a single warm amber light glowing from "
        "a small dockside office window. Atmospheric, quiet, slightly "
        "ominous. No people visible. No text. Wide 3:2 framing.",
        "1536x1024",
    ),
    "transition-act-2.png": (
        "A wide elevated editorial illustration of a clean ordered shipyard "
        "at midday: precise scaffolding around a partially built ship hull, "
        "neat stacks of timber and steel, two engineers in the foreground "
        "inspecting unrolled blueprints on a wooden table. Bright clean "
        "natural light. Warm wood tones, muted steel blues, restrained "
        "palette. Disciplined, methodical, calm mood. No text. Wide 3:2 "
        "framing.",
        "1536x1024",
    ),
    "transition-act-3.png": (
        "A wide warm-lit workshop interior at evening: a single craftsman "
        "at a wooden workbench cutting a piece by hand, fine sawdust "
        "suspended in slanting lamplight. Hand tools hung neatly on the wall "
        "behind. Warm tungsten light, deep browns, brass and steel "
        "highlights. Focused, intimate, active. No text. Wide 3:2 framing.",
        "1536x1024",
    ),
    "spec-driven-flow.png": (
        "A wide minimalist whiteboard-style flow diagram on a pure deep "
        "black background. Four labeled rounded rectangles arranged left "
        "to right, connected by chunky white arrows with arrowheads. "
        "First box: large word 'INTENT'. Second box: 'SPEC.MD'. Third "
        "box, slightly larger and centered: 'LLM'. Fourth box: 'CODE'. "
        "A long curved dashed arrow loops from the CODE box back to the "
        "LLM box above, with a small label 'iterate' near its apex. All "
        "rectangles have thick chunky white outlines (4px), no fill, "
        "rounded corners, with a small marker-style hand-drawn feel. "
        "Letters inside boxes drawn in clean bold white sans-serif, "
        "clearly legible. A few subtle dotted accents in muted blue "
        "(#3b82f6) around the LLM box. No texture, no shadows, no "
        "additional decoration, no logos. Wide 3:2 framing. Technical "
        "whiteboard sketch.",
        "1536x1024",
    ),
    "vibe-coding-monitor.png": (
        "Cinematic editorial photograph, wide 3:2, dark warm palette. A "
        "solitary figure at a wooden desk in a dim room at dusk, only the "
        "back of their head visible, staring at a glowing amber-tinted "
        "monitor whose content is out of focus. Sandstone walls, brass desk "
        "lamp casting warm pools of light, dust motes in the air. Mood: "
        "detached, hypnotic, slightly ominous. No text, no UI elements "
        "legible. Shot on 50mm, shallow depth of field, film grain.",
        "1536x1024",
    ),
    "architects-table.png": (
        "Cinematic editorial photograph, vertical 4:5 framing for an "
        "image-right slide layout. Architect's worktable seen from above at "
        "golden hour, warm sandstone surface. On it: a half-rolled blueprint "
        "with faint pencil lines, a brass compass, a worn leather-bound "
        "notebook open to handwritten notes, an unlit oil lamp. No hands, "
        "no people. Warm amber and oak palette, soft directional light from "
        "upper left. Mood: contemplative, deliberate, the weight of "
        "decisions. No legible text on any document. Shot 85mm, medium "
        "depth of field.",
        "1024x1536",
    ),
    "cathedral-restoration.png": (
        "Cinematic editorial photograph, wide 3:2. Interior of a stone "
        "cathedral mid-restoration at golden hour. Scaffolding holds carved "
        "columns being repaired by unseen hands — chisels and mallets "
        "resting on a wooden plank, fresh sandstone blocks stacked neatly "
        "beside weathered original masonry. Warm amber light streaming "
        "through high arched windows, dust suspended in beams. No people "
        "visible. Continuity with hero cathedral aesthetic — same "
        "architectural universe, now in repair. No text. Shot 35mm, deep "
        "depth of field.",
        "1536x1024",
    ),
    "improve-arch-inspect.png": (
        "A wide editorial illustration in late afternoon light: a single "
        "architect in simple work clothes, holding a brass flashlight, "
        "walking slowly through the timber-framed interior of a half-finished "
        "Gothic cathedral nave. The architect inspects beams, joints, and "
        "stone columns, marking small notes on a clipboard. Long shafts of "
        "warm amber sunlight slant through unglazed windows; fine dust motes "
        "suspended in the light. Warm sandstone walls, raw oak timber, "
        "brass instruments. Quiet, methodical, contemplative mood. Same "
        "visual world as a Gothic cathedral hero shot — continuity. "
        "No text, no logos. Wide 3:2 framing.",
        "1536x1024",
    ),
}


def _post(model: str, prompt: str, size: str) -> dict:
    body = json.dumps(
        {"model": model, "prompt": prompt, "size": size, "n": 1}
    ).encode("utf-8")
    req = urllib.request.Request(
        "https://api.openai.com/v1/images/generations",
        data=body,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _fetch_bytes(url: str) -> bytes:
    with urllib.request.urlopen(url, timeout=120) as resp:
        return resp.read()


def generate(filename: str, prompt: str, size: str) -> bool:
    out = OUTPUT_DIR / filename
    if out.exists():
        print(f"skip {filename} (exists, delete to regenerate)")
        return True
    last_err: str | None = None
    for model in MODELS:
        try:
            print(f"gen {filename}  model={model}  size={size}")
            data = _post(model, prompt, size)
            item = data["data"][0]
            if "b64_json" in item and item["b64_json"]:
                out.write_bytes(base64.b64decode(item["b64_json"]))
            elif "url" in item:
                out.write_bytes(_fetch_bytes(item["url"]))
            else:
                last_err = f"no b64 or url in response: {item.keys()}"
                continue
            print(f"  wrote {out.relative_to(ROOT)}")
            return True
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", errors="replace")[:300]
            last_err = f"HTTP {e.code}: {body}"
            print(f"  {model} failed: {last_err}")
            # Try next model on 404/400 (model not found / bad model)
            if e.code in (400, 404):
                continue
            return False
        except Exception as e:
            last_err = repr(e)
            print(f"  {model} failed: {last_err}")
            continue
    print(f"  ALL MODELS FAILED for {filename}. last error: {last_err}")
    return False


def main() -> int:
    failures = 0
    for filename, (prompt, size) in PROMPTS.items():
        if not generate(filename, prompt, size):
            failures += 1
    if failures:
        print(f"\n{failures} image(s) failed.")
        return 1
    print(f"\nDone. {len(PROMPTS)} image(s) in {OUTPUT_DIR.relative_to(ROOT)}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
