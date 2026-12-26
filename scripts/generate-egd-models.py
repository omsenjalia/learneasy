"""Builds static/models/egd/*.glb (mm; x = length, y = height, z = depth). Needs trimesh, manifold3d, shapely, mapbox_earcut."""
from pathlib import Path
import trimesh as tm
from shapely.geometry import Polygon

OUT = Path(__file__).resolve().parent.parent / 'static/models/egd'

def box(x0, x1, y0, y1, z0, z1):
    return tm.creation.box(bounds=[[x0, y0, z0], [x1, y1, z1]])

def prism(xy, z0, z1):
    m = tm.creation.extrude_polygon(Polygon(xy), z1 - z0)
    m.apply_translation([0, 0, z0])
    return m

def side(zy, x0, x1):
    m = prism([(-z, y) for z, y in zy], x0, x1)
    m.apply_transform(tm.transformations.rotation_matrix(1.5707963267948966, [0, 1, 0]))
    return m

def cyl(axis, centre, r, length):
    m = tm.creation.cylinder(radius=r, height=length, sections=64)
    if axis == 'x':
        m.apply_transform(tm.transformations.rotation_matrix(1.5707963267948966, [0, 1, 0]))
    if axis == 'y':
        m.apply_transform(tm.transformations.rotation_matrix(1.5707963267948966, [1, 0, 0]))
    m.apply_translation(centre)
    return m

def join(*p): return tm.boolean.union(list(p), engine='manifold')
def cut(a, *p): return tm.boolean.difference([a, *p], engine='manifold')

models = {
    'l-block': prism([(0, 0), (40, 0), (40, 25), (15, 25), (15, 45), (0, 45)], 0, 22),
    'p6-fig1': join(box(0, 75, 0, 15, 0, 50), box(0, 15, 0, 35, 0, 50), cyl('x', [7.5, 35, 25], 25, 15),
                    prism([(14, 14), (65, 14), (65, 15), (15, 50), (14, 50)], 20, 30)),
    'p6-fig3': cut(join(cut(box(0, 50, 0, 15, 0, 50), box(10, 40, -1, 5, -1, 51)), box(10, 50, 15, 55, 5, 45),
                        cyl('x', [1, 35, 25], 15, 22)), box(15, 45, 45, 56, 10, 40)),
    'p6-fig4': join(cut(
                        box(0, 75, 0, 12, 0, 38),
                        box(15, 37, -1, 13, 11, 27),
                        tm.convex.convex_hull([[x, y, z] for x, z in [(-1, -1), (12, -1), (-1, 12)] for y in (-1, 13)]),
                        tm.convex.convex_hull([[x, y, z] for x, z in [(-1, 39), (12, 39), (-1, 26)] for y in (-1, 13)])),
                    box(45, 67, 12, 27, 8, 30)),
    'p6-fig5': cut(join(box(0, 100, 0, 20, 0, 50), box(0, 30, 0, 50, 0, 50),
                        prism([(29, 19), (100, 19), (100, 20), (30, 50), (29, 50)], 20, 30)),
                   cyl('y', [0, 25, 25], 15, 60), prism([(50, -1), (80, -1), (80, 0), (90, 10), (40, 10), (50, 0)], -1, 51)),
    'p6-fig7': join(cut(box(0, 75, 0, 32, 0, 50), side([(9, 32), (25, 16), (41, 32), (41, 33), (9, 33)], -1, 36)),
                    side([(0, 32), (38, 32), (38, 56), (14, 56)], 51, 75)),
    'p6-fig8': join(box(0, 50, 0, 25, 0, 50), tm.creation.icosphere(subdivisions=4, radius=21).apply_translation([25, 45.95, 25])),
}

from math import sin, cos, pi, radians
import numpy as np
from shapely.geometry import Point, box as rect

def plate(shape, t): return tm.creation.extrude_polygon(shape, t)
def rod(a, b, r=0.8): return tm.creation.cylinder(radius=r, segment=[a, b], sections=12)
def frame(pts, r=0.8): return [rod(pts[i], pts[(i + 1) % len(pts)], r) for i in range(len(pts))]
def planes(x, h, d):
    return frame([(0, 0, 0), (x, 0, 0), (x, 0, d), (0, 0, d)], .4) + frame([(0, 0, 0), (x, 0, 0), (x, h, 0), (0, h, 0)], .4)
