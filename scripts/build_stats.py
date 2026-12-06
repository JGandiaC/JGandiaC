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


LANGS = "languages(first:15, orderBy:{field:SIZE, direction:DESC}){ edges{ size node{ name color } } }"
REPO_FIELDS = f"nameWithOwner isFork stargazerCount owner{{ login }} {LANGS}"

# Own repositories plus every repository (org or third-party) the user has
# contributed to, so work done inside organizations is reflected too.
REPOS_Q = f"""
query($login:String!, $own:String, $contrib:String, $skipOwn:Boolean!, $skipContrib:Boolean!){{
  user(login:$login){{
    createdAt
    followers{{ totalCount }}
    repositories(ownerAffiliations:OWNER, first:100, after:$own) @skip(if:$skipOwn){{
      pageInfo{{ hasNextPage endCursor }}
      nodes{{ {REPO_FIELDS} }}
    }}
    repositoriesContributedTo(first:100, after:$contrib, includeUserRepositories:false,
      contributionTypes:[COMMIT, PULL_REQUEST, REPOSITORY, PULL_REQUEST_REVIEW, ISSUE]) @skip(if:$skipContrib){{
      pageInfo{{ hasNextPage endCursor }}
      nodes{{ {REPO_FIELDS} }}
    }}
  }}
}}"""

SEARCH_Q = """
query($all:String!, $merged:String!){
  all: search(query:$all, type:ISSUE, first:1){ issueCount }
  merged: search(query:$merged, type:ISSUE, first:1){ issueCount }
}"""


