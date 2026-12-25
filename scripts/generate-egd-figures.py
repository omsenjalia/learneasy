#!/usr/bin/env python3
"""Generate the Engineering Graphics figure library.

Every figure is drawn from explicit millimetre dimensions by this script.
Nothing is traced by eye and no textbook image is copied. Re-run with

    python scripts/generate-egd-figures.py

to regenerate all SVGs under static/img/engineering-graphics-and-design/.
"""
from __future__ import annotations

import math
import re
import xml.etree.ElementTree as ET
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "static" / "img" / "engineering-graphics-and-design"

INK = "#173b57"
CURVE = "#c2415b"
CONSTR = "#9aa8b6"
DIM = "#2f6e5f"
CENTER = "#d9773d"
FILL = "#e8f1f5"
HATCH = "#7d9bb0"


class Fig:
    """A tiny SVG drawing canvas. Coordinates are millimetres, origin top left."""

    def __init__(self, name: str, w_mm: float, h_mm: float, scale: float = 4.0, pad: float = 12):
        self.name = name
        self.scale = scale
        self.pad = pad
        self.w = int(w_mm * scale + 2 * pad)
        self.h = int(h_mm * scale + 2 * pad)
        self.parts: list[str] = []
        self.parts.append(
            f'<rect width="{self.w}" height="{self.h}" fill="#ffffff"/>'
        )

    def p(self, x: float, y: float) -> tuple[float, float]:
        return round(self.pad + x * self.scale, 2), round(self.pad + y * self.scale, 2)

    def pts(self, pairs) -> str:
        return " ".join(f"{x},{y}" for x, y in (self.p(*pair) for pair in pairs))

    def line(self, x1, y1, x2, y2, kind="final", width=None, dash=None, color=None):
        a = self.p(x1, y1)
        b = self.p(x2, y2)
        base = {"constr": (1, CONSTR, "5 4"), "center": (1.2, CENTER, "9 3 2 3"),
                "dim": (1, DIM, None), "final": (2.1, INK, None),
                "curve": (2.4, CURVE, None), "thin": (1.2, INK, None)}
        w, c, d = base.get(kind, (1.4, INK, None))
        w = width or w
        d = dash if dash is not None else d
        c = color or c
        extra = f' stroke-dasharray="{d}"' if d else ""
        self.parts.append(
            f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" '
            f'stroke="{c}" stroke-width="{w}"{extra}/>'
        )

    def poly(self, pairs, kind="final", close=False, fill=None, width=None):
        base = {"final": (2.1, INK), "thin": (1.2, INK), "constr": (1, CONSTR),
                "curve": (2.4, CURVE)}
        w, c = base.get(kind, (1.4, INK))
        points = self.pts(pairs)
        tag = "polygon" if close else "polyline"
        fill_attr = f' fill="{fill}"' if fill else ' fill="none"'
        self.parts.append(
            f'<{tag} points="{points}" stroke="{c}" stroke-width="{width or w}" '
            f'stroke-linejoin="round"{fill_attr}/>'
        )

    def circle(self, x, y, r, kind="final", fill=None, width=None):
        c = self.p(x, y)
        color = {"final": INK, "thin": INK, "constr": CONSTR, "curve": CURVE,
                 "center": CENTER, "dim": DIM}.get(kind, INK)
        w = width or (1.6 if kind in {"final", "curve"} else 1)
        dash = ' stroke-dasharray="5 4"' if kind == "constr" else ""
        f = f' fill="{fill}"' if fill else ' fill="none"'
        self.parts.append(
            f'<circle cx="{c[0]}" cy="{c[1]}" r="{r * self.scale:.2f}" '
            f'stroke="{color}" stroke-width="{w}"{dash}{f}/>'
        )

    def dot(self, x, y, r=0.9, color=CURVE):
        c = self.p(x, y)
        self.parts.append(
            f'<circle cx="{c[0]}" cy="{c[1]}" r="{r * self.scale:.2f}" '
            f'fill="{color}"/>'
        )

    def text(self, x, y, label, size=12, color=INK, anchor="start", weight="normal"):
        c = self.p(x, y)
        self.parts.append(
            f'<text x="{c[0]}" y="{c[1]}" font-family="Arial, sans-serif" '
            f'font-size="{size}" fill="{color}" text-anchor="{anchor}" '
            f'font-weight="{weight}">{label}</text>'
        )

    def dim_h(self, x1, x2, y, label, offset=6):
        self.line(x1, y - offset, x1, y + 2, "dim")
        self.line(x2, y - offset, x2, y + 2, "dim")
        self.line(x1, y, x2, y, "dim")
        a, b = self.p(x1, y), self.p(x2, y)
        for px, direction in ((a, 1), (b, -1)):
            self.parts.append(
                f'<path d="M {px[0]} {px[1]} l {6 * direction} -3 v 6 z" fill="{DIM}"/>'
            )
        self.text((x1 + x2) / 2, y - 2, label, 12, DIM, "middle")

    def dim_v(self, y1, y2, x, label, offset=6):
        self.line(x - offset, y1, x + 2, y1, "dim")
        self.line(x - offset, y2, x + 2, y2, "dim")
        self.line(x, y1, x, y2, "dim")
        a, b = self.p(x, y1), self.p(x, y2)
        for px, direction in ((a, 1), (b, -1)):
            self.parts.append(
                f'<path d="M {px[0]} {px[1]} l -3 {6 * direction} h 6 z" fill="{DIM}"/>'
            )
        self.text(x + 2, (y1 + y2) / 2, label, 12, DIM, "start")

    def bounds(self):
        """Fit the picture to what was drawn, so nothing is cut off."""
        xs, ys = [], []
        body = "\n".join(self.parts[1:])
        for el in ET.fromstring(f"<g>{body}</g>").iter():
            a = el.attrib
            xs += [float(a[k]) for k in ("x1", "x2") if k in a]
            ys += [float(a[k]) for k in ("y1", "y2") if k in a]
            if "cx" in a:
                r = float(a["r"])
                xs += [float(a["cx"]) - r, float(a["cx"]) + r]
                ys += [float(a["cy"]) - r, float(a["cy"]) + r]
            nums = re.findall(r"-?\d+\.?\d*", a.get("points", ""))
            xs += map(float, nums[0::2])
            ys += map(float, nums[1::2])
            if el.tag == "text":
                x, y, size = float(a["x"]), float(a["y"]), float(a["font-size"])
                w = 0.56 * size * len("".join(el.itertext()))
                left = x - w * {"start": 0, "middle": 0.5, "end": 1}[a["text-anchor"]]
                xs += [left, left + w]
                ys += [y - size, y + size * 0.3]
        return (int(min(xs)) - 12, int(min(ys)) - 12,
                int(max(xs)) + 13, int(max(ys)) + 13)

    def save(self, folder: str, filename: str):
        target = OUT / folder / filename
        target.parent.mkdir(parents=True, exist_ok=True)
        x0, y0, x1, y1 = self.bounds()
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} {y0} {x1 - x0} {y1 - y0}" '
            f'width="{x1 - x0}" height="{y1 - y0}" role="img">\n'
            f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="#ffffff"/>\n'
            + "\n".join(self.parts)
            + "\n</svg>\n"
        )
        target.write_text(svg, encoding="utf-8")
        print(target.relative_to(OUT.parents[1]))