def disc(x, y, r): return Point(x, y).buffer(r, 64)
def rev(rz): return tm.creation.revolve(np.array(rz, float), sections=72)
def cat(*p): return tm.util.concatenate(list(p))

models['p1-cylinder'] = cyl('y', [0, 30, 0], 20, 60)
models['p2-obj1'] = cut(
    join(prism_top := box(0, 65, 0, 15, -25, 25), cyl('y', [0, 7.5, 0], 25, 15), box(45, 65, 0, 45, -25, 25),
         cyl('y', [65, 22.5, 0], 25, 45), prism([(15, 14), (46, 14), (46, 45)], -5, 5)),
    cyl('y', [0, 7.5, 0], 11, 20), cyl('y', [65, 22.5, 0], 14, 60))
models['p2-obj5'] = cut(join(cyl('z', [0, 0, 19], 25, 38), cyl('z', [0, 60, 19], 12, 28),
                             box(-14, -6, 18, 56, 15, 23), box(6, 14, 18, 56, 15, 23)),
                        cyl('z', [0, 0, 19], 15, 50), cyl('z', [0, 60, 19], 6, 50))
cone = tm.creation.cone(radius=30, height=70, sections=96)
cone.apply_transform(tm.transformations.rotation_matrix(-pi / 2, [1, 0, 0]))
knife = box(-60, 60, 0, 80, -60, 60)
knife.apply_transform(tm.transformations.rotation_matrix(radians(30), [0, 0, 1], [0, 0, 0]))
knife.apply_translation([0, 28, 0])
models['p3-ellipse-section'] = cut(cone, knife)
a, b = (10, 20, 10), (50, 60, 66.6)
models['p4-line'] = cat(*planes(70, 80, 80), rod(a, b, 1.6), rod(a, (a[0], 0, a[2]), .4), rod(b, (b[0], 0, b[2]), .4),
                        rod(a, (a[0], a[1], 0), .4), rod(b, (b[0], b[1], 0), .4))
u, v = np.array([.5, 0, .866]), np.array([.866, 0, -.5])
up = v * cos(pi / 4) + np.array([0, sin(pi / 4), 0])
pts = [np.array([15, 0, 18]) + i * u + j * up for i, j in [(0, 0), (30, 0), (39.3, 28.5), (15, 46.2), (-9.3, 28.5)]]
models['p5-pentagon'] = cat(*planes(75, 55, 60), *frame(pts, 1.4))
models['p7-sketch4'] = plate(Polygon([(0, 0), (110, 0), (110, 50), (160, 50), (160, 110), (130, 130), (0, 130)])
                             .difference(disc(50, 60, 25)).difference(disc(100, 100, 15)), 10)
ring = disc(0, 15, 92.5).union(rect(-51, -98.9, 51, -60)).difference(disc(0, 0, 57.5)).difference(rect(-20, -100, 20, -45))
models['p8-sketch2'] = plate(ring, 10)
models['p9-fig2'] = models['p2-obj1'].copy()
models['p10-disc'] = cut(cyl('y', [0, 7.5, 0], 50, 15), cyl('y', [0, 15, 0], 32, 10))
models['p10-nozzle'] = cut(rev([(0, 0), (50, 0), (20, 90), (20, 140), (0, 210)]), cyl('z', [0, 0, 15], 17, 32))
holes = [disc(x, y, 10) for x in (100, 300) for y in (40, 160)] + [disc(200, y, 15) for y in (40, 160)] + [disc(x, 100, 12.5) for x in (150, 250)]
body = rect(10, 10, 390, 190).buffer(10, 16)
for h in holes: body = body.difference(h)
models['p11-plate'] = plate(body, 20)
wheel = disc(0, 0, 60).difference(disc(0, 0, 10))
from shapely import affinity
for k in range(8):
    slot = rect(20, -3, 62, 3).union(disc(20, 0, 3))
    wheel = wheel.difference(affinity.rotate(slot, 45 * k, origin=(0, 0)))
    wheel = wheel.difference(disc(70 * cos(radians(45 * k + 22.5)), 70 * sin(radians(45 * k + 22.5)), 17))
models['p12-wheel'] = plate(wheel, 10)
parts = [box(0, 200, 0, 14, 0, 220)]
for x in (30, 150):
    parts += [cut(join(box(x, x + 20, 14, 28, 60, 160), prism([(x, 28), (x + 20, 28), (x + 20, 100), (x, 100)], 90, 130),
                       cyl('x', [x + 10, 98, 110], 30, 24)), cyl('x', [x + 10, 98, 110], 10, 40))]
    parts += [cyl('y', [x + 10, 33, z], 9, 10) for z in (72, 148)]
