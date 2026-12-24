"""Draws an auto-framed panoramic isometric LiDAR contribution rack grid from live GitHub data.
Standard library only. Never clips below the card border and zooms cleanly to active weeks.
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

SLAB_L = "#0B1016" if IS_DARK else "#C9C2B3"
SLAB_F = "#080C11" if IS_DARK else "#B8B09F"
SHELF_LINE = "rgba(14,20,27,0.45)" if IS_DARK else "rgba(255,255,255,0.45)"

# (top, left, front, rim) per activity level 0..4
PALETTE = (
    [
        (GRID, "#121B24", "#0F161E", BORDER),
        ("#1E5A57", "#133838", "#0F2A2A", "#2C7A76"),
        ("#218A82", "#145854", "#0F3F3D", "#38B2A8"),
        (ACCENT, "#167D73", "#115852", "#99F6E4"),
        (ACCENT2, "#B45309", "#78350F", "#FDE68A"),
    ]
    if IS_DARK
    else [
        (GRID, "#E2DDD1", "#D4CEC0", BORDER),
        ("#99F6E4", "#5EEAD4", "#2DD4BF", "#5EEAD4"),
        ("#2DD4BF", "#14B8A6", "#0D9488", "#5EEAD4"),
        (ACCENT, "#0F766E", "#115E59", "#5EEAD4"),
        (ACCENT2, "#D97706", "#92400E", "#FCD34D"),
    ]
)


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
    active_dates = sorted(d for d, c in days.items() if c > 0)
    if active_dates:
        first_active = sunday(dt.date.fromisoformat(active_dates[0]))
        earliest_allowed = sunday(today) - dt.timedelta(weeks=21)
        latest_start = sunday(today) - dt.timedelta(weeks=11)
        # Auto-frame to active weeks with 2 weeks lead-in (min 12 weeks, max 22 weeks)
        start = min(latest_start, max(earliest_allowed, first_active - dt.timedelta(weeks=2)))
    else:
        start = sunday(today) - dt.timedelta(weeks=11)

    cols = max(12, min(22, (sunday(today) - start).days // 7 + 1))
    rows = 7
    max_bar_h = 58.0
    slab_drop = 10.0

    # Sleek panoramic isometric projection mathematically centered inside 840x340
    wx, wy = 1.0, -0.12
    dx, dy = -0.50, 0.20
    corners = [(0, 0), (cols, 0), (cols, rows), (0, rows)]
    xs = [w * wx + d * dx for w, d in corners]
    ys = [w * wy + d * dy for w, d in corners]
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)

    safe_left, safe_right = 46.0, 794.0
    safe_top, safe_bottom = 86.0, 286.0
    avail_w = safe_right - safe_left
    avail_h = safe_bottom - safe_top - max_bar_h - slab_drop
    scale = min(46.0, avail_w / (max_x - min_x), avail_h / (max_y - min_y))

    content_w = (max_x - min_x) * scale
    content_h = (max_y - min_y) * scale + max_bar_h + slab_drop
    ox = safe_left + (avail_w - content_w) / 2.0 - min_x * scale
    oy = safe_top + (safe_bottom - safe_top - content_h) / 2.0 + max_bar_h - min_y * scale

    def proj(w: float, d: float, z: float = 0.0) -> tuple[float, float]:
        return (ox + (w * wx + d * dx) * scale, oy + (w * wy + d * dy) * scale - z)

    def poly(pts: list[tuple[float, float]], fill: str, stroke: str = "none", sw: float = 0.6) -> str:
        path = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "z"
        return f'<path d="{path}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

    pad = 0.32
    f0, f1, f2, f3 = proj(-pad, -pad, 0), proj(cols + pad, -pad, 0), proj(cols + pad, rows + pad, 0), proj(-pad, rows + pad, 0)
    s0, s2, s3 = proj(-pad, -pad, -slab_drop), proj(cols + pad, rows + pad, -slab_drop), proj(-pad, rows + pad, -slab_drop)

    slab_left = poly([s0, s3, f3, f0], SLAB_L, BORDER, 0.7)
    slab_front = poly([s3, s2, f2, f3], SLAB_F, BORDER, 0.7)
    floor = poly([f0, f1, f2, f3], BG_ALT, BORDER, 0.9)

    blocks: list[str] = []
    total = 0
    active_days = 0
    peak = 0
    cell_pad = 0.13

    # Exact painter's algorithm: back-to-front (w: cols-1 -> 0, d: 0 -> rows-1)
    for w in range(cols - 1, -1, -1):
        for d in range(rows):
            day = start + dt.timedelta(weeks=w, days=d)
            count = days.get(day.isoformat(), 0)
            total += count
            if count > 0:
                active_days += 1
            if count > peak:
                peak = count

    max_count = max(1, peak)
    for w in range(cols - 1, -1, -1):
        for d in range(rows):
            day = start + dt.timedelta(weeks=w, days=d)
            count = days.get(day.isoformat(), 0)
            lvl = level_for(count)
            # Smooth height curve normalized to peak so every rack stays <= 58px
            h = 2.0 if lvl == 0 else min(max_bar_h, 7.0 + (count / max_count) * (max_bar_h - 7.0))
            top_c, left_c, front_c, rim_c = PALETTE[lvl]

            b0 = proj(w + cell_pad, d + cell_pad, 0)
            b2 = proj(w + 1 - cell_pad, d + 1 - cell_pad, 0)
            b3 = proj(w + cell_pad, d + 1 - cell_pad, 0)
            t0 = proj(w + cell_pad, d + cell_pad, h)
            t1 = proj(w + 1 - cell_pad, d + cell_pad, h)
            t2 = proj(w + 1 - cell_pad, d + 1 - cell_pad, h)
            t3 = proj(w + cell_pad, d + 1 - cell_pad, h)

            shelves = ""
            if lvl >= 2 and h > 16:
                sh = 10.0
                while sh < h - 4:
                    l0, l3, l2 = proj(w + cell_pad, d + cell_pad, sh), proj(w + cell_pad, d + 1 - cell_pad, sh), proj(w + 1 - cell_pad, d + 1 - cell_pad, sh)
                    shelves += f'<path d="M{l0[0]:.1f} {l0[1]:.1f}L{l3[0]:.1f} {l3[1]:.1f}L{l2[0]:.1f} {l2[1]:.1f}" fill="none" stroke="{SHELF_LINE}" stroke-width="0.7"/>'
                    sh += 9.0

            blocks.append(
                poly([b0, b3, t3, t0], left_c)
                + poly([b3, b2, t2, t3], front_c)
                + shelves
                + poly([t0, t1, t2, t3], top_c, rim_c if lvl == 4 else "none", 0.7 if lvl == 4 else 0)
            )

    bl, br = proj(0, -pad, 0), proj(0, rows + pad, 0)
    tl, tr = proj(0, -pad, max_bar_h + 8), proj(0, rows + pad, max_bar_h + 8)
    dx_sweep = cols * wx * scale
    dy_sweep = cols * wy * scale

    clip_poly = [
        proj(-pad, -pad, max_bar_h + 10),
        proj(cols + pad, -pad, max_bar_h + 10),
        proj(cols + pad, rows + pad, max_bar_h + 10),
        proj(cols + pad, rows + pad, -slab_drop),
        proj(-pad, rows + pad, -slab_drop),
        proj(-pad, -pad, -slab_drop),
    ]

    swatches = "".join(
        f'<rect x="{70 + i * 16}" y="307" width="12" height="10" rx="2" fill="{PALETTE[i][0]}"/>'
        for i in range(5)
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 340" width="840" height="340" role="img">
  <title>LiDAR Contribution Rack Grid</title>
  <style>
    @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
    @keyframes scanSweep {{
      0%, 100% {{ transform: translate(0px, 0px); opacity: 0.75; }}
      50% {{ transform: translate({dx_sweep:.1f}px, {dy_sweep:.1f}px); opacity: 0.9; }}
    }}
    .lidar-plane {{ animation: scanSweep 6.8s ease-in-out infinite; }}
    text {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: 'SFMono-Regular', Consolas, Menlo, monospace; }}
  </style>
  <rect x="0.5" y="0.5" width="839" height="339" rx="14" fill="{BG}" stroke="{BORDER}"/>
  <defs>
    <clipPath id="rack-env">{poly(clip_poly, "#fff")}</clipPath>
    <linearGradient id="scan-grad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{ACCENT}" stop-opacity="0"/>
      <stop offset="60%" stop-color="{ACCENT}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="{ACCENT}" stop-opacity="0.55"/>
    </linearGradient>
  </defs>
  <text x="34" y="42" fill="{INK}" font-size="20" font-weight="700" letter-spacing="-0.015em">LiDAR Contribution Rack Grid</text>
  <text x="34" y="62" fill="{MUTED}" font-size="12">{total:,} contributions · {active_days} active days · peak {peak} ({cols} weeks)</text>
  <text x="806" y="42" fill="{ACCENT}" font-size="10.5" text-anchor="end" class="mono">UPDATED {today.isoformat()}</text>
  <g clip-path="url(#rack-env)">
    {slab_left}{slab_front}{floor}
    {''.join(blocks)}
    <g class="lidar-plane">
      {poly([tl, tr, br, bl], "url(#scan-grad)")}
      <line x1="{bl[0]:.1f}" y1="{bl[1]:.1f}" x2="{br[0]:.1f}" y2="{br[1]:.1f}" stroke="{ACCENT}" stroke-width="2" stroke-linecap="round"/>
    </g>
  </g>
  <text x="34" y="316" fill="{MUTED}" font-size="10.5" class="mono">Less</text>
  {swatches}
  <text x="156" y="316" fill="{MUTED}" font-size="10.5" class="mono">More (amber = peak day)</text>
  <text x="806" y="316" fill="{MUTED}" font-size="10.5" text-anchor="end" class="mono">scripts/lidar_grid.py</text>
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
