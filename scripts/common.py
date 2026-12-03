"""Shared helpers: config loading, theming and SVG primitives."""
from __future__ import annotations

import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

SANS = "'Segoe UI', Ubuntu, 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"


def load_profile() -> dict:
    return json.loads((ROOT / "profile.json").read_text(encoding="utf-8"))


def esc(text: str) -> str:
    return escape(str(text), quote=True)


def write_svg(name: str, content: str) -> None:
    ASSETS.mkdir(exist_ok=True)
    (ASSETS / name).write_text(content.strip() + "\n", encoding="utf-8")
    print(f"  wrote assets/{name}")


def svg_open(w: int, h: int, label: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">'
        f"<title>{esc(label)}</title>"
    )


def accent_gradient(gid: str, accents: list[str], animate: bool = True, dur: str = "6s") -> str:
    """Horizontal gradient that slides across the shape when animated."""
    a, b, c = accents
    anim = (
        f'<animate attributeName="x1" values="-100%;0%;-100%" dur="{dur}" repeatCount="indefinite"/>'
        f'<animate attributeName="x2" values="0%;100%;0%" dur="{dur}" repeatCount="indefinite"/>'
        if animate
        else ""
    )
    return (
        f'<linearGradient id="{gid}" x1="0%" y1="0%" x2="100%" y2="0%" spreadMethod="reflect">'
        f'<stop offset="0%" stop-color="{a}"/>'
        f'<stop offset="50%" stop-color="{b}"/>'
        f'<stop offset="100%" stop-color="{c}"/>'
        f"{anim}</linearGradient>"
    )