parts += [cyl('x', [100, 98, 110], 10, 200)]
models['p13-assembly'] = cat(*parts)

# Practical 1: one model per question (flat constructions are raised rods on the XY plane)
def seg(a, b, r=0.6): return rod((a[0], a[1], 0), (b[0], b[1], 0), r * 1.6)
def dot(x, y, r=1.4): return tm.creation.icosphere(subdivisions=2, radius=r).apply_translation([x, y, 0])
def loop(pts, r=0.6): return [seg(pts[i], pts[(i + 1) % len(pts)], r) for i in range(len(pts))]
def ring(cx, cy, rad): return loop([(cx + rad * cos(t), cy + rad * sin(t)) for t in np.linspace(0, 2 * pi, 64, endpoint=False)])
def divided(n):
    p = [(30 * cos(2 * pi * i / n), 30 * sin(2 * pi * i / n)) for i in range(n)]
    return cat(*ring(0, 0, 30), *[seg((0, 0), q, .35) for q in p], *[dot(*q, 2) for q in p])
def dim(a, b, off):
    a2, b2 = (a[0] + off[0], a[1] + off[1]), (b[0] + off[0], b[1] + off[1])
    return [seg(a, a2, .25), seg(b, b2, .25), seg(a2, b2, .35), dot(*a2, 1), dot(*b2, 1)]

step = [(105 / 7 * i * cos(radians(30)), 105 / 7 * i * sin(radians(30))) for i in range(8)]
models['p1-q1'] = cat(seg((0, 0), (97, 0), .9), seg((0, 0), step[7]), *[seg(step[i], (97 / 7 * i, 0), .35) for i in range(1, 8)],
                      *[dot(*step[i]) for i in range(1, 8)], *[dot(97 / 7 * i, 0) for i in range(8)])
models['p1-q2'] = divided(8)
models['p1-q3'] = divided(12)
lines = [seg((0, 60), (80, 60), 1.4), seg((0, 50), (80, 50), .35)]
lines += [seg((x, 40), (x + 7, 40), .7) for x in range(0, 80, 11)]
lines += [seg((x, 30), (x + 14, 30), .35) for x in range(0, 70, 22)] + [seg((x + 17, 30), (x + 19, 30), .35) for x in range(0, 60, 22)]
lines += [seg((x + 14, 20), (x + 16, 20), .35) for x in range(0, 44, 22)] + [seg((x, 20), (x + 11, 20), .35) for x in range(13, 57, 22)] + [seg((0, 20), (10, 20), 1.4), seg((70, 20), (80, 20), 1.4)]
zz = [(i * 8, 10 + (3 if i % 2 else -3)) for i in range(11)]
lines += [seg(zz[i], zz[i + 1], .35) for i in range(10)]
models['p1-q4'] = cat(*lines)
models['p1-q5'] = cut(join(box(0, 55, 0, 10, 0, 30), box(0, 20, 0, 30, 0, 30), cyl('x', [10, 30, 15], 15, 20)),
                      cyl('x', [10, 30, 15], 7, 30), cyl('y', [42, 5, 15], 6, 20))
block = Polygon([(0, 0), (50, 0), (50, 16), (40, 16), (40, 44), (50, 44), (50, 60), (0, 60)]).difference(disc(20, 30, 8))
body = plate(block, 8); body.apply_translation([0, 0, -8])
models['p1-q6'] = cat(body, *dim((0, 0), (50, 0), (0, -10)), *dim((0, 0), (0, 60), (-10, 0)), *dim((50, 16), (50, 44), (10, 0)))
models['p1-q7'] = cat(body, *dim((0, 0), (20, 0), (0, -10)), *dim((0, 0), (50, 0), (0, -20)), *dim((0, 0), (0, 30), (-10, 0)), *dim((0, 0), (0, 60), (-20, 0)))
stair = plate(Polygon([(0, 0), (60, 0), (60, 8), (40, 8), (40, 18), (30, 18), (30, 28), (16, 28), (16, 38), (0, 38)]), 10)
stair.apply_translation([0, 0, -10])
xs = [0, 16, 30, 40, 60]
models['p1-q8'] = cat(stair, *[m for i in range(4) for m in dim((xs[i], 38), (xs[i + 1], 38), (0, 8))],
                      *[m for i in range(1, 5) for m in dim((0, 0), (xs[i], 0), (0, -7 * i))])
