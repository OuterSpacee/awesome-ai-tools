"""Rebuilds the drawn parts of the README. Run from the repository root after editing the list:

    python scripts/build.py

It writes assets/banner.svg, one thin banner per section (assets/sections/) and the access
icons (assets/access/), turns the emoji shorthand in the Access column into those icons, and
refreshes every tool count. It only changes what is out of date, so running it twice is safe.

Shorthand accepted in the Access column of a new row (the script replaces it):
  U+1F7E2 green circle = free, U+1F4B0 money bag = free tier, U+1F4B5 banknote = paid,
  U+1F513 open lock = open source, U+1F310 globe = web, U+1F5A5 desktop = desktop app,
  U+2328 keyboard = command line.
"""
import math
import os
import re

REPO = "OuterSpacee/awesome-ai-tools"
INK, TILE, LINE, TEXT, MUTED, AMBER = "#0D1117", "#161B22", "#30363D", "#F0F6FC", "#8B949E", "#F5A524"
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"

# 24 x 24 line icons
I = {
    "chat": '<path d="M4 5h16v11H10l-4.5 4v-4H4z"/>',
    "code": '<path d="M9 7l-5 5 5 5M15 7l5 5-5 5"/>',
    "image": '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="8.5" cy="10" r="1.5"/><path d="M21 16l-5-5-8 8"/>',
    "video": '<rect x="3" y="6" width="13" height="12" rx="2"/><path d="M16 10.5l5-3v9l-5-3z"/>',
    "audio": '<path d="M4 10v4M8 7v10M12 4v16M16 8v8M20 10v4"/>',
    "pen": '<path d="M4 20l1-4L16 5l3 3L8 19zM14 7l3 3"/>',
    "search": '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.6-4.6"/>',
    "checklist": '<path d="M4 7l2 2 3-4M12 7h8M4 16l2 2 3-4M12 16h8"/>',
    "nodes": '<circle cx="6" cy="6" r="2.2"/><circle cx="18" cy="6" r="2.2"/><circle cx="12" cy="18" r="2.2"/><path d="M8.2 6h7.6M7 8l4 8M17 8l-4 8"/>',
    "flow": '<rect x="3" y="4" width="7" height="6" rx="1.5"/><rect x="14" y="14" width="7" height="6" rx="1.5"/><path d="M10 7h4.5a3 3 0 0 1 3 3v4"/>',
    "layers": '<path d="M12 3l9 4.5-9 4.5-9-4.5zM3 12l9 4.5 9-4.5M3 16.5l9 4.5 9-4.5"/>',
    "server": '<rect x="3" y="4" width="18" height="7" rx="2"/><rect x="3" y="13" width="18" height="7" rx="2"/><path d="M7 7.5h.01M7 16.5h.01"/>',
    "blocks": '<rect x="3" y="3" width="8" height="8" rx="1.5"/><rect x="13" y="3" width="8" height="8" rx="1.5"/><rect x="3" y="13" width="8" height="8" rx="1.5"/><path d="M17 14v6M14 17h6"/>',
    "database": '<ellipse cx="12" cy="6" rx="7" ry="3"/><path d="M5 6v12c0 1.7 3.1 3 7 3s7-1.3 7-3V6M5 12c0 1.7 3.1 3 7 3s7-1.3 7-3"/>',
    "plug": '<path d="M9 3v5M15 3v5M6 8h12v3a6 6 0 0 1-12 0zM12 17v4"/>',
    "layout": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M9 9v11"/>',
    "chart": '<path d="M4 4v16h16M8 16v-4M12 16V8M16 16v-6"/>',
    "shield": '<path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6z"/><path d="M9 12l2 2 4-4"/>',
    "home": '<path d="M4 11l8-7 8 7v9H4zM10 20v-6h4v6"/>',
    "cloud": '<path d="M7 18a4 4 0 0 1-.6-7.96A6 6 0 0 1 18 9.5a4.25 4.25 0 0 1 .5 8.5z"/>',
    "window": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M6.5 6.5h.01M9.5 6.5h.01"/>',
    "book": '<path d="M12 6c-2-1.5-4.5-2-8-2v14c3.5 0 6 .5 8 2 2-1.500 4.500-2 8-2V4c-3.500 0-6 .5-8 2zM12 6v14"/>',
    "unlock": '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 7.6-1.700"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.500 3 14.500 0 18M12 3c-3 3.500-3 14.500 0 18"/>',
    "monitor": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
    "terminal": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 10l3 2.500L7 15M12.500 15H17"/>',
}
SECTION_ICON = {
    "AI Chat & Assistants": "chat", "AI Coding Tools": "code", "AI Image Generation": "image",
    "AI Video Generation": "video", "AI Audio & Music": "audio", "AI Writing & Content": "pen",
    "AI Search Engines": "search", "AI Productivity": "checklist", "AI Agent Frameworks": "nodes",
    "AI Workflow Automation": "flow", "Open Source LLMs": "layers", "Model Serving & Inference": "server",
    "AI Development Frameworks": "blocks", "RAG & Vector Databases": "database", "MCP Servers & Tools": "plug",
    "AI Design & UI": "layout", "AI Data & Analytics": "chart", "AI Security": "shield",
    "Self-Hosted AI Solutions": "home", "AI APIs & Platforms": "cloud", "AI Browser Extensions": "window",
    "AI Learning Resources": "book",
}
GROUPS = [
    ("Everyday", ["AI Chat & Assistants", "AI Search Engines", "AI Productivity", "AI Writing & Content", "AI Browser Extensions"]),
    ("Creative", ["AI Image Generation", "AI Video Generation", "AI Audio & Music", "AI Design & UI"]),
    ("Coding and agents", ["AI Coding Tools", "AI Agent Frameworks", "MCP Servers & Tools", "AI Workflow Automation", "AI Development Frameworks"]),
    ("Models and infrastructure", ["Open Source LLMs", "Model Serving & Inference", "RAG & Vector Databases", "Self-Hosted AI Solutions", "AI APIs & Platforms"]),
    ("Data, safety, learning", ["AI Data & Analytics", "AI Security", "AI Learning Resources"]),
]
# shorthand, file name, label, kind, width in px
ACCESS = [
    ("\U0001F7E2", "free", "Free", "pill", 40, "#1F883D", "#FFFFFF"),
    ("\U0001F4B0", "free-tier", "Free tier", "pill", 64, AMBER, "#1F2328"),
    ("\U0001F4B5", "paid", "Paid", "pill", 40, "#6E7781", "#FFFFFF"),
    ("\U0001F513", "open-source", "Open source", "unlock", 20, None, None),
    ("\U0001F310", "web", "Web", "globe", 20, None, None),
    ("\U0001F5A5", "desktop", "Desktop", "monitor", 20, None, None),
    ("⌨", "cli", "CLI", "terminal", 20, None, None),
]
LEGEND_TEXT = {"open-source": "Open source", "web": "Web", "desktop": "Desktop app", "cli": "Command line"}


