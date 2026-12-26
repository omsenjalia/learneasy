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

OUT.mkdir(parents=True, exist_ok=True)
for name, mesh in models.items():
    mesh.unmerge_vertices()
    mesh.export(OUT / f'{name}.glb')
    print(name, mesh.extents.round(1).tolist())