models['p1-q9'] = cat(cyl('x', [30, 0, 0], 20, 60), rod((-8, 0, 0), (68, 0, 0), .5),
                      *dim((0, -20), (60, -20), (0, -10)), *dim((60, -20), (60, 20), (12, 0)))
poly = []
for n in range(3, 8):
    R = 40 / (2 * sin(pi / n)); cy = R * cos(pi / n)
    poly += loop([(R * cos(-pi / 2 - pi / n + 2 * pi * i / n), cy + R * sin(-pi / 2 - pi / n + 2 * pi * i / n)) for i in range(n)], .5) + [dot(0, cy)]
models['p1-q10'] = cat(*poly)
def pencil(z, core):
    body = tm.creation.cylinder(radius=5, segment=[(0, 0, z), (80, 0, z)], sections=6)
    tip = tm.creation.cone(radius=5, height=16, sections=6)
    tip.apply_transform(tm.transformations.rotation_matrix(pi / 2, [0, 1, 0])); tip.apply_translation([80, 0, z])
    return [body, tip, rod((92, 0, z), (100, 0, z), core)]
models['p1-q11'] = cat(*pencil(0, .6), *pencil(18, 1.6))

# ---- One model per question, practicals 2-13 ----
WIDE = 1
def path(pts, r=0.8, closed=False):
    pts = [(*q, 0) if len(q) == 2 else tuple(q) for q in pts]
    n = len(pts) if closed else len(pts) - 1
    return [rod(pts[i], pts[(i + 1) % len(pts)], r * WIDE) for i in range(n) if np.linalg.norm(np.subtract(pts[i], pts[(i + 1) % len(pts)])) > 1e-6]
def ball(p, r=2): return tm.creation.icosphere(subdivisions=2, radius=r).apply_translation(p)
def T(a, b, n=90): return np.linspace(a, b, n)
def pol(r, t): return (r * cos(t), r * sin(t))
def circ(cx, cy, r, a=0, b=2 * pi): return [(cx + r * cos(t), cy + r * sin(t)) for t in T(a, b)]

# Practical 3: the curves
WIDE = 1.8
def conic(e, d):
    lo, hi = d / (1 + e), d / (1 - e) if e < 1 else d * 1.8
    xs = lo + (hi - lo) * (1 - np.cos(T(0, pi if e < 1 else pi / 2))) / (2 if e < 1 else 1)
    up = [(x, max((e * x) ** 2 - (x - d) ** 2, 0) ** .5) for x in xs]
    curve = up[::-1] + [(x, -y) for x, y in up[1:]]
    h = max(y for _, y in up) + 8
    return cat(*path(curve, 1.1), *path([(0, -h), (0, h)]), ball((d, 0, 0)), ball((lo, 0, 0)))
for n, (e, d) in enumerate([(2 / 3, 60), (1.4, 60), (1, 50)], 1): models[f'p3-q{n}'] = conic(e, d)
def oval(a, b, c): return cat(*path([(a * cos(t), b * sin(t)) for t in T(0, 2 * pi)], 1.1), *path([(-a, 0), (a, 0)], .4), *path([(0, -b), (0, b)], .4), ball((-c, 0, 0)), ball((c, 0, 0)))
models['p3-q4'], models['p3-q5'], models['p3-q6'] = oval(66, 45.3, 48), oval(75, 45, 60), oval(72.1, 40, 60)
u, v = np.array([65, 0]), np.array([22.5, 39])
models['p3-q7'] = cat(*path([u * cos(t) + v * sin(t) for t in T(0, 2 * pi)], 1.1), *path([u + v, v - u, -u - v, u - v], .5, True))
models['p3-q8'] = cat(*path([(x, 90 * (1 - (x / 75 - 1) ** 2)) for x in T(0, 150)], 1.2), *path([(0, 0), (150, 0), (150, 90), (0, 90)], .4, True))
ea, eb = np.array([1, 0]), np.array([cos(radians(75)), sin(radians(75))])
sp, tp = 50 / sin(radians(75)), 40 / sin(radians(75))
models['p3-q9'] = cat(*path([x * ea + sp * tp / x * eb for x in np.geomspace(18, 150, 70)], 1.1), *path([(0, 0), 160 * ea], .5), *path([(0, 0), 140 * eb], .5), ball((*(sp * ea + tp * eb), 0)))
models['p3-q10'] = cat(*path([(25 * (t - sin(t)), 25 * (1 - cos(t))) for t in T(0, 2 * pi)], 1.2), *path([(0, 0), (157, 0)], .5), *path(circ(78.5, 25, 25), .5))
def roll(R, r, out):
    k, span = (R + r if out else R - r), 2 * pi * r / R
    pts = []
    for t in T(0, span):
        a = t * k / r
        pts.append((k * cos(t) - r * cos(a), k * sin(t) - r * sin(a)) if out else (k * cos(t) + r * cos(a), k * sin(t) - r * sin(a)))
    cx, cy = pol(k, span / 2)
    return cat(*path(pts, 1.4), *path(circ(0, 0, R, 0, span), .7), *path(circ(cx, cy, r), .6))