# ---------------------------------------------------------------------------
# Unit 1 — instruments, line work, lettering, dimensions, basic construction
# ---------------------------------------------------------------------------

def unit1():
    F = "01-introduction"
    f = Fig("line-types", 120, 46, 3.4)
    rows = [
        ("Continuous thick", "final", 3.4), ("Continuous thin", "thin", 1.1),
        ("Dashed thin", "constr", 1.1), ("Chain thin (centre line)", "center", 1.2),
    ]
    for i, (label, kind, width) in enumerate(rows):
        y = 8 + i * 10
        f.line(4, y, 44, y, kind, width)
        f.text(47, y + 1.5, label, 12)
    f.text(4, 44, "Line weights are drawn to scale; light construction lines stay thin.", 10, DIM)
    f.save(F, "01-line-types.svg")

    f = Fig("lettering-guide", 120, 52, 3.4)
    for x in (10, 70):
        f.line(x, 8, x + 30, 38, "constr")
        f.line(x, 8, x + 30, 8, "constr")
        f.line(x, 38, x + 30, 38, "constr")
    f.text(11, 34, "A", 30, INK)
    f.text(71, 34, "7", 30, INK)
    f.text(10, 45, "45° guide", 10, DIM)
    f.text(70, 45, "Cap height 8 mm, uniform slant", 10, DIM)
    f.save(F, "02-lettering-guide.svg")

    f = Fig("bisector", 100, 72, 3.6)
    A, B, R = (12, 55), (88, 55), 45
    f.line(A[0], A[1], B[0], B[1], "thin")
    f.dot(*A, 1.2, INK)
    f.dot(*B, 1.2, INK)
    f.text(A[0] - 2, A[1] + 6, "A", 13, INK, "middle")
    f.text(B[0] + 2, B[1] + 6, "B", 13, INK, "middle")
    for cx in (A[0], B[0]):
        for cy in (A[1], B[1] + 26):
            f.circle(cx, cy, R, "constr", width=1.6)
    y_top = A[1] - math.sqrt(R * R - ((B[0] - A[0]) / 2) ** 2)
    y_bottom = B[1] + 26 + math.sqrt(R * R - ((B[0] - A[0]) / 2) ** 2)
    f.line(50, y_bottom, 50, y_top - 4, "final")
    f.circle(50, (A[0] + B[0]) / 2, 1, "final", INK)
    f.dim_h(12, 88, 63, "AB = 80 mm")
    f.text(52, y_top - 4, "perpendicular bisector", 11, CURVE)
    f.save(F, "03-bisector.svg")

    f = Fig("hexagon", 90, 84, 3.8)
    cx, cy, r = 45, 43, 30
    f.circle(cx, cy, r, "thin")
    f.line(cx - r - 5, cy, cx + r + 5, cy, "center")
    vs = [(cx + r * math.cos(math.radians(60 * k)),
           cy + r * math.sin(math.radians(60 * k))) for k in range(6)]
    f.poly(vs + vs[:1], "final")
    for v in vs:
        f.dot(*v, 1, INK)
    f.dim_h(cx - r, cx + r, 79, "circle Ø60 mm")
    f.text(46, 8, "Step off the radius six times around the circle", 11, DIM, "middle")
    f.save(F, "04-hexagon.svg")

    f = Fig("dimension-rectangle", 105, 60, 3.8)
    x, y, w, h = 14, 10, 60, 30
    f.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)], "final", fill=FILL)
    f.dim_h(x, x + w, y + h + 12, "60 mm")
    f.dim_v(y, y + h, x - 8, "30 mm", 3)
    f.text(45, 27, "60 × 30 mm", 12, INK, "middle")
    f.save(F, "05-dimension-rectangle.svg")


