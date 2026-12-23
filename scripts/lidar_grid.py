"""Draws an isometric LiDAR contribution rack grid from live GitHub data.
Standard library only. Each day is a warehouse rack column; peak days glow amber.
"""
import datetime as dt
import json
import os
import sys
import urllib.request

BG = "#0E141B"
BG_ALT = "#141C24"
BORDER = "#243240"
GRID = "#1B2733"
INK = "#F1F5F9"
MUTED = "#94A3B8"
ACCENT = "#2DD4BF"
ACCENT2 = "#F59E0B"
IS_DARK = True

L1 = "#1B4D4B" if IS_DARK else "#99F6E4"
L2 = "#1E756F" if IS_DARK else "#2DD4BF"
SIDE_L = "#132B30" if IS_DARK else "#0D9488"
SIDE_R = "#0D1E22" if IS_DARK else "#115E59"
PEAK_L = "#92400E" if IS_DARK else "#B45309"
PEAK_R = "#78350F" if IS_DARK else "#92400E"


def fetch_contributions(user: str, token: str) -> dict[str, int]:
    query = (
        "query($u:String!){user(login:$u){contributionsCollection{"
        "contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}"
    )
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": query, "variables": {"u": user}}).encode(),
        {"Authorization": f"bearer {token}", "User-Agent": user},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.load(resp)
    weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return {d["date"]: d["contributionCount"] for w in weeks for d in w["contributionDays"]}


def level_for(count: int) -> int:
    if count == 0:
        return 0
    if count <= 2:
        return 1
    if count <= 5:
        return 2
    if count <= 10:
        return 3
    return 4


def render(days: dict[str, int], today: dt.date) -> str:
    sunday = lambda d: d - dt.timedelta((d.weekday() + 1) % 7)
    start = sunday(today) - dt.timedelta(weeks=21)
    cols, rows = 22, 7
    u, v = 15.8, 7.9
    ox, oy = 250.0, 188.0

    def proj(a: float, b: float, z: float = 0.0) -> tuple[float, float]:
        return (ox + (a - b) * u, oy + (a + b) * v - z)

    def poly(pts: list[tuple[float, float]], fill: str, stroke: str = "none") -> str:
        d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "z"
        return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="0.6"/>'

    floor = poly(
        [proj(-0.5, -0.5), proj(cols - 0.5, -0.5), proj(cols - 0.5, rows - 0.5), proj(-0.5, rows - 0.5)],
        BG_ALT,
        BORDER,
    )

    blocks = []
    total = 0
    for w in range(cols):
        for d in range(rows):
            day = start + dt.timedelta(weeks=w, days=d)
            count = days.get(day.isoformat(), 0)
            total += count
            lvl = level_for(count)
            h = 2 if lvl == 0 else min(58, 6 + count * 3.8)
            p = 0.14
            top = [GRID, L1, L2, ACCENT, ACCENT2][lvl]
            sl = PEAK_L if lvl == 4 else (BG if lvl == 0 else SIDE_L)
            sr = PEAK_R if lvl == 4 else (BG if lvl == 0 else SIDE_R)

            b1, b2, b3 = proj(w + 1 - p, d + p, 0), proj(w + 1 - p, d + 1 - p, 0), proj(w + p, d + 1 - p, 0)
            t0, t1, t2, t3 = proj(w + p, d + p, h), proj(w + 1 - p, d + p, h), proj(w + 1 - p, d + 1 - p, h), proj(w + p, d + 1 - p, h)
            blocks.append(poly([b3, b2, t2, t3], sl) + poly([b2, b1, t1, t2], sr) + poly([t0, t1, t2, t3], top))

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 328" width="840" height="328" role="img">
  <title>LiDAR Contribution Rack Grid</title>
  <style>
    @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
    @keyframes scanBeam {{ 0%, 100% {{ transform: translateX(-110px); opacity: 0.15; }} 50% {{ transform: translateX(350px); opacity: 0.5; }} }}
    .beam {{ animation: scanBeam 7.5s ease-in-out infinite; }}
    text {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: 'SFMono-Regular', Consolas, Menlo, monospace; }}
  </style>
  <rect x="0.5" y="0.5" width="839" height="327" rx="14" fill="{BG}" stroke="{BORDER}"/>
  {floor}
  {''.join(blocks)}
  <line x1="250" y1="60" x2="365" y2="275" stroke="{ACCENT}" stroke-width="2" class="beam"/>
  <text x="34" y="44" fill="{INK}" font-size="20" font-weight="700">LiDAR Contribution Rack Grid</text>
  <text x="34" y="65" fill="{MUTED}" font-size="12">{total:,} contributions across the last 22 weeks</text>
  <text x="806" y="44" fill="{ACCENT}" font-size="10.5" text-anchor="end" class="mono">UPDATED {today.isoformat()}</text>
</svg>
"""


if __name__ == "__main__":
    out_path = sys.argv[1] if len(sys.argv) > 1 else "dist/lidar-grid.svg"
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    user = os.environ.get("GH_USER", "Rishabh-Kothari-tech")
    token = os.environ["GITHUB_TOKEN"]
    svg = render(fetch_contributions(user, token), dt.date.today())
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(svg)