models['p3-q11'], models['p3-q12'] = roll(75, 25, True), roll(150, 37.5, False)
def spiral(radius, a, b): return [pol(radius((t - a) / (b - a)), t) for t in T(a, b, 160)]
models['p3-q13'] = cat(*path(spiral(lambda f: 16 + 84 * f, 0, radians(144)), 1.1), *path([(0, 0), (100, 0)], .5), *path([(0, 0), pol(100, radians(144))], .5))
models['p3-q14'] = cat(*path(spiral(lambda f: 60 - 54 * f, 0, 3 * pi), .9), ball((0, 0, 0)))
models['p3-q15'] = cat(*path(spiral(lambda f: 80 * f, 0, 2 * pi), .9), *[m for r, t in [(30, 135), (40, 180)] for m in [*path([(0, 0), pol(r, radians(t))], .4), ball((*pol(r, radians(t)), 0))]])
swing = [pol(20 + 100 * f, radians(90 - 75 * (1 - abs(2 * f - 1)))) for f in T(0, 1, 120)]
models['p3-q16'] = cat(*path(swing, 1.1), *path([(0, 0), (0, 120)], .5), *path([(0, 0), pol(120, radians(15))], .5))
corner = [np.array(pol(25 / (2 * sin(pi / 5)), 2 * pi * i / 5)) for i in range(5)]
inv, start = [], np.arctan2(*(corner[4] - corner[0])[::-1])
for k in range(5):
    inv += [corner[k] + np.array(pol(25 * (k + 1), t)) for t in T(start + 2 * pi * k / 5, start + 2 * pi * (k + 1) / 5, 30)]
models['p3-q17'] = cat(*path(inv, 1.2), *path(corner, .8, True))
models['p3-q18'] = cat(*path([(60 * (cos(t) + t * sin(t)), 60 * (sin(t) - t * cos(t))) for t in T(0, pi / 2)], 1.1), *path(circ(0, 0, 60, 0, pi / 2), .8), *path([(0, 0), (60, 0)], .4), *path([(0, 0), (0, 60)], .4))

WIDE = 1
# Practical 4: points and lines between HP (floor) and VP (wall). (along XY, height, distance in front)
def space(*pts, lines=True):
    P = np.array(pts, float)
    x0, x1 = P[:, 0].min() - 15, P[:, 0].max() + 15
    y0, y1 = min(P[:, 1].min() - 10, 0), max(P[:, 1].max() + 10, 40)
    z0, z1 = min(P[:, 2].min() - 10, 0), max(P[:, 2].max() + 10, 40)
    out = frame([(x0, 0, z0), (x1, 0, z0), (x1, 0, z1), (x0, 0, z1)], .35) + frame([(x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0)], .35)
    out += [rod((x0, 0, 0), (x1, 0, 0), .9)]
    for q in P:
        out.append(ball(q, 2))
        for foot in [(q[0], 0, q[2]), (q[0], q[1], 0)]:
            if np.linalg.norm(q - foot) > .1: out.append(rod(q, foot, .35))
    if lines and len(P) == 2: out.append(rod(P[0], P[1], 1.3))
    return cat(*out)