# ---------------------------------------------------------------------------
# Unit 2 — engineering curves, all plotted from their mathematical definition
# ---------------------------------------------------------------------------

def unit2():
    F = "02-engineering-curves"

    f = Fig("ellipse-concentric", 130, 76, 3.6)
    cx, cy, a, b = 65, 38, 50, 30
    f.circle(cx, cy, a, "constr")
    f.circle(cx, cy, b, "constr")
    f.line(cx - a - 3, cy, cx + a + 3, cy, "center")
    f.line(cx, cy - b - 4, cx, cy + b + 4, "center")
    plotted = []
    for k in range(12):
        t = 2 * math.pi * k / 12
        ox, oy = cx + a * math.cos(t), cy + a * math.sin(t)
        ix, iy = cx + b * math.cos(t), cy + b * math.sin(t)
        f.line(cx, cy, ox, oy, "constr")
        f.line(ix, iy, ox + (10 if math.cos(t) >= 0 else -10), iy, "constr")
        f.line(ox, oy, ox, iy + (8 if math.sin(t) >= 0 else -8), "constr")
        px, py = cx + a * math.cos(t), cy + b * math.sin(t)
        plotted.append((px, py))
        f.dot(px, py, 0.9)
    ellipse = [(cx + a * math.cos(2 * math.pi * i / 180),
                cy + b * math.sin(2 * math.pi * i / 180)) for i in range(181)]
    f.poly(ellipse, "curve")
    f.dim_h(cx - a, cx + a, 72, "major axis = 100 mm")
    f.dim_v(cy - b, cy + b, 6, "minor 60 mm", 3)
    f.save(F, "01-ellipse-concentric.svg")

    f = Fig("parabola", 110, 78, 3.6)
    apex, focus_y, direct_y = (55, 12), 32, 52
    f.line(4, direct_y, 104, direct_y, "thin")
    f.dot(apex[0], focus_y, 1.2, INK)
    f.text(apex[0] + 2, focus_y, "F", 12, INK)
    f.text(4, direct_y - 2, "directrix", 11, DIM)
    pts = []
    for k in range(-9, 10):
        x = k * 5
        y = x * x / 80
        if y <= 44:
            pts.append((apex[0] + x, apex[1] + y))
    f.poly(pts, "curve")
    f.line(apex[0], focus_y, apex[0], direct_y, "constr")
    f.dim_h(apex[0], apex[0] + 40, 74, "40 mm from axis")
    f.text(8, 8, "distance to F = distance to directrix", 11, CURVE)
    f.save(F, "02-parabola-focus.svg")

    f = Fig("hyperbola", 130, 80, 3.4)
    cx, cy, a, c = 65, 40, 12, 34
    b = math.sqrt(c * c - a * a)
    for sign in (-1, 1):
        pts = []
        for i in range(0, 241):
            t = -0.75 + 1.5 * i / 240
            x = sign * a * math.cosh(t)
            y = b * math.sinh(t)
            if 3 <= cx + x <= 125 and 4 <= cy + y <= 74:
                pts.append((cx + x, cy + y))
        if len(pts) > 1:
            f.poly(pts, "curve")
            f.poly([(x, 2 * cy - y) for x, y in pts], "curve")
    f.dot(cx - c, cy, 1.1, INK)
    f.dot(cx + c, cy, 1.1, INK)
    f.text(cx - c - 6, cy - 3, "F₁", 11, INK)
    f.text(cx + c + 2, cy - 3, "F₂", 11, INK)
    f.line(cx - 60, cy - 60 * b / a, cx + 60, cy + 60 * b / a, "constr")
    f.line(cx - 60, cy + 60 * b / a, cx + 60, cy - 60 * b / a, "constr")
    f.text(6, 8, "difference of distances from F₁ and F₂ = 2a = 24 mm", 11, CURVE)
    f.save(F, "03-hyperbola.svg")

    r = 20
    f = Fig("cycloid", 165, 85, 3.2)
    base_y = 68
    f.line(4, base_y, 152, base_y, "thin")
    points = []
    for k in range(0, 145):
        t = 2 * math.pi * k / 144
        x = r * (t - math.sin(t))
        y = base_y - r * (1 - math.cos(t))
        points.append((8 + x, y))
    f.poly(points, "curve")
    for k in (0, 3, 6, 9, 12):
        t = 2 * math.pi * k / 12
        cxp, cyp = 8 + r * t, base_y - r
        f.circle(cxp, cyp, r, "constr")
        f.circle(cxp, cyp, r, "center", width=0.8)
        px, py = cxp - r * math.sin(t), base_y - r * (1 - math.cos(t))
        f.dot(px, py, 1)
        f.text(cxp, cyp - r - 3, str(k), 10, DIM, "middle")
    f.dim_h(8, 8 + 2 * math.pi * r, 81, "one arch = 2πr = 125.7 mm")
    f.save(F, "04-cycloid.svg")

    r = 25
    f = Fig("involute", 165, 310, 2.4)
    cx, cy = 100, 140
    f.circle(cx, cy, r, "thin")
    f.circle(cx, cy, 1.0, "final", INK)
    pts = []
    for k in range(0, 145):
        t = 2 * math.pi * k / 144
        x = cx + r * (math.cos(t) + t * math.sin(t))
        y = cy - r * (math.sin(t) - t * math.cos(t))
        pts.append((x, y))
    f.poly(pts, "curve")
    for k in range(0, 13):
        t = 2 * math.pi * k / 12
        bx, by = cx + r * math.cos(t), cy - r * math.sin(t)
        dx, dy = math.sin(t), math.cos(t)
        length = r * t
        f.line(bx, by, bx + dx * length, by + dy * length, "constr")
        if k:
            f.dot(bx + dx * length, by + dy * length, 0.9)
        f.text(bx + 1.5, by - 1.5, str(k), 9, DIM)
    f.dim_h(cx - r, cx + r, 305, "base circle Ø50 mm")
    f.text(4, 6, "normal at a point = tangent to the circle at the contact point", 10, CURVE)
    f.save(F, "05-involute.svg")

    f = Fig("spiral", 140, 135, 3.0)
    pole, r0, r1 = (65, 65), 60, 20
    spiral = []
    for i in range(0, 361):
        t = math.radians(i)
        rad = r0 - (r0 - r1) * i / 360
        spiral.append((pole[0] + rad * math.cos(t), pole[1] - rad * math.sin(t)))
    f.poly(spiral, "curve")
    for k in range(12):
        t = math.radians(30 * k)
        rad = r0 - 40 * k / 12
        ex, ey = pole[0] + 62 * math.cos(t), pole[1] - 62 * math.sin(t)
        f.line(pole[0], pole[1], ex, ey, "constr")
        px, py = pole[0] + rad * math.cos(t), pole[1] - rad * math.sin(t)
        f.dot(px, py, 0.9)
        f.text(ex + 1, ey, str(k), 9, DIM)
    f.dot(*pole, 1.2, INK)
    f.text(pole[0] - 6, pole[1] + 5, "O", 12, INK)
    f.text(4, 130, "12 equal turns of 30°; radius falls by 40/12 = 3.33 mm each step", 10, CURVE)
    f.save(F, "06-spiral.svg")


