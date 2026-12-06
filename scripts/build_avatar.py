"""Static avatar (monogram) in the profile palette -> assets/avatar.svg (+ PNG via Chrome)."""
from common import SANS, load_profile, write_svg


def avatar(p: dict) -> str:
    t = p["themes"]["dark"]
    a = t["accents"]
    initials = "".join(w[0] for w in p["name"].split()[:2]).upper()
    s = 512
    grid = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="{s}"/><line x1="0" y1="{x}" x2="{s}" y2="{x}"/>' for x in range(0, s + 1, 32))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{s}" height="{s}" viewBox="0 0 {s} {s}">
<defs>
  <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{a[0]}"/><stop offset=".5" stop-color="{a[1]}"/><stop offset="1" stop-color="{a[2]}"/>
  </linearGradient>
  <radialGradient id="fade" cx="50%" cy="50%" r="60%"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
  <mask id="m"><rect width="{s}" height="{s}" fill="url(#fade)"/></mask>
  <filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="55"/></filter>
  <filter id="glow"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<rect width="{s}" height="{s}" fill="{t["bg"]}"/>
<circle cx="140" cy="130" r="130" fill="{a[0]}" opacity=".45" filter="url(#blur)"/>
<circle cx="390" cy="390" r="150" fill="{a[1]}" opacity=".5" filter="url(#blur)"/>
<circle cx="400" cy="110" r="70" fill="{a[2]}" opacity=".35" filter="url(#blur)"/>
<g stroke="{t["border"]}" stroke-width="1" opacity=".6" mask="url(#m)">{grid}</g>
<circle cx="{s/2}" cy="{s/2}" r="176" fill="none" stroke="url(#g)" stroke-width="3" opacity=".9"/>
<circle cx="{s/2}" cy="{s/2}" r="196" fill="none" stroke="{t["border"]}" stroke-width="1" stroke-dasharray="4 10"/>
<text x="{s/2}" y="{s/2 + 52}" text-anchor="middle" fill="url(#g)" filter="url(#glow)"
      style="font:800 150px {SANS};letter-spacing:-4px">{initials}</text>
</svg>"""


if __name__ == "__main__":
    write_svg("avatar.svg", avatar(load_profile()))