p4 = {1: [(20, 30, 25)], 2: [(20, 40, 30)], 3: [(20, 25, 0)], 4: [(20, 20, 30)],
      5: [(0, -30, -30), (25, -30, 30), (50, 30, -30), (75, 30, 30)],
      6: [(0, 20, 10), (40, 60, 66.6)], 7: [(0, 0, 12), (29.2, 46.6, 70.1)], 8: [(0, 50, 25), (68.7, 20, 91.1)],
      9: [(0, 5, 30), (60, 40, -50)], 10: [(0, 10, 0), (40.9, 73.6, 48.8)], 11: [(0, -10, 20), (60, -62.9, -60)],
      12: [(0, 0, 0), (35, 35, 49.5)], 13: [(0, 15, 10), (43.3, 40, 46.3)], 14: [(0, 10, 30), (56.6, -70, -26.6)],
      15: [(0, 40, 5), (70, -16.6, 73.6)], 16: [(0, -20, 0), (46, -66, -62.2)], 17: [(0, 10, 60), (44.7, 62.9, 20)],
      18: [(0, 15, 55), (40, 30, 5)], 19: [(0, 0, 0), (43, 40, 74)], 20: [(5, 5, 5), (29, 25, 33)], 21: [(0, 15, 5), (20, 22.5, 15)]}
for n, pts in p4.items(): models[f'p4-q{n}'] = space(*pts, lines=n != 5)

# Practical 5: final position of each plane
def lamina(shape, tilt, turn, wall=False, gap=8):
    a_, t = radians(turn), radians(tilt)
    if wall:
        u = np.array([cos(a_), sin(a_), 0]); v = np.array([sin(a_), -cos(a_), 0]); out = np.array([0, 0, 1])
    else:
        u = np.array([cos(a_), 0, sin(a_)]); v = np.array([sin(a_), 0, -cos(a_)]); out = np.array([0, 1, 0])
    P = np.array([a * u + b * (v * cos(t) + out * sin(t)) for a, b in shape])
    low = P.min(axis=0)
    P += np.array([15 - low[0], (gap if wall else 0) - low[1], gap - low[2]])
    hi = P.max(axis=0) + 15
    n = np.cross(P[1] - P[0], P[-1] - P[0])
    n = n / np.linalg.norm(n) * .4
    face = [tm.convex.convex_hull(np.vstack([P + n, P - n]))]
    return cat(*face, *path([tuple(q) for q in P], 1, True), *frame([(0, 0, 0), (hi[0], 0, 0), (hi[0], 0, hi[2]), (0, 0, hi[2])], .35), *frame([(0, 0, 0), (hi[0], 0, 0), (hi[0], hi[1], 0), (0, hi[1], 0)], .35))
penta = [(0, 0), (30, 0), (39.3, 28.5), (15, 46.2), (-9.3, 28.5)]
hexa = [(25 * cos(radians(t)), 25 + 25 * sin(radians(t))) for t in range(-90, 270, 60)]
semi = [(40 * cos(t), 40 * sin(t)) for t in T(0, pi, 24)]
ang = [(25 * cos(t), 25 + 25 * sin(t)) for t in T(0, 2 * pi, 36)[:-1]]
p5 = [(penta, 45, 60), ([(-20, 0), (20, 0), (0, 55)], 51, 70, True, 20), (hexa, 30, 130, True, 0), (semi, 30, 45, True, 5),
      ([(0, 0), (20, 30), (0, 60), (-20, 30)], 48.2, 120, True), ([(0, 0), (30, 0), (30, 60), (0, 60)], 60, 30), (penta, 40.5, 30),
      ([(0, 0), (28.3, 28.3), (0, 56.6), (-28.3, 28.3)], 45, 45), (ang, 53.1, 60), ([(0, 0), (80, 0), (60, 34.6)], 45, 30, True, 0),
      ([(0, 0), (35.4, 35.4), (0, 70.7), (-35.4, 35.4)], 45, 120), ([(0, 0), (50, 0), (0, 86.6)], 54.7, 85)]
for n, c in enumerate(p5, 1): models[f'p5-q{n}'] = lamina(*c)

# Practical 2: the eight objects, then the three theory questions
models['p2-q1'] = models['p2-obj1'].copy()
models['p2-q5'] = models['p2-obj5'].copy()
models['p2-q2'] = cut(join(box(-40, 40, 0, 10, -24, 24), prism([(-30, 9), (30, 9), (14, 75), (-14, 75)], -16, -8), prism([(-30, 9), (30, 9), (14, 75), (-14, 75)], 8, 16),
                           cyl('z', [0, 80, 0], 20, 34), box(-10, 10, 95, 116, -12, 12)),
                      cyl('z', [0, 80, 0], 9, 50), box(-1.5, 1.5, 80, 120, -30, 30), cyl('x', [0, 108, 0], 4.5, 40), cyl('y', [-28, 5, 0], 5, 20), cyl('y', [28, 5, 0], 5, 20))