# ---------------------------------------------------------------------------
# Unit 3 — projections of points, lines and planes
# ---------------------------------------------------------------------------

def unit3():
    F = "03-projections"

    f = Fig("quadrants", 120, 86, 3.5)
    xy = 43
    f.line(6, xy, 114, xy, "thin")
    f.line(60, 5, 60, 81, "center")
    f.text(8, xy - 4, "HP (below is top view)", 10, DIM)
    f.text(8, xy + 12, "VP (above is front view)", 10, DIM)
    for x, y, label in ((24, 18, "1st quadrant"), (86, 18, "2nd quadrant"),
                        (86, 65, "3rd quadrant"), (24, 65, "4th quadrant")):
        f.text(x, y, label, 11, CONSTR, "middle")
    f.text(115, xy + 4, "X Y", 12, INK)
    f.save(F, "01-quadrants.svg")

    f = Fig("point-first-quadrant", 110, 96, 3.4)
    xy = 44
    f.line(6, xy, 104, xy, "thin")
    x = 66
    f.line(x, 12, x, 78, "constr")
    f.dot(x, 24, 1.2, INK)
    f.dot(x, 64, 1.2, INK)
    f.text(x + 3, 23, "a′  front view", 12, INK)
    f.text(x + 3, 65, "a   top view", 12, INK)
    f.dim_v(xy, 24, x - 12, "30 mm above HP", 3)
    f.dim_v(xy, 64, x + 22, "20 mm in front of VP", 3)
    f.text(8, 8, "Point is above HP and in front of VP → first quadrant", 11, CURVE)
    f.save(F, "02-point-first-quadrant.svg")

    f = Fig("line-projections", 120, 86, 3.4)
    xy = 43
    f.line(6, xy, 114, xy, "thin")
    for x in (36, 84):
        f.line(x, 10, x, 74, "constr")
    f.poly([(36, 20), (84, 32)], "final")
    f.poly([(36, 60), (84, 54)], "final")
    f.text(33, 16, "a′", 12, INK)
    f.text(81, 28, "b′", 12, INK)
    f.text(33, 72, "a", 12, INK)
    f.text(81, 66, "b", 12, INK)
    f.text(8, 8, "Front view a′b′ and top view ab lie on the same projectors", 11, CURVE)
    f.save(F, "03-line-projections.svg")

    f = Fig("plane-projections", 120, 86, 3.4)
    xy = 43
    f.line(6, xy, 114, xy, "thin")
    f.poly([(38, 52), (86, 52), (86, 74), (38, 74), (38, 52)], "curve", fill="#f7e9ec")
    f.line(38, xy, 86, xy, "final", 3)
    f.text(58, 64, "top view: true shape", 11, INK, "middle")
    f.text(58, xy - 4, "front view: a line (edge view)", 11, DIM, "middle")
    f.dim_h(38, 86, 82, "48 mm × 22 mm")
    f.save(F, "04-plane-projections.svg")


