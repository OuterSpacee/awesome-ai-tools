"""Writes assets/banner.svg. Run from the repository root: python assets/make_banner.py [tool count]"""
import sys

count = sys.argv[1] if len(sys.argv) > 1 else "280+"
INK, TILE, LINE, TEXT, MUTED, AMBER = "#0D1117", "#161B22", "#30363D", "#F0F6FC", "#8B949E", "#F5A524"

# 24 x 24 line icons, one per group of categories
ICONS = [
    ("chat", '<path d="M4 5h16v11H10l-4.5 4v-4H4z"/>'),
    ("code", '<path d="M9 7l-5 5 5 5M15 7l5 5-5 5"/>'),
    ("image", '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="8.5" cy="10" r="1.5"/><path d="M21 16l-5-5-8 8"/>'),
    ("video", '<rect x="3" y="6" width="13" height="12" rx="2"/><path d="M16 10.5l5-3v9l-5-3z"/>'),
    ("audio", '<path d="M4 10v4M8 7v10M12 4v16M16 8v8M20 10v4"/>'),
    ("writing", '<path d="M4 20l1-4L16 5l3 3L8 19zM14 7l3 3"/>'),
    ("search", '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.6-4.6"/>'),
    ("productivity", '<path d="M4 7l2 2 3-4M12 7h8M4 16l2 2 3-4M12 16h8"/>'),
    ("agents", '<circle cx="6" cy="6" r="2.2"/><circle cx="18" cy="6" r="2.2"/><circle cx="12" cy="18" r="2.2"/><path d="M8.2 6h7.6M7 8l4 8M17 8l-4 8"/>'),
    ("data", '<ellipse cx="12" cy="6" rx="7" ry="3"/><path d="M5 6v12c0 1.7 3.1 3 7 3s7-1.3 7-3V6M5 12c0 1.7 3.1 3 7 3s7-1.3 7-3"/>'),
    ("security", '<path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6z"/><path d="M9 12l2 2 4-4"/>'),
    ("mcp", '<path d="M9 3v5M15 3v5M6 8h12v3a6 6 0 0 1-12 0zM12 17v4"/>'),
]
ACCENT = {"code", "agents", "mcp"}
W, H, S, GAP = 1280, 320, 64, 16
x0 = W - 64 - (6 * S + 5 * GAP)
y0 = (H - (2 * S + GAP)) // 2
tiles = []
for i, (name, body) in enumerate(ICONS):
    x, y = x0 + (i % 6) * (S + GAP), y0 + (i // 6) * (S + GAP)
    colour = AMBER if name in ACCENT else TEXT
    tiles.append(
        f'  <rect x="{x}" y="{y}" width="{S}" height="{S}" rx="14" fill="{TILE}" stroke="{LINE}"/>\n'
        f'  <g transform="translate({x + 16} {y + 16}) scale(1.3333)" fill="none" stroke="{colour}" stroke-width="1.6" '
        f'stroke-linecap="round" stroke-linejoin="round">{body}</g>'
    )
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Awesome AI Tools: {count} curated tools in 22 categories">
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="20" fill="{INK}" stroke="{LINE}"/>
  <g font-family="{FONT}">
    <text x="64" y="112" font-size="15" font-weight="600" letter-spacing="3" fill="{MUTED}">A CURATED LIST</text>
    <text x="62" y="178" font-size="62" font-weight="800" letter-spacing="-1.5" fill="{TEXT}">Awesome <tspan fill="{AMBER}">AI</tspan> Tools</text>
    <text x="64" y="224" font-size="22" fill="{MUTED}">{count} tools in 22 categories</text>
  </g>
{chr(10).join(tiles)}
</svg>
"""
open("assets/banner.svg", "w", encoding="utf-8", newline="\n").write(svg)
print("wrote assets/banner.svg,", len(svg), "bytes")