models['p2-q3'] = cut(join(box(0, 30, 0, 12, -27.5, 27.5), cyl('y', [0, 6, 0], 25, 12), box(30, 42, 0, 68, -21, 21), box(30, 80, 43, 68, -21, 21), prism([(41, 0), (70, 44), (41, 44)], -5, 5)),
                      cyl('y', [0, 6, 0], 6, 30), cyl('x', [55, 68, 0], 15, 60))
roof = prism([(0, 0), (68, 0), (68, 15), (58, 42), (10, 42), (0, 15)], 0, 68)
models['p2-q4'] = cut(roof, box(-5, 75, 27, 50, 25, 43), prism([(12, -1), (22, -1), (22, 9), (18, 9)], -1, 70), prism([(46, -1), (56, -1), (50, 9), (46, 9)], -1, 70))
models['p2-q6'] = cut(join(box(0, 88, 0, 12, 0, 76), box(44, 88, 0, 56, 0, 76), prism([(0, 12), (44, 12), (44, 56)], 0, 76), prism([(87, 0), (108, 0), (87, 24)], 28, 48)),
                      cyl('z', [0, 56, 38], 43, 90), cyl('y', [70, 50, 38], 20, 30), box(70, 92, 35, 60, 18, 58))
models['p2-q7'] = cut(join(box(0, 100, 0, 10, 0, 80), cyl('z', [50, 10, 72.5], 30, 15), box(29, 71, 0, 60, 30, 50), cyl('z', [50, 60, 40], 21, 20), side([(49, 9), (70, 9), (49, 65)], 45, 55)),
                      box(0, 100, -40, 0, -5, 90), cyl('z', [50, 10, 72.5], 20, 40), cyl('z', [50, 60, 40], 10, 40), *[cyl('y', [x, 5, z], 4, 20) for x in (10, 90) for z in (10, 70)])
models['p2-q8'] = cut(join(prism([(0, 0), (63, 0), (63, 50), (38, 50), (0, 12)], 0, 75), box(10, 30, 0, 34, 25, 50)), box(38, 70, 30, 60, 22, 53), box(20, 70, 41, 60, 22, 53))
def sheet(a, b, c, d): return frame([a, b, c, d], .6)
obj = prism([(0, 0), (30, 0), (30, 12), (12, 12), (12, 28), (0, 28)], 0, 20)
obj.apply_translation([18, 18, 18])
models['p2-q9'] = cat(obj, *sheet((0, 0, 0), (70, 0, 0), (70, 65, 0), (0, 65, 0)), *sheet((0, 0, 0), (70, 0, 0), (70, 0, 55), (0, 0, 55)))
frustum = rev([(0, 0), (10, 0), (18, 34), (0, 34)])
frustum.apply_transform(tm.transformations.rotation_matrix(-pi / 2, [0, 0, 1]))
models['p2-q10'] = cat(frustum, *path(circ(60, 0, 18), .8), *path(circ(60, 0, 10), .8), *path([(-8, 0), (84, 0)], .3))
models['p2-q11'] = cat(*sheet((0, 0, -40), (60, 0, -40), (60, 0, 40), (0, 0, 40)), *sheet((0, -40, 0), (60, -40, 0), (60, 40, 0), (0, 40, 0)),
                       *[ball((30, y, z), 4) for y in (-20, 20) for z in (-20, 20)])

# Practical 6 figures 2 and 6
models['p6-q2'] = cut(join(box(0, 60, 0, 30, 0, 60), prism([(0, 29), (40, 29), (40, 60)], 0, 60), box(40, 60, 29, 60, 0, 60)), cyl('x', [50, 60, 30], 15, 40), box(20, 40, -1, 10, -1, 61))
models['p6-q6'] = cut(join(box(0, 80, 0, 10, 0, 40), box(35, 80, 0, 35, 0, 30), prism([(0, 9), (36, 9), (36, 35)], 10, 30)), cyl('z', [57.5, 35, 15], 12.5, 40))
for n in (1, 3, 4, 5, 7, 8): models[f'p6-q{n}'] = models[f'p6-fig{n}'].copy()