# ---------------------------------------------------------------------------
# Unit 4 — orthographic arrangement and sections
# ---------------------------------------------------------------------------

def unit4():
    F = "04-orthographic"

    def l_block(ox, oy, flip=False):
        pts = [(ox, oy + 24), (ox + 36, oy + 24), (ox + 36, oy + 16),
               (ox + 14, oy + 16), (ox + 14, oy), (ox, oy)]
        return pts[::-1] if flip else pts

    f = Fig("first-angle-layout", 145, 95, 3.1)
    xy = 46
    f.line(6, xy, 139, xy, "thin")
    front = [(72, 10), (108, 10), (108, 22), (88, 22), (88, 42), (72, 42), (72, 10)]
    f.poly(front, "final", fill=FILL)
    top = [(72, 54), (108, 54), (108, 68), (88, 68), (88, 82), (72, 82), (72, 54)]
    f.poly(top, "final", fill=FILL)
    side = [(28, 10), (60, 10), (60, 22), (42, 22), (42, 42), (28, 42), (28, 10)]
    f.poly(side, "final", fill=FILL)
    f.text(90, 8, "front view", 11, INK, "middle")
    f.text(90, 88, "top view (below XY)", 11, DIM, "middle")
    f.text(43, 8, "right side view (left)", 10, DIM, "middle")
    f.text(70, xy - 2, "X Y", 11, INK)
    f.save(F, "01-first-angle-layout.svg")

    f = Fig("third-angle-layout", 145, 95, 3.1)
    xy3 = 56
    f.line(6, xy3, 139, xy3, "thin")
    front3 = [(72, 28), (108, 28), (108, 40), (88, 40), (88, 54), (72, 54), (72, 28)]
    f.poly(front3, "final", fill=FILL)
    top3 = [(72, 4), (108, 4), (108, 16), (88, 16), (88, 26), (72, 26), (72, 4)]
    f.poly(top3, "final", fill=FILL)
    side3 = [(114, 28), (138, 28), (138, 40), (126, 40), (126, 54), (114, 54), (114, 28)]
    f.poly(side3, "final", fill=FILL)
    f.text(90, 64, "front view", 11, INK, "middle")
    f.text(90, 2, "top view (above XY)", 10, DIM, "middle")
    f.text(126, 64, "right side", 10, DIM, "middle")
    f.text(70, xy3 - 2, "X Y", 11, INK)
    f.save(F, "02-third-angle-layout.svg")

    f = Fig("l-block-isometric", 110, 112, 3.4)
    c = math.cos(math.radians(30))
    s = math.sin(math.radians(30))
    def iso(x, y, z):
        return 50 + (x - y) * c * 1.6, 60 - z * 1.6 + (x + y) * s * 1.6
    base = [(0, 0, 0), (40, 0, 0), (40, 0, 25), (15, 0, 25), (15, 0, 45), (0, 0, 45)]
    back = [(x, 22, z) for x, y, z in base]
    for a, b in zip(base, back):
        f.poly([iso(*a), iso(*b)], "thin")
    f.poly([iso(*p) for p in base + base[:1]], "final", fill=FILL)
    f.poly([iso(*p) for p in back + back[:1]], "final")
    f.text(6, 106, "L profile: 40 wide, 45 tall, 22 deep (mm)", 11, DIM)
    f.save(F, "03-l-block-isometric.svg")

    f = Fig("section-hollow-cylinder", 120, 96, 3.4)
    x, y, w, h = 34, 10, 52, 74
    f.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)], "final")
    inner = 14
    for xx in (x + 6, x + w - 6):
        f.poly([(xx, y), (xx + inner, y), (xx + inner, y + h), (xx, y + h), (xx, y)],
               "thin")
        for i in range(0, 74, 5):
            f.line(xx, y + i, xx + inner, y + i + inner, "constr", 0.8)
    f.line(x - 8, y + h / 2, x + w + 8, y + h / 2, "center")
    f.dim_h(x, x + w, 92, "outer Ø52 mm")
    f.text(6, 6, "Wall 6 mm; inner Ø14 mm; cut surface hatched at 45°", 10, CURVE)
    f.save(F, "04-section-hollow-cylinder.svg")


