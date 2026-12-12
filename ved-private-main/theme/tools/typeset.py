"""Tiny typesetter: turns text into SVG glyph outlines so the artwork looks the same on every device.

Uses HarfBuzz for shaping (kerning, ligatures) and fontTools for the outlines.
Needs:  pip install fonttools uharfbuzz
Fonts live in theme/tools/fonts (all SIL Open Font License).
"""
import io
import pathlib

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

FONT_DIR = pathlib.Path(__file__).resolve().parent / "fonts"

FONTS = {
    "serif":   "cormorant-garamond-latin-500-normal.woff",
    "serifb":  "cormorant-garamond-latin-600-normal.woff",
    "serifi":  "cormorant-garamond-latin-500-italic.woff",
    "sans":    "inter-latin-400-normal.woff",
    "sansm":   "inter-latin-500-normal.woff",
    "sansb":   "inter-latin-600-normal.woff",
    "mono":    "jetbrains-mono-latin-400-normal.woff",
}


def num(v):
    s = ("%.1f" % v).rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


class Face:
    def __init__(self, key):
        tt = TTFont(FONT_DIR / FONTS[key])
        tt.flavor = None
        buf = io.BytesIO()
        tt.save(buf)
        data = buf.getvalue()
        self.key = key
        self.tt = TTFont(io.BytesIO(data))
        self.upm = self.tt["head"].unitsPerEm
        self.order = self.tt.getGlyphOrder()
        self.gs = self.tt.getGlyphSet()
        self.hb = hb.Font(hb.Face(hb.Blob(data)))
        self._paths = {}

    def d(self, gid):
        if gid not in self._paths:
            pen = SVGPathPen(self.gs, ntos=num)
            self.gs[self.order[gid]].draw(pen)
            self._paths[gid] = pen.getCommands()
        return self._paths[gid]

    def shape(self, text):
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(self.hb, buf, {"kern": True, "liga": True})
        return buf.glyph_infos, buf.glyph_positions


_faces = {}


def face(key):
    if key not in _faces:
        _faces[key] = Face(key)
    return _faces[key]


class Svg:
    """Collects glyph definitions + body markup and renders one SVG file."""

    def __init__(self, w, h, label):
        self.w, self.h, self.label = w, h, label
        self.defs = []          # extra defs (gradients, masks ...)
        self.body = []
        self.css = []
        self._glyphs = {}       # (font, gid) -> id

    # ---- measuring
    def width(self, fkey, text, size, track=0.0):
        f = face(fkey)
        infos, pos = f.shape(text)
        units = sum(p.x_advance for p in pos) + track * f.upm * len(pos)
        return units * size / f.upm - track * size  # no trailing space

    def wrap(self, fkey, text, size, max_w, track=0.0):
        lines, cur = [], ""
        for word in text.split():
            t = (cur + " " + word).strip()
            if cur and self.width(fkey, t, size, track) > max_w:
                lines.append(cur)
                cur = word
            else:
                cur = t
        if cur:
            lines.append(cur)
        return lines

    # ---- drawing text
    def _gid(self, f, gid):
        k = (f.key, gid)
        if k not in self._glyphs:
            self._glyphs[k] = f"k{f.key}{gid}"
        return self._glyphs[k]

    def text(self, fkey, text, x, y, size, fill, anchor="start", track=0.0, opacity=None, cls=None,
             extra=""):
        f = face(fkey)
        infos, pos = f.shape(text)
        s = size / f.upm
        tr = track * f.upm
        total = sum(p.x_advance for p in pos) + tr * len(pos) - tr
        start = {"start": 0, "middle": -total / 2, "end": -total}[anchor]
        cur = start
        uses = []
        for info, p in zip(infos, pos):
            gid = info.codepoint
            d = f.d(gid)
            if d:
                i = self._gid(f, gid)
                ox = cur + p.x_offset
                oy = p.y_offset
                attrs = f' x="{num(ox)}"' if ox else ""
                attrs += f' y="{num(oy)}"' if oy else ""
                uses.append(f'<use xlink:href="#{i}"{attrs}/>')
            cur += p.x_advance + tr
        a = f' opacity="{opacity}"' if opacity is not None else ""
        inner = (f'<g transform="translate({num(x)} {num(y)}) scale({s:.5f} {-s:.5f})" fill="{fill}"{a}{extra}>'
                 + "".join(uses) + "</g>")
        # a CSS animation on the same element would replace its transform attribute, so classes go on a wrapper
        return f'<g class="{cls}">{inner}</g>' if cls else inner

    def add(self, s):
        self.body.append(s)

    def render(self):
        gdefs = []
        for (fk, gid), i in self._glyphs.items():
            gdefs.append(f'<path id="{i}" d="{face(fk).d(gid)}"/>')
        css = "\n".join(self.css)
        style = f"<style>\n{css}\n@media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}\n</style>" if css else ""
        return ('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
                f'viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" role="img" '
                f'aria-label="{self.label}">\n<defs>\n{style}\n' + "\n".join(gdefs) + "\n" + "\n".join(self.defs)
                + "\n</defs>\n" + "\n".join(self.body) + "\n</svg>\n")
