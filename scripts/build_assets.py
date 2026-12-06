"""Generate the static (config-driven) animated SVGs for the profile README.

Usage: python3 scripts/build_assets.py
Outputs light + dark variants into assets/.
"""
from __future__ import annotations

import random

from common import MONO, SANS, accent_gradient, esc, load_profile, svg_open, write_svg


# --------------------------------------------------------------------------- hero
def hero(p: dict, mode: str) -> str:
    t = p["themes"][mode]
    a = t["accents"]
    w, h = 1200, 380
    roles = p["roles"]
    step = 3.0  # seconds each role stays on screen
    total = step * len(roles)
    rnd = random.Random(42)  # deterministic output -> clean git diffs

    # Role carousel: every role shares one keyframe timeline, offset by delay.
    show = 100 / len(roles)
    role_css = (
        f"@keyframes role{{0%{{opacity:0;transform:translateY(14px)}}"
        f"{show * 0.12:.2f}%{{opacity:1;transform:translateY(0)}}"
        f"{show * 0.85:.2f}%{{opacity:1;transform:translateY(0)}}"
        f"{show:.2f}%{{opacity:0;transform:translateY(-14px)}}"
        f"100%{{opacity:0}}}}"
    )
    role_nodes = "".join(
        f'<text class="role r{i}" x="{w // 2}" y="250" style="animation-delay:{i * step:.1f}s">'
        f"{esc(r)}</text>"
        for i, r in enumerate(roles)
    )

    particles = "".join(
        (
            lambda x, y, r, d, c: (
                f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity="0">'
                f'<animate attributeName="cy" values="{y};{y - 60}" dur="{d}s" begin="{rnd.uniform(0, d):.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="opacity" values="0;.8;0" dur="{d}s" begin="{rnd.uniform(0, d):.1f}s" repeatCount="indefinite"/>'
                f"</circle>"
            )
        )(rnd.randint(20, w - 20), rnd.randint(80, h - 10), rnd.choice([1, 1.5, 2]), rnd.randint(4, 9), rnd.choice(a))
        for _ in range(40)
    )

    grid = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="{h}"/>' for x in range(0, w + 1, 40)) + "".join(
        f'<line x1="0" y1="{y}" x2="{w}" y2="{y}"/>' for y in range(0, h + 1, 40)
    )

    return f"""{svg_open(w, h, f"{p['name']} — {p['tagline']}")}
<defs>
  {accent_gradient("g", a, dur="8s")}
  <radialGradient id="fade" cx="50%" cy="45%" r="65%">
    <stop offset="0%" stop-color="#fff" stop-opacity="1"/><stop offset="100%" stop-color="#fff" stop-opacity="0"/>
  </radialGradient>
  <mask id="m"><rect width="{w}" height="{h}" fill="url(#fade)"/></mask>
  <filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>
  <filter id="glow"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <clipPath id="clip"><rect width="{w}" height="{h}" rx="18"/></clipPath>
</defs>
<style>
  .name{{font:800 72px {SANS};letter-spacing:-1px}}
  .role{{font:600 28px {MONO};fill:{t["fg"]};text-anchor:middle;opacity:0;
        animation:role {total:.1f}s infinite;transform-box:fill-box}}
  .prompt{{font:500 16px {MONO};fill:{t["muted"]}}}
  .tag{{font:500 15px {MONO};fill:{t["muted"]};text-anchor:middle;letter-spacing:4px}}
  .cursor{{animation:blink 1s steps(1) infinite}}
  .orb{{animation:drift 14s ease-in-out infinite alternate}}
  .orb2{{animation-duration:18s;animation-direction:alternate-reverse}}
  .scan{{animation:scan 6s linear infinite}}
  {role_css}
  @keyframes blink{{50%{{opacity:0}}}}
  @keyframes drift{{from{{transform:translate(-60px,-20px)}}to{{transform:translate(60px,30px)}}}}
  @keyframes scan{{from{{transform:translateY(-40px)}}to{{transform:translateY({h + 40}px)}}}}
  @media (prefers-reduced-motion: reduce){{*{{animation:none!important}}.r0{{opacity:1}}}}
</style>
<g clip-path="url(#clip)">
  <rect width="{w}" height="{h}" fill="{t["bg"]}"/>
  <g class="orb" filter="url(#blur)" opacity=".45">
    <circle cx="260" cy="120" r="150" fill="{a[0]}"/>
  </g>
  <g class="orb orb2" filter="url(#blur)" opacity=".40">
    <circle cx="950" cy="260" r="170" fill="{a[1]}"/>
    <circle cx="640" cy="40" r="90" fill="{a[2]}" opacity=".6"/>
  </g>
  <g stroke="{t["border"]}" stroke-width="1" opacity=".55" mask="url(#m)">{grid}</g>
  <rect class="scan" width="{w}" height="40" fill="url(#g)" opacity=".06"/>
  {particles}

  <text class="prompt" x="40" y="44">~/{esc(p["username"].lower())} <tspan fill="{a[0]}">❯</tspan> whoami<tspan class="cursor" fill="{a[0]}"> ▋</tspan></text>
  <g fill="{t["muted"]}"><circle cx="{w - 80}" cy="38" r="6" fill="#ff5f57"/><circle cx="{w - 60}" cy="38" r="6" fill="#febc2e"/><circle cx="{w - 40}" cy="38" r="6" fill="#28c840"/></g>

  <text class="name" x="{w // 2}" y="185" text-anchor="middle" fill="url(#g)" filter="url(#glow)">{esc(p["name"])}</text>
  {role_nodes}
  <text class="tag" x="{w // 2}" y="320">{esc(p["tagline"].upper())}</text>
  <rect x="{w // 2 - 120}" y="338" width="240" height="3" rx="1.5" fill="url(#g)"/>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="18" fill="none" stroke="url(#g)" stroke-width="2" opacity=".7"/>
</g>
</svg>"""