def rest_count(path: str, token: str) -> int:
    req = urllib.request.Request(
        f"https://api.github.com/{path}",
        headers={"Authorization": f"bearer {token}", "User-Agent": "profile-stats-bot",
                 "Accept": "application/vnd.github+json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r).get("total_count", 0)
    except Exception as exc:  # search API is best-effort
        print(f"  warn: {path}: {exc}")
        return 0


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
    seen: dict[str, dict] = {}
    own = contrib = None
    skip_own = skip_contrib = False
    created, followers = None, 0
    while not (skip_own and skip_contrib):
        u = gql(REPOS_Q, {"login": login, "own": own, "contrib": contrib,
                          "skipOwn": skip_own, "skipContrib": skip_contrib}, token)["user"]
        created, followers = u["createdAt"], u["followers"]["totalCount"]
        for key in ("repositories", "repositoriesContributedTo"):
            conn = u.get(key)
            if not conn:
                continue
            for n in conn["nodes"]:
                if not n["isFork"]:
                    seen[n["nameWithOwner"]] = n  # dedupe; names never reach the output
            more, cur = conn["pageInfo"]["hasNextPage"], conn["pageInfo"]["endCursor"]
            if key == "repositories":
                own, skip_own = cur, not more
            else:
                contrib, skip_contrib = cur, not more

    stars, langs, colors = 0, Counter(), {}
    org_repos = 0
    for n in seen.values():
        stars += n["stargazerCount"]
        org_repos += n["owner"]["login"].lower() != login.lower()
        for e in n["languages"]["edges"]:
            name = e["node"]["name"]
            if name in EXCLUDED_LANGS:
                continue
            langs[name] += e["size"]
            colors[name] = e["node"]["color"] or "#8b949e"
    repos = len(seen)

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

    # Search covers PRs in every org the token can see (contributionsCollection
    # hides most private-org PRs as "restricted").
    sr = gql(SEARCH_Q, {"all": f"author:{login} is:pr", "merged": f"author:{login} is:pr is:merged"}, token)
    prs = max(prs, sr["all"]["issueCount"])
    merged = sr["merged"]["issueCount"]
    commits = max(commits, rest_count(f"search/commits?q=author:{login}&per_page=1", token))

    today = now.date()
    cutoff = today - timedelta(days=364)
    last_year_total = sum(v for k, v in days.items() if date.fromisoformat(k) >= cutoff)

    return {
        "stars": stars,
        "repos": repos,
        "org_repos": org_repos,
        "merged": merged,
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
        ("Commits", d["commits"], "personal + org"),
        ("Pull Requests", d["prs"], f"{fmt(d['merged'])} merged"),
        ("Lenguajes", len(d["langs"]), "en producción"),
        ("Racha actual", cur, f"máx. {longest} días"),
        ("Repositorios", d["repos"], f"{d['org_repos']} en organización"),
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



# ------------------------------------------------------------ commit timestamps
def commit_times(login: str, token: str, pages: int = 10) -> list[datetime]:
    """Author dates (with the author's own UTC offset) of the latest ~1000 commits."""
    out: dict[str, datetime] = {}  # keyed by sha: same commit pushed to several repos counts once
    for page in range(1, pages + 1):
        req = urllib.request.Request(
            f"https://api.github.com/search/commits?q=author:{login}&sort=author-date&order=desc"
            f"&per_page=100&page={page}",
            headers={"Authorization": f"bearer {token}", "User-Agent": "profile-stats-bot",
                     "Accept": "application/vnd.github+json"},
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                items = json.load(r).get("items", [])
        except Exception as exc:
            print(f"  warn: commit search page {page}: {exc}")
            break
        for i in items:
            out[i["sha"]] = datetime.fromisoformat(i["commit"]["author"]["date"].replace("Z", "+00:00"))
        if len(items) < 100:
            break
    # Same author timestamp = same commit replayed (cherry-picks, history rewrites).
    return sorted(set(out.values()), reverse=True)


# ------------------------------------------------------------ activity calendar
def calendar_svg(d: dict, p: dict, mode: str) -> str:
    t = p["themes"][mode]
    a = t["accents"]
    cell, gap, left, top = 13, 3, 34, 28
    today = date.today()
    start = today - timedelta(days=today.weekday() + 7 * 52)  # Monday, 53 columns
    counts = [(start + timedelta(days=i), d["days"].get((start + timedelta(days=i)).isoformat(), 0))
              for i in range((today - start).days + 1)]
    nonzero = sorted(c for _, c in counts if c)
    q = [nonzero[int(len(nonzero) * f)] if nonzero else 1 for f in (0.25, 0.5, 0.75)]
    levels = [t["border"], a[0], a[1], a[2]]
    opac = [0.55, 0.35, 0.6, 0.85, 1.0]

    def level(c: int) -> int:
        return 0 if c == 0 else 1 + sum(c > x for x in q)

    cells, months, last_month = [], [], None
    for day, c in counts:
        col, row = (day - start).days // 7, day.weekday()
        x, y = left + col * (cell + gap), top + row * (cell + gap)
        lv = level(c)
        color = levels[min(lv, 3)] if lv < 4 else a[2]
        cells.append(
            f'<rect class="c" x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{color}" '
            f'fill-opacity="{opac[lv]}" style="animation-delay:{col * 0.035 + row * 0.02:.2f}s"/>'
        )
        if day.day <= 7 and day.weekday() == 0 and day.month != last_month:
            months.append(f'<text class="m" x="{x}" y="{top - 10}">{["ene","feb","mar","abr","may","jun","jul","ago","sep","oct","nov","dic"][day.month - 1]}</text>')
            last_month = day.month
    w = left + 53 * (cell + gap) + 4
    grid_h = 7 * (cell + gap)
    h = top + grid_h + 34
    days_lbl = "".join(f'<text class="m" x="0" y="{top + r * (cell + gap) + 10}">{l}</text>' for r, l in ((0, "lun"), (2, "mié"), (4, "vie")))
    legend_x = w - 5 * (cell + gap) - 70
    legend = "".join(
        f'<rect x="{legend_x + 34 + i * (cell + gap)}" y="{h - 20}" width="{cell}" height="{cell}" rx="3" '
        f'fill="{levels[min(i, 3)] if i < 4 else a[2]}" fill-opacity="{opac[i]}"/>' for i in range(5)
    )
    total = sum(c for _, c in counts)
    return f"""{svg_open(w, h, "Calendario de actividad")}
<defs>
  <linearGradient id="sweep" x1="0" x2="1" y1="0" y2="0">
    <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".18"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
  </linearGradient>
  <clipPath id="grid"><rect x="{left}" y="{top}" width="{w - left}" height="{grid_h}"/></clipPath>
</defs>
<style>
  .m{{font:500 10.5px {MONO};fill:{t["muted"]}}}
  .cap{{font:500 12px {MONO};fill:{t["muted"]}}}
  .c{{opacity:0;animation:pop .5s ease-out forwards}}
  .sw{{animation:sweep 7s ease-in-out 2.5s infinite}}
  @keyframes pop{{from{{opacity:0}}to{{opacity:1}}}}
  @keyframes sweep{{from{{transform:translateX(-160px)}}to{{transform:translateX({w + 160}px)}}}}
  @media (prefers-reduced-motion: reduce){{*{{animation:none!important}}.c{{opacity:1}}}}
</style>
{"".join(months)}{days_lbl}
{"".join(cells)}
<g clip-path="url(#grid)"><rect class="sw" x="0" y="{top}" width="140" height="{grid_h}" fill="url(#sweep)"/></g>
<text class="cap" x="{left}" y="{h - 9}">{fmt(total)} contribuciones en el último año · incluye trabajo privado</text>
<text class="m" x="{legend_x}" y="{h - 10}">menos</text>{legend}<text class="m" x="{legend_x + 34 + 5 * (cell + gap) + 4}" y="{h - 10}">más</text>
</svg>"""


# ------------------------------------------------------------------ punch card
def punchcard_svg(times: list[datetime], p: dict, mode: str) -> str:
    t = p["themes"][mode]
    a = t["accents"]
    # Count distinct active hours (date + hour) rather than raw commits, so a burst of
    # imported or rebased commits in one sitting doesn't dominate the picture.
    grid = [[0] * 24 for _ in range(7)]
    for day, hour in {(ts.date(), ts.hour) for ts in times}:
        grid[day.weekday()][hour] += 1
    peak = max(max(r) for r in grid) or 1
    left, top, cw, rh = 44, 30, 35, 30
    w = left + 24 * cw
    h = top + 7 * rh + 44
    names = ["lun", "mar", "mié", "jue", "vie", "sáb", "dom"]
    dots = []
    for r in range(7):
        for c in range(24):
            v = grid[r][c]
            if not v:
                dots.append(f'<circle cx="{left + c * cw + cw / 2}" cy="{top + r * rh + rh / 2}" r="1.5" fill="{t["border"]}"/>')
                continue
            rad = 3 + 10 * (v / peak) ** 0.6
            col = a[0] if v / peak < 0.4 else a[1] if v / peak < 0.75 else a[2]
            dots.append(
                f'<circle class="d" cx="{left + c * cw + cw / 2}" cy="{top + r * rh + rh / 2}" r="{rad:.1f}" fill="{col}" '
                f'fill-opacity="{0.35 + 0.65 * v / peak:.2f}" style="animation-delay:{c * 0.06 + r * 0.04:.2f}s"/>'
            )
    hours = "".join(f'<text class="m" x="{left + c * cw + cw / 2}" y="{top - 12}" text-anchor="middle">{c:02d}</text>' for c in range(0, 24, 3))
    rows = "".join(f'<text class="m" x="0" y="{top + r * rh + rh / 2 + 4}">{n}</text>' for r, n in enumerate(names))
    by_day = [sum(r) for r in grid]
    by_hour = [sum(grid[r][c] for r in range(7)) for c in range(24)]
    best_day = names[by_day.index(max(by_day))] if times else "-"
    best_hour = by_hour.index(max(by_hour)) if times else 0
    return f"""{svg_open(w, h, "Cuándo programo")}
<style>
  .m{{font:500 10.5px {MONO};fill:{t["muted"]}}}
  .cap{{font:500 12px {MONO};fill:{t["muted"]}}}
  .hl{{font:700 12px {MONO};fill:{t["fg"]}}}
  .d{{transform-box:fill-box;transform-origin:center;transform:scale(0);animation:grow .6s cubic-bezier(.2,.8,.2,1.4) forwards,breathe 4s ease-in-out 3s infinite}}
  @keyframes grow{{to{{transform:scale(1)}}}}
  @keyframes breathe{{0%,100%{{transform:scale(1)}}50%{{transform:scale(.82)}}}}
  @media (prefers-reduced-motion: reduce){{*{{animation:none!important}}.d{{transform:none}}}}
</style>
{hours}{rows}
{"".join(dots)}
<text class="cap" x="{left}" y="{h - 12}">{len(times)} commits recientes · día más activo <tspan class="hl">{best_day}</tspan> · hora pico <tspan class="hl">{best_hour:02d}:00–{(best_hour + 1) % 24:02d}:00</tspan></text>
</svg>"""


def main() -> None:
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if not token:
        sys.exit("Set GH_TOKEN (or GITHUB_TOKEN) to fetch stats.")
    p = load_profile()
    print(f"Fetching stats for {p['username']}…")
    d = collect(p["username"], token)
    times = commit_times(p["username"], token)
    for mode in ("dark", "light"):
        write_svg(f"calendar-{mode}.svg", calendar_svg(d, p, mode))
        write_svg(f"punchcard-{mode}.svg", punchcard_svg(times, p, mode))
        write_svg(f"stats-{mode}.svg", stats_svg(d, p, mode))
        write_svg(f"languages-{mode}.svg", langs_svg(d, p, mode))


if __name__ == "__main__":
    main()
