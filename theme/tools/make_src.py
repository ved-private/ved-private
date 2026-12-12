#!/usr/bin/env python3
"""Draws the artwork in theme/src/*.svg.  Run:  python3 theme/tools/make_src.py

Colour roles (build.py recolours these for every theme, so keep to this palette):
  ACC  main accent        ACC2 deeper accent      BG / BG2  warm blacks
  TXT  light text         MUT / DIM  muted text
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from typeset import Svg, num  # noqa: E402

OUT = pathlib.Path(__file__).resolve().parent.parent / "src"
ACC, ACC2, ACC3 = "#ff1e3c", "#8d0f1c", "#4a0a14"
BG, BG2 = "#0a0204", "#14060a"
TXT, MUT, DIM = "#f3dde0", "#b3949a", "#7d5d63"
W = 1000


def diamond(x, y, r, fill, opacity=None, cls=None):
    o = f' opacity="{opacity}"' if opacity is not None else ""
    c = f' class="{cls}"' if cls else ""
    return (f'<path d="M{num(x)} {num(y - r)}L{num(x + r)} {num(y)}L{num(x)} {num(y + r)}L{num(x - r)} {num(y)}Z" '
            f'fill="{fill}"{o}{c}/>')


def hline(x1, x2, y, stroke=TXT, op=0.18, w=1):
    return f'<path d="M{num(x1)} {num(y)}H{num(x2)}" stroke="{stroke}" stroke-opacity="{op}" stroke-width="{w}" fill="none"/>'


def vline(x, y1, y2, stroke=TXT, op=0.18, w=1):
    return f'<path d="M{num(x)} {num(y1)}V{num(y2)}" stroke="{stroke}" stroke-opacity="{op}" stroke-width="{w}" fill="none"/>'


def arrow(x, y, size, stroke, w=2, up=False):
    """small arrow, → or ↗ , drawn with a stroke"""
    if up:
        return (f'<path d="M{num(x)} {num(y)}L{num(x + size)} {num(y - size)}M{num(x + size * .15)} {num(y - size)}'
                f'H{num(x + size)}V{num(y - size * .15)}" stroke="{stroke}" stroke-width="{w}" fill="none" '
                'stroke-linecap="round" stroke-linejoin="round"/>')
    return (f'<path d="M{num(x)} {num(y)}H{num(x + size)}M{num(x + size * .6)} {num(y - size * .4)}'
            f'L{num(x + size)} {num(y)}L{num(x + size * .6)} {num(y + size * .4)}" stroke="{stroke}" stroke-width="{w}" '
            'fill="none" stroke-linecap="round" stroke-linejoin="round"/>')


def panel(s, h, frame=True):
    s.add(f'<rect width="{W}" height="{h}" fill="{BG}"/>')
    s.add(f'<rect x=".5" y=".5" width="{W - 1}" height="{h - 1}" fill="none" stroke="{TXT}" stroke-opacity=".16"/>')


def section_label(s, y, n, title, total="04", x=64):
    """the small running head every section starts with"""
    s.add(diamond(x + 5, y - 5, 5, ACC))
    tw = s.width("sansb", title, 14, 0.34)
    s.add(s.text("sansb", title, x + 24, y, 14, TXT, track=0.34))
    s.add(hline(x + 24 + tw + 22, W - x - 78, y - 5, op=0.2))
    s.add(s.text("sansm", f"{n} / {total}", W - x, y, 13, DIM, anchor="end", track=0.2))


# ------------------------------------------------------------------ HERO
def hero():
    H = 500
    s = Svg(W, H, "Vedraj Doifode. 2nd-year CSE student at RBU Nagpur. Built fast, shipped faster.")
    s.css += [
        ".rise{animation:rise 1.1s cubic-bezier(.2,.7,.2,1) backwards}",
        "@keyframes rise{from{opacity:0;transform:translateY(14px)}}",
        ".d1{animation-delay:.1s}.d2{animation-delay:.3s}.d3{animation-delay:.5s}.d4{animation-delay:.7s}",
        ".fade{animation:fade 1.6s ease-out backwards}@keyframes fade{from{opacity:0}}",
        ".breathe{animation:breathe 7s ease-in-out infinite}@keyframes breathe{0%,100%{opacity:.8}50%{opacity:1}}",
        ".pulse{animation:pulse 2.4s ease-in-out infinite}@keyframes pulse{0%,100%{opacity:1}50%{opacity:.25}}",
        ".glint{animation:glint 9s ease-in-out 2s infinite}",
        "@keyframes glint{0%,55%{transform:translateX(-340px)}100%{transform:translateX(640px)}}",
    ]
    s.defs += [
        f'<radialGradient id="gMoon" cx=".34" cy=".3" r=".95"><stop offset="0" stop-color="#ff2c47"/>'
        f'<stop offset=".5" stop-color="#d9142f"/><stop offset="1" stop-color="#7a0c18"/></radialGradient>',
        f'<radialGradient id="gHalo" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{ACC}" stop-opacity=".38"/>'
        f'<stop offset=".5" stop-color="{ACC}" stop-opacity=".1"/><stop offset="1" stop-color="{ACC}" stop-opacity="0"/>'
        '</radialGradient>',
        f'<linearGradient id="gGlint" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffffff" stop-opacity="0"/>'
        '<stop offset=".5" stop-color="#ffffff" stop-opacity=".55"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/>'
        '</linearGradient>',
        f'<linearGradient id="gFloor" x1="0" y1="0" x2="0" y2="1"><stop offset=".55" stop-color="{ACC}" stop-opacity="0"/>'
        f'<stop offset="1" stop-color="{ACC}" stop-opacity=".1"/></linearGradient>',
    ]
    s.add(f'<rect width="{W}" height="{H}" fill="{BG}"/>')
    s.add(f'<rect width="{W}" height="{H}" fill="url(#gFloor)"/>')
    # moon + halo + orbits
    mx, my, mr = 770, 248, 100
    s.add(f'<circle class="breathe" cx="{mx}" cy="{my}" r="260" fill="url(#gHalo)"/>')
    s.add(f'<g class="fade"><circle cx="{mx}" cy="{my}" r="150" fill="none" stroke="{TXT}" stroke-opacity=".22"/>'
          f'<circle cx="{mx}" cy="{my}" r="190" fill="none" stroke="{TXT}" stroke-opacity=".1" stroke-dasharray="2 7"/></g>')
    s.add(f'<circle class="fade" cx="{mx}" cy="{my}" r="{mr}" fill="url(#gMoon)"/>')
    s.add(f'<circle cx="{mx}" cy="{my}" r="{mr}" fill="none" stroke="{TXT}" stroke-opacity=".28"/>')
    s.add(f'<g><animateTransform attributeName="transform" type="rotate" from="0 {mx} {my}" to="360 {mx} {my}" dur="48s" repeatCount="indefinite"/>'
          f'<circle cx="{mx}" cy="{my - 150}" r="5" fill="{TXT}"/><circle cx="{mx}" cy="{my - 150}" r="12" fill="{TXT}" fill-opacity=".12"/></g>')
    s.add(f'<g><animateTransform attributeName="transform" type="rotate" from="360 {mx} {my}" to="0 {mx} {my}" dur="90s" repeatCount="indefinite"/>'
          f'<circle cx="{mx + 190}" cy="{my}" r="3" fill="{ACC}"/></g>')
    s.add(s.text("sansm", "21.1458° N  ·  79.0882° E", mx, 452, 13, MUT, anchor="middle", track=0.24))

    # frame
    s.add(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" fill="none" stroke="{TXT}" stroke-opacity=".2"/>')
    s.add(f'<rect class="fade" x="16.5" y="16.5" width="{W - 33}" height="{H - 33}" fill="none" stroke="{ACC}" stroke-opacity=".55"/>')
    for cx, cy in ((16.5, 16.5), (W - 16.5, 16.5), (16.5, H - 16.5), (W - 16.5, H - 16.5)):
        s.add(diamond(cx, cy, 5.5, ACC))

    # top labels
    s.add(s.text("sansm", "2ND-YEAR CSE  ·  RBU NAGPUR", 78, 74, 13, TXT, track=0.3))
    ow = s.width("sansm", "OPEN TO COLLABORATE", 13, 0.3)
    s.add(f'<circle class="pulse" cx="{W - 78 - ow - 18}" cy="69.5" r="4" fill="{ACC}"/>')
    s.add(s.text("sansm", "OPEN TO COLLABORATE", W - 78, 74, 13, MUT, anchor="end", track=0.3))
    # greeting + name
    s.add(s.text("serifi", "Hi, I’m", 80, 146, 34, ACC, cls="rise d1"))
    s.add('<g class="rise d2">' + s.text("serif", "Vedraj", 72, 262, 140, TXT) + "</g>")
    s.add('<g class="rise d3">' + s.text("serifi", "Doifode", 72, 376, 140, TXT) + "</g>")
    s.defs.append(f'<mask id="mName" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><g fill="#fff">'
                  + s.text("serif", "Vedraj", 72, 262, 140, "#fff") + s.text("serifi", "Doifode", 72, 376, 140, "#fff")
                  + "</g></mask>")
    s.add('<g mask="url(#mName)"><g transform="skewX(-18)"><rect class="glint" x="0" y="120" width="200" height="290" '
          'fill="url(#gGlint)" opacity=".7"/></g></g>')
    # tagline
    s.add(diamond(86, 442, 5, ACC))
    s.add(s.text("serifi", "Built fast. Shipped faster.", 104, 450, 27, MUT, cls="rise d4"))
    return s



RISE = [
    ".rise{animation:rise 1s cubic-bezier(.2,.7,.2,1) backwards}",
    "@keyframes rise{from{opacity:0;transform:translateY(12px)}}",
    ".d1{animation-delay:.05s}.d2{animation-delay:.15s}.d3{animation-delay:.25s}.d4{animation-delay:.35s}",
    ".d5{animation-delay:.45s}.d6{animation-delay:.55s}",
]


def runs(s, x, y, size, parts, anchor="start"):
    """one line made of several styled pieces: parts = [(font, text, fill), ...]"""
    widths = [s.width(f, t, size) for f, t, _ in parts]
    gaps = [s.width("serif", " ", size) * 0 for _ in parts]
    total = sum(widths)
    cur = x - (total / 2 if anchor == "middle" else 0)
    out = []
    for (f, t, c), w in zip(parts, widths):
        out.append(s.text(f, t, cur, y, size, c))
        cur += w
    return "".join(out)


# ------------------------------------------------------------------ ABOUT
def about():
    H = 600
    s = Svg(W, H, "About. I build projects alongside coursework, then ship them for real, fast. Ideas in, live links out. "
                  "Studying B.Tech CSE at Ramdeobaba University, Nagpur. Building Figma designs into Next.js apps. "
                  "Into design systems, motion and helpful AI. Next: designer-developer, learning with builders at GDG RBU.")
    s.css += RISE
    panel(s, H)
    section_label(s, 62, "01", "ABOUT")
    s.add('<g class="rise d1">' + s.text("serif", "I build projects alongside coursework,", 64, 150, 46, TXT) + "</g>")
    sp = " "
    line2 = runs(s, 64, 206, 46, [("serif", "then ", TXT), ("serifi", "ship them for real", ACC), ("serif", ", fast.", TXT)])
    s.add('<g class="rise d2">' + line2 + "</g>")
    s.add('<g class="rise d3">' + s.text("serifi", "Ideas in, live links out.", 64, 262, 28, MUT) + "</g>")

    top, rh = 304, 124
    s.add(hline(64, W - 64, top, op=0.2))
    s.add(hline(64, W - 64, top + rh, op=0.14))
    s.add(hline(64, W - 64, top + 2 * rh, op=0.2))
    s.add(vline(500, top + 18, top + 2 * rh - 18, op=0.14))
    facts = [
        ("STUDYING", "B.Tech CSE", "Ramdeobaba University, Nagpur"),
        ("BUILDING", "Figma to Next.js", "Design the screen, then ship it live"),
        ("INTO", "Systems and motion", "Design systems, plus AI that makes apps more helpful"),
        ("NEXT", "Designer-developer", "Learning with builders at GDG RBU"),
    ]
    for i, (lab, title, desc) in enumerate(facts):
        col, row = i % 2, i // 2
        x = 64 + 28 * col + col * 436 if col == 0 else 500 + 36
        x = 64 if col == 0 else 536
        y0 = top + row * rh
        cell = [diamond(x + 4, y0 + 36, 4, ACC),
                s.text("sansb", lab, x + 18, y0 + 41, 12, MUT, track=0.3),
                s.text("serif", title, x, y0 + 80, 36, TXT)]
        for j, ln in enumerate(s.wrap("sans", desc, 16, 414)):
            cell.append(s.text("sans", ln, x, y0 + 106 + j * 22, 16, MUT))
        s.add(f'<g class="rise d{3 + i}">' + "".join(cell) + "</g>")
    return s


# ------------------------------------------------------------------ MOTTO
def motto():
    H = 310
    s = Svg(W, H, "Build. Learn. Ship. Idea to prototype, no tutorial hell. Labs, certs, docs, fundamentals first. "
                  "Live links only. If it isn't deployed, it isn't done.")
    s.css += RISE + [
        ".on{opacity:0;animation:on 9s ease-in-out infinite}",
        "@keyframes on{0%{opacity:0}5%,30%{opacity:1}36%{opacity:0}100%{opacity:0}}",
        ".o2{animation-delay:3s}.o3{animation-delay:6s}",
    ]
    panel(s, H)
    cols = [
        ("Build.", "Idea", "prototype", "No tutorial hell"),
        ("Learn.", None, "Labs  ·  Certs  ·  Docs", "Fundamentals first"),
        ("Ship.", None, "Live links only", "If it isn’t deployed, it isn’t done"),
    ]
    for i, (word, arrow_l, c1, c2) in enumerate(cols):
        cx = 500 + (i - 1) * 300
        base = s.text("serif", word, cx, 134, 92, TXT, anchor="middle")
        hot = s.text("serif", word, cx, 134, 92, ACC, anchor="middle")
        s.add(f'<g class="rise d{i + 1}">{base}{hline(cx - 22, cx + 22, 160, op=0.3, w=2)}</g>')
        s.add(f'<g class="on o{i + 1}">{hot}{hline(cx - 22, cx + 22, 160, stroke=ACC, op=1, w=2)}</g>')
        if arrow_l:
            wl = s.width("sans", arrow_l, 17)
            wr = s.width("sans", c1, 17)
            tot = wl + 44 + wr
            x0 = cx - tot / 2
            s.add(f'<g class="rise d{i + 3}">' + s.text("sans", arrow_l, x0, 198, 17, TXT) + arrow(x0 + wl + 12, 192.5, 20, ACC, 1.6)
                  + s.text("sans", c1, x0 + wl + 44, 198, 17, TXT) + "</g>")
        else:
            s.add(f'<g class="rise d{i + 3}">' + s.text("sans", c1, cx, 198, 17, TXT, anchor="middle") + "</g>")
        s.add(f'<g class="rise d{i + 3}">' + s.text("sans", c2, cx, 224, 16, DIM if False else MUT, anchor="middle", opacity=0.85) + "</g>")
    for x in (350, 650):
        s.add(vline(x, 54, 236, op=0.14))
    s.add(hline(64, W - 64, 258, op=0.14))
    code = "while (alive) { build(); learn(); ship(); }"
    s.add(s.text("mono", code, 500, 292, 14, MUT, anchor="middle", track=0.04, opacity=0.6))
    return s


# ------------------------------------------------------------------ STACK
def stack():
    cols = [
        ("LANGUAGES", ["Python", "JavaScript", "TypeScript", "SQL", "HTML", "CSS"]),
        ("FRAMEWORKS", ["React", "Next.js", "Vite", "Pandas", "Streamlit", "Leaflet"]),
        ("PLATFORMS & TOOLS", ["Firebase", "Vercel", "Google Cloud", "SAP S/4HANA", "Git"]),
    ]
    pitch, y1 = 44, 202
    H = y1 + pitch * 5 + 56
    s = Svg(W, H, "Stack. Languages: Python, JavaScript, TypeScript, SQL, HTML, CSS. Frameworks: React, Next.js, Vite, "
                  "Pandas, Streamlit, Leaflet. Platforms and tools: Firebase, Vercel, Google Cloud, SAP S/4HANA, Git.")
    s.css += RISE
    panel(s, H)
    section_label(s, 62, "02", "STACK")
    xs = [64, 368, 672]
    for ci, ((lab, items), x) in enumerate(zip(cols, xs)):
        s.add(f'<g class="rise d{ci + 1}">' + diamond(x + 4, 124, 4, ACC) + s.text("sansb", lab, x + 18, 129, 12, MUT, track=0.3)
              + hline(x, x + 264, 150, op=0.2) + "</g>")
        for j, it in enumerate(items):
            s.add(f'<g class="rise d{min(ci + j + 1, 6)}">' + s.text("serif", it, x, y1 + j * pitch, 34, TXT) + "</g>")
    for x in (348, 652):
        s.add(vline(x, 108, H - 44, op=0.14))
    return s


# ------------------------------------------------------------------ THEME heading
def theme_head():
    H = 214
    s = Svg(W, H, "Theme. Make it yours. Pick a colour below and this page recolours itself.")
    s.css += RISE
    panel(s, H)
    section_label(s, 62, "03", "THEME")
    s.add('<g class="rise d1">' + runs(s, 64, 138, 52, [("serif", "Make it ", TXT), ("serifi", "yours.", ACC)]) + "</g>")
    s.add('<g class="rise d2">' + s.text("sans", "Pick a colour below and the whole page follows.", 64, 182, 17, MUT) + "</g>")
    return s


# ------------------------------------------------------------------ CONNECT
def connect():
    H = 340
    s = Svg(W, H, "Connect. Let's build something. Open to collaborate. Say hello on LinkedIn.")
    s.css += RISE + [
        ".spin{transform-box:fill-box;transform-origin:center;animation:spin 40s linear infinite}",
        "@keyframes spin{to{transform:rotate(360deg)}}",
    ]
    panel(s, H)
    section_label(s, 62, "04", "CONNECT")
    s.add('<g class="rise d1">' + s.text("serif", "Let’s build", 64, 168, 78, TXT) + "</g>")
    s.add('<g class="rise d2">' + s.text("serifi", "something.", 64, 250, 78, ACC) + "</g>")
    s.add('<g class="rise d3">' + s.text("sans", "Open to collaborate. Say hello on LinkedIn.", 64, 300, 17, MUT) + "</g>")
    cx, cy, r = 800, 190, 74
    s.add(f'<g class="spin"><circle cx="{cx}" cy="{cy}" r="{r + 20}" fill="none" stroke="{TXT}" stroke-opacity=".22" stroke-dasharray="2 8"/></g>')
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{ACC}" fill-opacity=".1" stroke="{ACC}" stroke-width="1.5"/>')
    s.add(arrow(cx - 20, cy + 20, 40, ACC, 3, up=True))
    s.add(s.text("sansb", "LINKEDIN", cx, cy + r + 52, 13, TXT, anchor="middle", track=0.34))
    return s


# ------------------------------------------------------------------ FOOTER
def footer():
    H = 150
    s = Svg(W, H, "Thanks for stopping by. See you around. Keep shipping.")
    s.css += RISE
    panel(s, H)
    s.add(hline(64, 456, 40, op=0.2) + hline(544, W - 64, 40, op=0.2) + diamond(500, 40, 5, ACC))
    s.add('<g class="rise d1">' + s.text("serifi", "Thanks for stopping by.", 500, 98, 34, TXT, anchor="middle") + "</g>")
    s.add('<g class="rise d2">' + s.text("sansm", "SEE YOU AROUND.  KEEP SHIPPING.", 500, 128, 12, DIM, anchor="middle", track=0.34) + "</g>")
    return s


ALL = ["hero", "about", "motto", "stack", "theme_head", "connect", "footer"]

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    only = sys.argv[1:] or ALL
    for name in only:
        svg = globals()[name]().render()
        (OUT / f"{name.replace('_', '-')}.svg").write_text(svg, encoding="utf-8")
        print(name, len(svg), "bytes")