# ---------------------------------------------------------------------------
# Unit 5 — sketch to solid features
# ---------------------------------------------------------------------------

def unit5():
    F = "05-3d-modelling"

    f = Fig("sketch-constraints", 120, 76, 3.5)
    x, y, w, h = 22, 12, 70, 42
    f.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)], "curve")
    for cx, cy in ((x, y), (x + w, y), (x + w, y + h), (x, y + h)):
        f.dot(cx, cy, 1.1, INK)
    f.text(x + w / 2, y + h / 2, "fully constrained", 12, INK, "middle")
    f.dim_h(x, x + w, y + h + 10, "70 mm")
    f.dim_v(y, y + h, x - 8, "42 mm", 3)
    f.text(6, 6, "green/blue constraint marks: horizontal, vertical, coincident, dimensions", 10, DIM)
    f.save(F, "01-sketch-constraints.svg")

    f = Fig("extrude", 130, 86, 3.3)
    c, s = math.cos(math.radians(30)), 0.5
    def iso(x, y, z):
        return 36 + (x - y) * c * 1.5, 60 - z * 1.5 + (x + y) * s * 1.5
    front = [(0, 0, 0), (40, 0, 0), (40, 0, 26), (0, 0, 26)]
    back = [(x, 20, z) for x, y, z in front]
    f.poly([iso(*p) for p in front + front[:1]], "final", fill=FILL)
    for a, b in zip(front, back):
        f.poly([iso(*a), iso(*b)], "thin")
    f.poly([iso(*p) for p in back + back[:1]], "final")
    f.line(14, 62, 14, 30, "dim")
    f.text(10, 46, "20 mm", 11, DIM, "middle")
    f.text(6, 8, "A closed 2D profile becomes a solid when it is extruded 20 mm", 11, CURVE)
    f.save(F, "02-extrude.svg")

    f = Fig("revolve", 130, 90, 3.3)
    ax = 34
    f.line(ax, 8, ax, 82, "center")
    profile = [(ax, 20), (ax + 34, 20), (ax + 34, 66), (ax, 66)]
    f.poly(profile + profile[:1], "curve")
    for yy, label in ((20, "r = 34 mm"), (66, "r = 34 mm")):
        f.text(ax + 38, yy - 2, label, 10, DIM)
    f.poly([(ax, 28), (ax + 4, 32), (ax - 4, 32), (ax, 28)], "final", fill=DIM)
    f.circle(96, 44, 24, "thin")
    f.line(72, 44, 120, 44, "center")
    f.text(96, 8, "cylinder after 360° revolve", 10, INK, "middle")
    f.save(F, "03-revolve.svg")

    f = Fig("fillet-chamfer", 120, 60, 3.4)
    f.poly([(10, 12), (38, 12), (38, 46), (10, 46), (10, 12)], "thin")
    f.text(24, 52, "sharp edge", 10, DIM, "middle")
    f.poly([(52, 12), (80, 12), (86, 18), (86, 46), (52, 46), (52, 12)], "final")
    f.text(69, 52, "chamfer 6 × 6 mm", 10, CURVE, "middle")
    import math as _m
    r = 8
    pts = [(94, 12), (122 - r, 12)]
    for k in range(1, 10):
        t = _m.radians(90 * k / 9)
        pts.append((122 - r + r * _m.sin(t), 46 - r + r * _m.cos(t)))
    pts += [(122, 46), (94, 46), (94, 12)]
    f.poly(pts, "final")
    f.text(108, 52, "fillet R8 mm", 10, CURVE, "middle")
    f.save(F, "04-fillet-chamfer.svg")

    f = Fig("shell-rib", 120, 84, 3.4)
    c, s = math.cos(math.radians(30)), 0.5
    def iso(x, y, z):
        return 38 + (x - y) * c * 1.5, 62 - z * 1.5 + (x + y) * s * 1.5
    outer = [(0, 0, 0), (46, 0, 0), (46, 0, 30), (0, 0, 30)]
    f.poly([iso(*p) for p in outer + outer[:1]], "final", fill=FILL)
    inner = [(4, 0, 4), (42, 0, 4), (42, 0, 26), (4, 0, 26)]
    f.poly([iso(*p) for p in inner + inner[:1]], "thin")
    rib = [(20, 0, 4), (20, 0, 26), (26, 0, 26), (26, 0, 4)]
    f.poly([iso(*p) for p in rib + rib[:1]], "curve", fill=FILL)
    f.text(6, 8, "Shell 4 mm makes the bracket hollow; a 6 mm rib stiffens it", 10, CURVE)
    f.save(F, "05-shell-rib.svg")