# Practicals 7-13
half = [(0, 48), (0, -48)]
arcs = [path(circ(0, 48 - r, r, -pi / 2, pi / 2), .7) + path(circ(0, -r, 48 - r, pi / 2, 3 * pi / 2), .7) for r in (12, 24, 36)]
models['p7-q1'] = cat(*path(circ(0, 0, 48), .9), *[m for g in arcs for m in g])
def holed(shape, holes, t=8):
    for x, y, r in holes: shape = shape.difference(disc(x, y, r))
    return plate(shape, t)
flange = Polygon([(-40, -15), (-10, -40), (10, -40), (10, -25), (30, -25), (40, -15), (40, 15), (30, 25), (10, 25), (10, 40), (-10, 40), (-40, 15)])
models['p7-q2'] = holed(flange, [(0, 0, 20), (-30, 0, 5), (0, 30, 5), (0, -30, 5), (30, 15, 5), (30, -15, 5)])
models['p7-q3'] = holed(Polygon([(0, 0), (111, 0), (111, 12), (75, 12), (68, 18), (57, 25), (0, 25)]), [(x, 5.7, 2.5) for x in (33.5, 56, 78.5, 101)])
models['p7-q4'] = models['p7-sketch4'].copy()
models['p8-q1'] = plate(Polygon([(-100, 0), (100, 0), (100, 50), (60, 50), (60, 120), (80, 120), (80, 175), (50, 175), (50, 200), (-50, 200), (-50, 175), (-80, 175), (-80, 120), (-60, 120), (-60, 50), (-100, 50)]), 15)
models['p8-q2'] = models['p8-sketch2'].copy()
from shapely.geometry import LineString
def arm(r, a, b): return [(144 + r * cos(radians(t)), r * sin(radians(t))) for t in T(a, b, 30)]
lever = LineString([(0, 0), (144, 0)]).buffer(21).union(LineString(arm(84, 120, 176)).buffer(18))
lever = lever.difference(LineString(arm(84, 120, 165)).buffer(6))
models['p8-q3'] = holed(lever, [(0, 0, 7), (144, 0, 7)])
for n, m in enumerate(['p2-q8', 'p2-q1', 'p2-q7', 'p2-q4'], 1): models[f'p9-q{n}'] = models[m].copy()
tor = tm.creation.torus(major_radius=14, minor_radius=5)
tor.apply_transform(tm.transformations.rotation_matrix(pi / 2, [1, 0, 0])); tor.apply_translation([95, 5, 0])
egg = tm.creation.icosphere(subdivisions=3, radius=1); egg.apply_scale([18, 12, 12]); egg.apply_translation([135, 12, 0])
cn = tm.creation.cone(radius=15, height=34, sections=64); cn.apply_transform(tm.transformations.rotation_matrix(-pi / 2, [1, 0, 0])); cn.apply_translation([32, 0, 0])
models['p10-q1'] = cat(cyl('y', [0, 17, 0], 10, 34), cn, ball((64, 14, 0), 14), tor, egg)
models['p10-q2'] = models['p10-disc'].copy()
models['p10-q4'] = models['p10-nozzle'].copy()
pulley = rev([(14, 0), (50, 0), (50, 8), (39, 17), (50, 26), (50, 34), (14, 34), (14, 0)])
models['p10-q3'] = cut(pulley, box(0, 60, 0, 60, -5, 40))
models['p11-q1'] = cut(join(box(0, 90, 0, 10, 0, 70), box(30, 60, 0, 50, 0, 20), prism([(4, 9), (31, 9), (31, 40)], 6, 14), prism([(59, 9), (86, 9), (59, 40)], 6, 14)),
                       cyl('y', [45, 30, 10], 6, 60), *[cyl('y', [x, 5, z], 6, 20) for x in (12, 78) for z in (30, 58)])
tray = tm.convex.convex_hull([[x, 0, z] for x in (10, 90) for z in (6, 34)] + [[x, 50, z] for x in (0, 100) for z in (0, 40)])
hollow = tm.convex.convex_hull([[x, 5, z] for x in (15, 85) for z in (10, 30)] + [[x, 51, z] for x in (5, 95) for z in (5, 35)])
models['p11-q2'] = cut(tray, hollow)
models['p11-q3'] = models['p11-plate'].copy()
models['p12-q1'] = models['p12-wheel'].copy()
models['p13-q1'] = models['p13-assembly'].copy()

OUT.mkdir(parents=True, exist_ok=True)
for name, mesh in models.items():
    mesh.unmerge_vertices()
    mesh.export(OUT / f'{name}.glb')
    print(name, mesh.extents.round(1).tolist())