def anchor(name):
    """The anchor GitHub gives the heading '## name'."""
    return re.sub(r"[^a-z0-9 \-]", "", name.lower()).replace(" ", "-")


def write(path, text):
    if os.path.dirname(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
    old = open(path, encoding="utf-8").read() if os.path.isfile(path) else None
    if old != text:
        open(path, "w", encoding="utf-8", newline="\n").write(text)
        return 1
    return 0


def icon(name, colour, x, y, size, width=1.6):
    return (f'<g transform="translate({x} {y}) scale({size / 24:.4f})" fill="none" stroke="{colour}" stroke-width="{width}" '
            f'stroke-linecap="round" stroke-linejoin="round">{I[name]}</g>')


def main_banner(count):
    names = ["chat", "code", "image", "video", "audio", "pen", "search", "checklist", "nodes", "database", "shield", "plug"]
    accent = {"code", "nodes", "plug"}
    W, H, S, GAP = 1280, 320, 64, 16
    x0, y0 = W - 64 - (6 * S + 5 * GAP), (H - (2 * S + GAP)) // 2
    tiles = []
    for i, n in enumerate(names):
        x, y = x0 + (i % 6) * (S + GAP), y0 + (i // 6) * (S + GAP)
        tiles.append(f'  <rect x="{x}" y="{y}" width="{S}" height="{S}" rx="14" fill="{TILE}" stroke="{LINE}"/>\n  '
                     + icon(n, AMBER if n in accent else TEXT, x + 16, y + 16, 32, 1.6))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Awesome AI Tools: {count} curated tools in 22 categories">
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="20" fill="{INK}" stroke="{LINE}"/>
  <g font-family="{FONT}">
    <text x="64" y="112" font-size="15" font-weight="600" letter-spacing="3" fill="{MUTED}">A CURATED LIST</text>
    <text x="62" y="178" font-size="62" font-weight="800" letter-spacing="-1.5" fill="{TEXT}">Awesome <tspan fill="{AMBER}">AI</tspan> Tools</text>
    <text x="64" y="224" font-size="22" fill="{MUTED}">{count} tools in 22 categories</text>
  </g>
{chr(10).join(tiles)}
</svg>
"""


def section_banner(name, count):
    W, H = 720, 60
    noun = "tool" if count == 1 else "tools"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{name.replace('&', 'and')}: {count} {noun}">
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="12" fill="{INK}" stroke="{LINE}"/>
  <rect x="10" y="10" width="40" height="40" rx="10" fill="{TILE}" stroke="{LINE}"/>
  {icon(SECTION_ICON[name], AMBER, 19, 19, 22, 1.7)}
  <g font-family="{FONT}">
    <text x="64" y="38" font-size="23" font-weight="700" letter-spacing="-0.3" fill="{TEXT}">{name.replace('&', '&amp;')}</text>
    <text x="{W - 18}" y="36" font-size="13" text-anchor="end" fill="{MUTED}">{count} {noun}</text>
  </g>
</svg>
"""


def access_svg(label, kind, width, fill, ink):
    if kind == "pill":
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="20" viewBox="0 0 {width} 20" role="img" aria-label="{label}">'
                f'<rect width="{width}" height="20" rx="10" fill="{fill}"/>'
                f'<text x="{width / 2:g}" y="14" text-anchor="middle" font-family="Verdana, \'Segoe UI\', Helvetica, Arial, sans-serif" '
                f'font-size="11" font-weight="700" fill="{ink}">{label}</text></svg>\n')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" role="img" aria-label="{label}">'
            f'<g fill="none" stroke="#7D8590" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{I[kind]}</g></svg>\n')


