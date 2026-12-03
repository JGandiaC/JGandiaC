"""Generate live, privacy-safe stats SVGs from the GitHub GraphQL API.

Only AGGREGATES are rendered (counts, language percentages, streaks).
No repository names, descriptions or URLs ever reach the output.

Usage:
  GH_TOKEN=<token> python3 scripts/build_stats.py

Token: a fine-grained or classic PAT with read access to your repos lets
private work count toward languages/contributions. GITHUB_TOKEN from
Actions works too, but only sees public data.
"""
from __future__ import annotations

import json
import os
import sys
import urllib.request
from collections import Counter
from datetime import date, datetime, timedelta, timezone

from common import MONO, SANS, accent_gradient, esc, load_profile, svg_open, write_svg

API = "https://api.github.com/graphql"
EXCLUDED_LANGS = {"Jupyter Notebook", "HTML", "CSS", "Dockerfile", "Makefile"}  # noisy by size


def gql(query: str, variables: dict, token: str) -> dict:
    req = urllib.request.Request(
        API,
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": f"bearer {token}", "User-Agent": "profile-stats-bot"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        body = json.load(r)
    if body.get("errors"):
        raise SystemExit(f"GraphQL error: {body['errors']}")
    return body["data"]


REPOS_Q = """
query($login:String!, $cursor:String){
  user(login:$login){
    createdAt
    followers{ totalCount }
    repositories(ownerAffiliations:OWNER, isFork:false, first:100, after:$cursor){
      totalCount
      pageInfo{ hasNextPage endCursor }
      nodes{
        stargazerCount
        languages(first:15, orderBy:{field:SIZE, direction:DESC}){ edges{ size node{ name color } } }
      }
    }
  }
}"""

YEAR_Q = """
query($login:String!, $from:DateTime!, $to:DateTime!){
  user(login:$login){
    contributionsCollection(from:$from, to:$to){
      totalCommitContributions
      restrictedContributionsCount
      totalPullRequestContributions
      totalIssueContributions
      totalPullRequestReviewContributions
      contributionCalendar{ totalContributions weeks{ contributionDays{ date contributionCount } } }
    }
  }
}"""


def collect(login: str, token: str) -> dict:
    stars, repos, langs, colors = 0, 0, Counter(), {}
    cursor, created, followers = None, None, 0
    while True:
        u = gql(REPOS_Q, {"login": login, "cursor": cursor}, token)["user"]
        created, followers = u["createdAt"], u["followers"]["totalCount"]
        rp = u["repositories"]
        repos = rp["totalCount"]
        for n in rp["nodes"]:
            stars += n["stargazerCount"]
            for e in n["languages"]["edges"]:
                name = e["node"]["name"]
                if name in EXCLUDED_LANGS:
                    continue
                langs[name] += e["size"]
                colors[name] = e["node"]["color"] or "#8b949e"
        if not rp["pageInfo"]["hasNextPage"]:
            break
        cursor = rp["pageInfo"]["endCursor"]

    commits = prs = issues = reviews = contribs = 0
    days: dict[str, int] = {}
    now = datetime.now(timezone.utc)
    start_year = datetime.fromisoformat(created.replace("Z", "+00:00")).year
    last_year_total = 0
    for year in range(start_year, now.year + 1):
        frm = datetime(year, 1, 1, tzinfo=timezone.utc)
        to = min(datetime(year, 12, 31, 23, 59, 59, tzinfo=timezone.utc), now)
        c = gql(YEAR_Q, {"login": login, "from": frm.isoformat(), "to": to.isoformat()}, token)["user"][
            "contributionsCollection"
        ]
        commits += c["totalCommitContributions"] + c["restrictedContributionsCount"]
        prs += c["totalPullRequestContributions"]
        issues += c["totalIssueContributions"]
        reviews += c["totalPullRequestReviewContributions"]
        contribs += c["contributionCalendar"]["totalContributions"]
        for w in c["contributionCalendar"]["weeks"]:
            for d in w["contributionDays"]:
                days[d["date"]] = d["contributionCount"]

    today = now.date()
    cutoff = today - timedelta(days=364)
    last_year_total = sum(v for k, v in days.items() if date.fromisoformat(k) >= cutoff)

    return {
        "stars": stars,
        "repos": repos,
        "followers": followers,
        "commits": commits,
        "prs": prs,
        "issues": issues,
        "reviews": reviews,
        "contribs": contribs,
        "last_year": last_year_total,
        "langs": langs,
        "colors": colors,
        "days": days,
        "since": start_year,
    }


def streaks(days: dict[str, int]) -> tuple[int, int]:
    ordered = sorted(days.items())
    longest = run = 0
    for _, v in ordered:
        run = run + 1 if v > 0 else 0
        longest = max(longest, run)
    current = 0
    for i, (k, v) in enumerate(reversed(ordered)):
        if v > 0:
            current += 1
        elif i == 0:  # today without contributions yet doesn't break the streak
            continue
        else:
            break
    return current, longest


def fmt(n: int) -> str:
    return f"{n / 1000:.1f}k".replace(".0k", "k") if n >= 1000 else str(n)


# ------------------------------------------------------------------- stats card
def stats_svg(d: dict, p: dict, mode: str) -> str:
    t = p["themes"][mode]
    a = t["accents"]
    cur, longest = streaks(d["days"])
    w, h = 900, 300
    tiles = [
        ("Contribuciones", d["contribs"], f"desde {d['since']}"),
        ("Commits", d["commits"], "públicos + privados"),
        ("Pull Requests", d["prs"], f"{d['issues']} issues"),
        ("Lenguajes", len(d["langs"]), "en producción"),
        ("Racha actual", cur, f"máx. {longest} días"),
        ("Repositorios", d["repos"], f"★ {fmt(d['stars'])} estrellas"),
    ]
    tw, th, gap = 140, 96, 12
    tiles_svg = "".join(
        f'<g transform="translate({i * (tw + gap)},0)"><g class="tile" style="animation-delay:{i * 0.1:.1f}s">'
        f'<rect width="{tw}" height="{th}" rx="12" fill="{t["bg2"]}" stroke="{t["border"]}"/>'
        f'<text class="v" x="14" y="44" fill="{a[i % 3]}">{fmt(v)}</text>'
        f'<text class="l" x="14" y="66">{esc(lbl)}</text>'
        f'<text class="s" x="14" y="84">{esc(sub)}</text></g></g>'
        for i, (lbl, v, sub) in enumerate(tiles)
    )

    # Weekly contribution sparkline for the last 52 weeks.
    today = date.today()
    weeks = []
    for wk in range(52, 0, -1):
        start = today - timedelta(days=wk * 7)
        weeks.append(sum(d["days"].get((start + timedelta(days=i)).isoformat(), 0) for i in range(7)))
    peak = max(weeks) or 1
    sx, sy, sw, sh = 0, 130, w, 130
    pts = [(sx + i * sw / (len(weeks) - 1), sy + sh - (v / peak) * (sh - 20)) for i, v in enumerate(weeks)]
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    area = f"M{sx},{sy + sh} L" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f" L{sx + sw},{sy + sh} Z"
    length = 2400

    return f"""{svg_open(w, h, "Estadísticas de GitHub")}
<defs>
  {accent_gradient("g", a, dur="7s")}
  <linearGradient id="fill" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="{a[0]}" stop-opacity=".35"/><stop offset="100%" stop-color="{a[0]}" stop-opacity="0"/>
  </linearGradient>
</defs>
<style>
  .v{{font:800 30px {SANS}}}
  .l{{font:600 13px {SANS};fill:{t["fg"]}}}
  .s{{font:400 11px {MONO};fill:{t["muted"]}}}
  .cap{{font:500 12px {MONO};fill:{t["muted"]}}}
  .tile{{opacity:0;animation:in .6s ease-out forwards}}
  .line{{stroke-dasharray:{length};stroke-dashoffset:{length};animation:draw 3s ease-out .5s forwards}}
  .area{{opacity:0;animation:fade 1.5s ease-out 2s forwards}}
  @keyframes in{{from{{opacity:0;transform:translateY(10px)}}to{{opacity:1}}}}
  @keyframes draw{{to{{stroke-dashoffset:0}}}}
  @keyframes fade{{to{{opacity:1}}}}
  @media (prefers-reduced-motion: reduce){{*{{animation:none!important}}.tile,.area{{opacity:1}}.line{{stroke-dashoffset:0}}}}
</style>
{tiles_svg}
<text class="cap" x="0" y="{sy - 8}">contribuciones / semana · últimos 12 meses · {fmt(d["last_year"])} total</text>
<line x1="0" y1="{sy + sh}" x2="{w}" y2="{sy + sh}" stroke="{t["border"]}"/>
<path class="area" d="{area}" fill="url(#fill)"/>
<polyline class="line" points="{line}" fill="none" stroke="url(#g)" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="{pts[-1][0] - 4:.1f}" cy="{pts[-1][1]:.1f}" r="4" fill="{a[2]}">
  <animate attributeName="r" values="4;8;4" dur="1.6s" repeatCount="indefinite"/>
  <animate attributeName="opacity" values="1;.4;1" dur="1.6s" repeatCount="indefinite"/>
</circle>
</svg>"""


# --------------------------------------------------------------- languages card
def langs_svg(d: dict, p: dict, mode: str, top: int = 8) -> str:
    t = p["themes"][mode]
    total = sum(d["langs"].values()) or 1
    items = d["langs"].most_common(top)
    other = total - sum(v for _, v in items)
    if other > 0:
        items.append(("Otros", other))
    w, cols = 900, 3
    rows = (len(items) + cols - 1) // cols
    h = 60 + rows * 30

    x, segs, legend = 0.0, [], []
    for i, (name, size) in enumerate(items):
        pct = size / total
        seg_w = pct * w
        color = d["colors"].get(name, t["muted"])
        segs.append(
            f'<rect class="seg" style="animation-delay:{i * 0.12:.2f}s" x="{x:.2f}" y="0" width="{seg_w:.2f}" height="14" fill="{color}"/>'
        )
        x += seg_w
        lx, ly = (i % cols) * (w / cols), 52 + (i // cols) * 30
        legend.append(
            f'<g class="lg" style="animation-delay:{0.3 + i * 0.08:.2f}s" transform="translate({lx:.0f},{ly})">'
            f'<circle cx="6" cy="-5" r="6" fill="{color}"/>'
            f'<text class="n" x="20" y="0">{esc(name)}</text>'
            f'<text class="p" x="{w / cols - 30:.0f}" y="0" text-anchor="end">{pct * 100:.1f}%</text></g>'
        )
    return f"""{svg_open(w, h, "Lenguajes más usados")}
<defs><clipPath id="bar"><rect width="{w}" height="14" rx="7"/></clipPath></defs>
<style>
  .n{{font:600 14px {SANS};fill:{t["fg"]}}}
  .p{{font:500 13px {MONO};fill:{t["muted"]}}}
  .seg{{transform-box:fill-box;transform-origin:left;transform:scaleX(0);animation:grow .9s cubic-bezier(.2,.8,.2,1) forwards}}
  .lg{{opacity:0;animation:fade .5s ease-out forwards}}
  @keyframes grow{{to{{transform:scaleX(1)}}}}
  @keyframes fade{{to{{opacity:1}}}}
  @media (prefers-reduced-motion: reduce){{*{{animation:none!important}}.seg{{transform:none}}.lg{{opacity:1}}}}
</style>
<g clip-path="url(#bar)"><rect width="{w}" height="14" fill="{t["border"]}"/>{"".join(segs)}</g>
{"".join(legend)}
</svg>"""


def main() -> None:
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if not token:
        sys.exit("Set GH_TOKEN (or GITHUB_TOKEN) to fetch stats.")
    p = load_profile()
    print(f"Fetching stats for {p['username']}…")
    d = collect(p["username"], token)
    for mode in ("dark", "light"):
        write_svg(f"stats-{mode}.svg", stats_svg(d, p, mode))
        write_svg(f"languages-{mode}.svg", langs_svg(d, p, mode))


if __name__ == "__main__":
    main()