# ----------------------------------------------------------------- section title
def section(title: str, sub: str, p: dict, mode: str) -> str:
    t = p["themes"][mode]
    a = t["accents"]
    w, h = 900, 70
    return f"""{svg_open(w, h, title)}
<defs>{accent_gradient("g", a, dur="5s")}</defs>
<style>
  .t{{font:700 30px {SANS};fill:{t["fg"]}}}
  .s{{font:500 14px {MONO};fill:{t["muted"]}}}
  .bar{{animation:grow 2.4s cubic-bezier(.2,.8,.2,1) infinite alternate;transform-origin:0 0}}
  .dot{{animation:pulse 1.6s ease-in-out infinite}}
  @keyframes grow{{from{{transform:scaleX(.15)}}to{{transform:scaleX(1)}}}}
  @keyframes pulse{{50%{{opacity:.25}}}}
  @media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}
</style>
<circle class="dot" cx="10" cy="26" r="6" fill="{a[0]}"/>
<text class="t" x="28" y="37">{esc(title)}</text>
<text class="s" x="{w - 4}" y="37" text-anchor="end">{esc(sub)}</text>
<rect x="0" y="56" width="{w}" height="2" fill="{t["border"]}"/>
<rect class="bar" x="0" y="55" width="{w}" height="4" rx="2" fill="url(#g)"/>
</svg>"""