def md_icon(file, label):
    return f"![{label}](assets/access/{file}.svg)"


def main():
    lines = open("README.md", encoding="utf-8").read().split("\n")
    names = [n for _, group in GROUPS for n in group]
    changed = 0

    # 1. section headers become an anchor plus a banner; count the rows of each section
    counts, sec, out = {}, None, []
    for line in lines:
        m = re.match(r'^<img src="assets/sections/[^"]+" alt="([^"]+)"', line)
        if line.startswith("## ") and line[3:].strip() in names:
            sec = line[3:].strip()
            out.append(f'<a name="{anchor(sec)}"></a>')
            out.append(f'<img src="assets/sections/{anchor(sec)}.svg" alt="{sec}" width="100%">')
            continue
        if m:
            sec = m.group(1)
        elif line.startswith("## "):
            sec = None
        if sec and line.startswith("| ["):
            # 2. emoji shorthand in a row becomes the drawn icons
            for emoji, file, label, *_ in ACCESS:
                line = line.replace(emoji + "️", md_icon(file, label)).replace(emoji, md_icon(file, label))
            counts[sec] = counts.get(sec, 0) + 1
        out.append(line)
    assert sorted(counts) == sorted(names), sorted(set(names) ^ set(counts))
    text = "\n".join(out)
    total = sum(counts.values())
    shown = f"{total // 10 * 10}+"

    # 3. the widest Access cell decides how far the header is padded, so icons never wrap
    widths = {md_icon(f, lab): w for _, f, lab, _, w, *_ in ACCESS}
    widest = 0
    for line in out:
        if line.startswith("| ["):
            cell = line.rstrip().rstrip("|").split(" | ")[-1]
            found = [widths[t] for t in re.findall(r"!\[[^\]]+\]\(assets/access/[a-z\-]+\.svg\)", cell)]
            if found:
                widest = max(widest, sum(found) + 5 * (len(found) - 1))
    pad = "&nbsp;" * max(0, math.ceil((widest - 46) / 4.4) + 2)
    text = re.sub(r"^\| Tool \| Description \| Access(?:&nbsp;)* \|$", f"| Tool | Description | Access{pad} |", text, flags=re.M)

    # 4. legend, contents grid, counts in the header
    # the three price pills carry their own words; the four line icons get a label
    legend = " &nbsp;&nbsp; ".join(
        f'<img src="assets/access/{f}.svg" alt="{lab}" align="absmiddle">' + ("" if kind == "pill" else " " + LEGEND_TEXT[f])
        for _, f, lab, kind, *_ in ACCESS)
    text, n = re.subn(r"^(?:\U0001F7E2 |!\[Free\]\(assets/access/free\.svg\)|<img src=\"assets/access/free\.svg\").*$",
                      lambda m: legend, text, count=1, flags=re.M)
    assert n == 1, "legend line not found"
    rows = "\n".join("| **" + g + "** | " + " · ".join(
        f"[{x[3:] if x.startswith('AI ') else x}](#{anchor(x)}) `{counts[x]}`" for x in group) + " |" for g, group in GROUPS)
    text, n = re.subn(r"(\| Area \| Categories \|\n\|---\|---\|\n)(?:\| \*\*.*\n)+", lambda m: m.group(1) + rows + "\n", text, count=1)
    assert n == 1, "contents grid not found"
    text = re.sub(r"(alt=\"Awesome AI Tools: )\d+\+", lambda m: m.group(1) + shown, text)
    text = re.sub(r"(badge/tools-)\d+\+", lambda m: m.group(1) + shown, text)

    # 5. drawings
    changed += write("assets/banner.svg", main_banner(shown))
    for name in names:
        changed += write(f"assets/sections/{anchor(name)}.svg", section_banner(name, counts[name]))
    for _, file, label, kind, width, fill, ink in ACCESS:
        changed += write(f"assets/access/{file}.svg", access_svg(label, kind, width, fill, ink))
    changed += write("README.md", text)
    print(f"{total} tools in {len(names)} sections; files rewritten: {changed}")


if __name__ == "__main__":
    main()
