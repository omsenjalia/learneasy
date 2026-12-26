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

OUT.mkdir(parents=True, exist_ok=True)
for name, mesh in models.items():
    mesh.unmerge_vertices()
    mesh.export(OUT / f'{name}.glb')
    print(name, mesh.extents.round(1).tolist())