# ---------------------------------------------------------------------------
# Unit 6 — assembly and animation
# ---------------------------------------------------------------------------

def unit6():
    F = "06-assembly"

    f = Fig("exploded-assembly", 145, 82, 3.2)
    y = 40
    f.poly([(10, y - 22), (52, y - 22), (52, y + 22), (10, y + 22), (10, y - 22)],
           "final", fill=FILL)
    f.circle(31, y, 6, "thin")
    f.text(31, y - 27, "bracket", 11, INK, "middle")
    f.poly([(68, y - 7), (106, y - 7), (106, y + 7), (68, y + 7), (68, y - 7)],
           "final", fill=FILL)
    f.text(87, y - 12, "pin Ø14 mm", 11, INK, "middle")
    f.circle(124, y, 11, "final", fill=FILL)
    f.circle(124, y, 6, "thin")
    f.text(124, y - 15, "washer", 11, INK, "middle")
    f.line(52, y, 142, y, "center")
    f.text(8, 76, "Assembly order: bracket → pin through the hole → washer → end", 11, CURVE)
    f.save(F, "01-exploded-assembly.svg")

    f = Fig("mates", 120, 74, 3.3)
    for cx, label in ((32, "coincident faces"), (88, "concentric axes")):
        f.circle(cx, 34, 20, "final", fill=FILL)
        f.line(cx - 26, 34, cx + 26, 34, "center")
        f.line(cx, 8, cx, 60, "center")
        f.text(cx, 68, label, 10, DIM, "middle")
    f.circle(88, 34, 9, "thin")
    f.text(6, 8, "A mate removes a degree of freedom; fully mated parts cannot drift apart", 10, CURVE)
    f.save(F, "02-mates.svg")

    f = Fig("animation-keyframes", 132, 78, 3.2)
    f.line(8, 68, 124, 68, "thin")
    for k in range(4):
        x = 20 + 32 * k
        f.dot(x, 68, 1, INK)
        f.text(x, 76, f"frame {k + 1}", 10, DIM, "middle")
        f.poly([(x - 8, 44 - 6 * k), (x + 8, 44 - 6 * k),
                (x + 8, 54 - 6 * k), (x - 8, 54 - 6 * k), (x - 8, 44 - 6 * k)],
               "final", fill=FILL)
        f.circle(x, 49 - 6 * k, 2, "thin")
    f.line(12, 12, 120, 12, "dim")
    f.text(66, 8, "4 frames at 0, 1, 2, 3 seconds", 11, CURVE, "middle")
    f.save(F, "03-animation-keyframes.svg")



# ---------------------------------------------------------------------------
# Practical sheets — additional figures referenced by the lab pages
# ---------------------------------------------------------------------------

def practicals():
    F = "practicals"

    f = Fig("isometric-axes", 120, 90, 3.3)
    ox, oy = 60, 62
    f.line(ox, oy, ox + 44, oy - 25, "final")
    f.line(ox, oy, ox - 44, oy - 25, "final")
    f.line(ox, oy, ox, oy - 50, "final")
    f.text(ox + 46, oy - 27, "X (30°)", 11, DIM)
    f.text(ox - 70, oy - 27, "Y (30°)", 11, DIM)
    f.text(ox + 2, oy - 52, "Z (vertical)", 11, DIM)
    f.line(ox - 50, oy, ox + 50, oy, "constr")
    f.text(6, 8, "Isometric axes: equal lengths on all three axes", 11, CURVE)
    f.save(F, "01-isometric-axes.svg")

    f = Fig("isometric-circle", 120, 92, 3.3)
    ox, oy, r = 60, 50, 30
    f.line(ox - 48, oy, ox + 48, oy, "constr")
    f.line(ox, oy - 42, ox, oy + 42, "constr")
    f.poly([(ox, oy - 42), (ox + 48, oy), (ox, oy + 42), (ox - 48, oy), (ox, oy - 42)],
           "constr")
    pts = []
    for k in range(0, 73):
        t = 2 * math.pi * k / 72
        x, y = r * math.cos(t), r * math.sin(t)
        iso_x = ox + (x - y) * math.cos(math.radians(30))
        iso_y = oy + (x + y) * math.sin(math.radians(30))
        pts.append((iso_x, iso_y))
    f.poly(pts, "curve")
    f.text(6, 8, "Four-centre method: the circle becomes an ellipse in isometric view", 10, CURVE)
    f.save(F, "02-isometric-circle.svg")

    f = Fig("constrained-section", 120, 82, 3.3)
    x, y, w, h = 20, 12, 72, 44
    f.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)], "curve")
    f.line(x + 18, y, x + 18, y + h, "thin")
    f.line(x + 18, y + 16, x + w, y + 16, "thin")
    f.dim_h(x, x + w, y + h + 9, "72 mm")
    f.dim_v(y, y + h, x - 8, "44 mm", 3)
    f.text(24, 26, "H", 10, DIM)
    f.text(x + 20, y + 12, "V", 10, DIM)
    f.text(6, 5, "Horizontal and vertical constraints keep the section square", 10, CURVE)
    f.save(F, "03-constrained-section.svg")

    f = Fig("hole-and-draft", 125, 86, 3.3)
    f.poly([(18, 62), (58, 62), (54, 26), (22, 26), (18, 62)], "final", fill=FILL)
    f.circle(38, 44, 8, "thin")
    f.line(38, 36, 38, 52, "center")
    f.text(60, 44, "Draft angle 3° on side faces", 11, CURVE)
    f.line(62, 26, 96, 18, "constr")
    f.text(98, 20, "Ø16 mm hole", 11, DIM)
    f.text(18, 72, "Top 36 mm wide, bottom 32 mm wide", 10, DIM)
    f.save(F, "04-hole-and-draft.svg")

    f = Fig("pattern-mirror", 130, 72, 3.4)
    f.poly([(12, 16), (116, 16), (116, 58), (12, 58), (12, 16)], "thin", fill=FILL)
    for k in range(4):
        f.circle(24 + 24 * k, 37, 5, "final")
    f.line(64, 8, 64, 66, "center")
    f.text(64, 6, "mirror plane", 10, DIM, "middle")
    f.text(8, 68, "Four holes at 24 mm pitch; mirror copies across the centre plane", 10, CURVE)
    f.save(F, "05-pattern-mirror.svg")