# ------------------------------------------------------------------- focus cards
def focus(p: dict, mode: str) -> str:
    t = p["themes"][mode]
    a = t["accents"]
    cols, cw, ch, gap = 3, 286, 178, 20
    pad, chip_h, chip_gap, char_w = 20, 20, 6, 6.7
    items = p["focus"]
    rows = (len(items) + cols - 1) // cols
    w = cols * cw + (cols - 1) * gap
    h = rows * ch + (rows - 1) * gap
    cards = []
    for i, it in enumerate(items):
        x = (i % cols) * (cw + gap)
        y = (i // cols) * (ch + gap)
        c = a[it.get("accent", i) % len(a)]
        # Lay out tag chips with simple line wrapping.
        chips, cx, cy = [], pad, 92
        for j, tag in enumerate(it.get("tags", [])):
            tw = len(tag) * char_w + 16
            if cx + tw > cw - pad:
                cx, cy = pad, cy + chip_h + chip_gap
            chips.append(
                f'<g class="chip" style="animation-delay:{0.4 + i * 0.08 + j * 0.05:.2f}s">'
                f'<rect x="{cx:.1f}" y="{cy}" width="{tw:.1f}" height="{chip_h}" rx="10" fill="{c}" fill-opacity=".1" stroke="{c}" stroke-opacity=".45"/>'
                f'<text class="cp" x="{cx + tw / 2:.1f}" y="{cy + 14}">{esc(tag)}</text></g>'
            )
            cx += tw + chip_gap
        cards.append(
            f'<g transform="translate({x},{y})"><g class="card" style="animation-delay:{i * 0.08:.2f}s">'
            f'<rect width="{cw}" height="{ch}" rx="14" fill="{t["bg2"]}" stroke="{t["border"]}"/>'
            f'<rect class="glow" width="{cw}" height="{ch}" rx="14" fill="none" stroke="{c}" stroke-width="1.5" style="animation-delay:{i * 0.45:.1f}s"/>'
            f'<rect x="0" y="20" width="4" height="30" rx="2" fill="{c}"/>'
            f'<text class="ic" x="{pad}" y="44" fill="{c}">{esc(it["icon"])}</text>'
            f'<text class="ti" x="{pad + 30}" y="43">{esc(it["title"])}</text>'
            f'<text class="de" x="{pad}" y="72">{esc(it["desc"])}</text>'
            f'{"".join(chips)}</g></g>'
        )
    return f"""{svg_open(w, h, "Áreas y tecnologías")}
<style>
  .ti{{font:700 18px {SANS};fill:{t["fg"]}}}
  .de{{font:400 13.5px {SANS};fill:{t["muted"]}}}
  .ic{{font:700 22px {SANS}}}
  .cp{{font:500 11px {MONO};fill:{t["fg"]};text-anchor:middle}}
  .card{{opacity:0;animation:in .7s cubic-bezier(.2,.8,.2,1) forwards}}
  .chip{{opacity:0;animation:pop .45s ease-out forwards}}
  .glow{{opacity:0;animation:glow 5.4s ease-in-out infinite}}
  @keyframes in{{from{{opacity:0;transform:translateY(12px)}}to{{opacity:1}}}}
  @keyframes pop{{from{{opacity:0}}to{{opacity:1}}}}
  @keyframes glow{{0%,100%{{opacity:0}}12%{{opacity:.9}}30%{{opacity:0}}}}
  @media (prefers-reduced-motion: reduce){{*{{animation:none!important}}.card,.chip{{opacity:1}}}}
</style>
{"".join(cards)}
</svg>"""


# ------------------------------------------------------------------ wave footer
def wave(p: dict, mode: str) -> str:
    t = p["themes"][mode]
    a = t["accents"]
    w, h = 1200, 120

    def path(amp: int, off: int) -> str:
        return f"M0 {60 + off} Q 150 {60 + off - amp} 300 {60 + off} T 600 {60 + off} T 900 {60 + off} T 1200 {60 + off} V {h} H 0 Z"

    layers = "".join(
        f'<path d="{path(amp, off)}" fill="{a[i]}" opacity="{op}">'
        f'<animateTransform attributeName="transform" type="translate" values="0 0;-60 4;0 0" dur="{dur}s" repeatCount="indefinite"/></path>'
        for i, (amp, off, op, dur) in enumerate([(30, 0, 0.25, 7), (24, 14, 0.35, 9), (18, 28, 0.6, 11)])
    )
    return f"""{svg_open(w, h, "footer")}
<defs>{accent_gradient("g", a)}</defs>
<g transform="scale(1.06 1)">{layers}</g>
<text x="{w // 2}" y="{h - 18}" text-anchor="middle" style="font:600 14px {MONO};fill:{t["fg"]};letter-spacing:3px">THANKS FOR VISITING ✦</text>
</svg>"""



# ------------------------------------------------------------------- flow diagram
def flow(key: str, p: dict, mode: str) -> str:
    t = p["themes"][mode]
    a = t["accents"]
    fl = p["flows"][key]
    steps = fl["steps"]
    n = len(steps)
    w, bw, bh, top = 900, 150, 86, 56
    gap = (w - n * bw) / (n - 1)
    cycle = 1.2 * n
    nodes, links = [], []
    for i, (title, sub) in enumerate(steps):
        x = i * (bw + gap)
        c = a[i % len(a)]
        nodes.append(
            f'<g transform="translate({x:.1f},{top})">'
            f'<rect width="{bw}" height="{bh}" rx="12" fill="{t["bg2"]}" stroke="{t["border"]}"/>'
            f'<rect class="hl" width="{bw}" height="{bh}" rx="12" fill="none" stroke="{c}" stroke-width="2" '
            f'style="animation-delay:{i * 1.2:.1f}s"/>'
            f'<circle cx="16" cy="18" r="4" fill="{c}"/>'
            f'<text class="nt" x="{bw / 2}" y="46">{esc(title)}</text>'
            f'<text class="ns" x="{bw / 2}" y="68">{esc(sub)}</text></g>'
        )
        if i < n - 1:
            x1, x2, y = x + bw, x + bw + gap, top + bh / 2
            c2 = a[(i + 1) % len(a)]
            links.append(
                f'<path id="{key}l{i}" d="M{x1:.1f} {y} L{x2:.1f} {y}" class="lk" stroke="{c2}"/>'
                f'<circle r="3.5" fill="{c2}" opacity="0">'
                f'<animateMotion dur="{cycle:.1f}s" begin="{i * 1.2 + 0.6:.1f}s" repeatCount="indefinite" '
                f'keyPoints="0;1;1" keyTimes="0;{1.2 / cycle:.3f};1" calcMode="linear"><mpath href="#{key}l{i}"/></animateMotion>'
                f'<animate attributeName="opacity" dur="{cycle:.1f}s" begin="{i * 1.2 + 0.6:.1f}s" repeatCount="indefinite" '
                f'values="1;1;0;0" keyTimes="0;{1.2 / cycle:.3f};{1.2 / cycle + 0.001:.3f};1"/></circle>'
            )
    h = top + bh + 10
    return f"""{svg_open(w, h, fl["title"])}
<style>
  .ft{{font:600 13px {MONO};fill:{t["muted"]};letter-spacing:2px}}
  .nt{{font:700 16px {SANS};fill:{t["fg"]};text-anchor:middle}}
  .ns{{font:500 11.5px {MONO};fill:{t["muted"]};text-anchor:middle}}
  .lk{{stroke-width:2;stroke-dasharray:5 6;fill:none;animation:dash 1s linear infinite}}
  .hl{{opacity:0;animation:hl {cycle:.1f}s ease-in-out infinite}}
  @keyframes dash{{to{{stroke-dashoffset:-22}}}}
  @keyframes hl{{0%,{100 / n:.1f}%{{opacity:1}}{100 / n + 8:.1f}%,100%{{opacity:0}}}}
  @media (prefers-reduced-motion: reduce){{*{{animation:none!important}}.hl{{opacity:.6}}}}
</style>
<text class="ft" x="0" y="22">{esc(fl["title"].upper())}</text>
<rect x="0" y="34" width="60" height="3" rx="1.5" fill="{a[0]}"/>
{"".join(links)}
{"".join(nodes)}
</svg>"""


SECTIONS = {
    "about": ("Sobre mí", "// whoami"),
    "focus": ("Qué hago", "// areas"),
    "work": ("Lo que construyo", "// highlights"),
    "sec": ("Seguridad & Auditoría", "// trust by design"),
    "rhythm": ("Ritmo de trabajo", "// when I ship"),
    "stack": ("Tech Stack", "// tools"),
    "stats": ("Actividad", "// live stats"),
    "now": ("Ahora mismo", "// status"),
    "contact": ("Conecta", "// ping me"),
}


def main() -> None:
    p = load_profile()
    print("Building assets…")
    for mode in ("dark", "light"):
        write_svg(f"hero-{mode}.svg", hero(p, mode))
        write_svg(f"focus-{mode}.svg", focus(p, mode))
        write_svg(f"footer-{mode}.svg", wave(p, mode))
        for key in p.get("flows", {}):
            write_svg(f"flow-{key}-{mode}.svg", flow(key, p, mode))
        for key, (title, sub) in SECTIONS.items():
            write_svg(f"section-{key}-{mode}.svg", section(title, sub, p, mode))


if __name__ == "__main__":
    main()