def main():
    unit1()
    unit2()
    unit3()
    unit4()
    unit5()
    unit6()
    practicals()
    print("Engineering Graphics figures generated in", OUT)


if __name__ == "__main__":
    main()


# ---------------------------------------------------------------------------
# Redrawn figures: sizes match the worked examples. These replace earlier files.
def redraw():
    f = Fig("section", 130, 90)
    f.poly([(10, 10), (90, 10), (90, 70), (10, 70)], close=True)
    for top in (10, 60):  # hatch the two 10 mm walls only
        for k in range(0, 90, 5):
            x0, x1 = max(10, 10 + k - 10), min(90, 10 + k)
            if x1 > x0:
                f.line(x0, top + 10 - (x0 - (k)), x1, top + 10 - (x1 - (k)), "thin")
        f.line(10, top + (10 if top == 10 else 0), 90, top + (10 if top == 10 else 0))
    f.line(4, 40, 96, 40, "center")
    f.text(50, 34, "hole Ø40 (no hatching)", 14, anchor="middle")
    f.dim_h(10, 90, 82, "80 mm")
    f.text(94, 17, "wall 10", 13, DIM)
    f.text(94, 67, "wall 10", 13, DIM)
    f.text(94, 50, "outer Ø60", 13, DIM)
    f.save("04-orthographic", "04-section-hollow-cylinder.svg")

    f = Fig("revolve", 110, 75)
    f.poly([(15, 12), (35, 12), (35, 62), (15, 62)], close=True, fill=FILL)
    f.line(15, 4, 15, 70, "center")
    f.text(15, 2, "axis", 13, CENTER, "middle")
    f.dim_h(15, 35, 72, "20 mm")
    f.text(38, 38, "50 mm", 13, DIM)
    f.text(56, 38, "→", 22)
    f.poly([(68, 12), (108, 12), (108, 62), (68, 62)], close=True, fill=FILL)
    f.line(88, 4, 88, 70, "center")
    f.dim_h(68, 108, 72, "Ø40 mm")
    f.save("05-3d-modelling", "03-revolve.svg")

    f = Fig("quadrants", 100, 80)
    f.line(8, 40, 92, 40)
    f.line(50, 6, 50, 74)
    f.text(93, 41, "HP", 14, weight="bold")
    f.text(50, 4, "VP", 14, anchor="middle", weight="bold")
    for name, where, x, y in (("I", "above HP, in front of VP", 29, 22),
                              ("II", "above HP, behind VP", 71, 22),
                              ("III", "below HP, behind VP", 71, 58),
                              ("IV", "below HP, in front of VP", 29, 58)):
        f.text(x, y, name, 24, CURVE, "middle", "bold")
        f.text(x, y + 7, where, 11, INK, "middle")
    f.text(8, 80, "← observer’s side (front)        behind →", 12, DIM)
    f.save("03-projections", "01-quadrants.svg")

    f = Fig("lettering", 110, 50)
    for y in (10, 34):
        f.line(5, y, 105, y, "constr")
    f.text(12, 34, "ABC 123", 96, INK)
    f.dim_h(5, 105, 45, "two thin guide lines keep every letter the same height")
    f.save("01-introduction", "02-lettering-guide.svg")


redraw()
