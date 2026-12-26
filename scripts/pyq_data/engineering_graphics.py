# Boxes: (page, left, top, right, bottom) on a 1308x924 two-page view.
from .basic_electronics import q
NAME, SLUG, CODE = "Engineering Graphics and Design", "engineering-graphics", "102ES"

def a(t, b):  # S25 Q1(a) items
    return (1, 780, t, 1215, b)

CHAPTERS = [
("1. Introduction", [
 ("Standards, lines and dimensioning", 2, [
  q("S25","1(a) I",1,(1,712,415,1262,444), r"**Answer:** **SP 46** (Engineering Drawing Practice for Schools and Colleges), by the Bureau of Indian Standards."),
  q("S26","1(a)",1,(1,712,375,1262,408), r"**Answer:** a **dashed (hidden) line**, thin short dashes. It shows edges that exist but cannot be seen from that direction."),
  q("S26","1(b)",2,(1,712,421,1262,455), r"""
**Answer:** the **unidirectional system**. In it every dimension reads from the bottom of the sheet (horizontally). In the aligned system the figures would turn to follow the dimension line."""),
  q("S26","1(c)",2,(1,712,467,1262,499), r"""
Radius $100\pi = 314.2$ mm will not fit, so use scale **1:5**, giving $R = 62.8$ mm.

1. Draw the diameter and the semicircle.
2. With the compass at radius $R$, cut the arc from both ends. This gives the $60^\circ$ and $120^\circ$ points.
3. Bisect each $60^\circ$ part to get six parts of $30^\circ$.""")])]),

("2. Engineering curves", [
 ("Conic sections (ellipse, parabola, hyperbola)", 5, [
  q("S25","1(a) IV",1,(1,712,491,1262,507), r"**Answer:** $x = a\cos\theta,\quad y = b\sin\theta$"),
  q("S25","2(b)",3,(2,65,154,620,185), r"""
**Answer:** with $\theta$ the angle of the cutting plane to the axis and $\alpha$ the half cone angle:
- **Ellipse:** the plane cuts all generators, inclined to the axis ($\theta > \alpha$, not $90^\circ$).
- **Parabola:** the plane is parallel to one generator ($\theta = \alpha$).
- **Hyperbola:** the plane is steeper than the generator, often parallel to the axis ($\theta < \alpha$)."""),
  q("S25","1(b)",5,(1,712,550,1262,639), r"""
The curve is an **ellipse** with foci A and B.
$a = 70,\ c = 50,\ b=\sqrt{70^2-50^2}=49$ mm.

1. Draw AB = 100 and the major axis of 140 about its middle O.
2. Arcs of circles: mark points between A and O. Using the two parts of 140 as radii from A and B, cut arcs and join the points.
3. The point 70 from A is also 70 from B, so it is an **end of the minor axis**.
4. There the **tangent** is parallel to AB and the **normal** is along the minor axis."""),
  q("S26","2(b)",5,(1,712,558,1262,607), r"""
Vertices 100 apart gives $a=50$. Directrices 150 apart gives $2a/e=150$, so $e=\tfrac23$, $c=ae=33.3$, $b=37.3$ mm.

1. Draw the major axis 100 and minor axis 74.5.
2. **Arcs of circles (one half):** find foci with radius 50 from a minor axis end. Pick points between the foci; use their distances to the two vertices as radii from the foci.
3. **Concentric circles (other half):** draw circles of radius 50 and 37.3, divide into equal angles, take horizontals from the small circle and verticals from the large one. Join where they meet.""")]),
 ("Involute, spiral and loci", 6, [
  q("S25","1(c)",6,(1,712,649,1262,754), r"""
The curve is an **involute**. The string lies along AB with 105 mm free beyond B.

1. Draw the hexagon and string, with G 130 from A.
2. Take $60^\circ$ arcs about B, C, D, E, F with radii **105, 80, 55, 30, 5**. They give the path of G.
3. Midpoint M is 65 from A, so 40 beyond B: draw radius **40** about B, then **15** about C. After that M lies on side CD and stops moving."""),
  q("S25","1(c) OR",6,[(1,712,795,1262,853),(2,65,79,620,96)], r"""
1. Draw OA = 100 vertical. It swings $90^\circ$ left and $90^\circ$ back.
2. Divide into 12 steps of $15^\circ$ (6 out, 6 back).
3. P goes from 10 mm to 100 mm from O, so it moves $90/12 = 7.5$ mm each step.
4. On rod position $i$, mark P at radius $10+7.5i$. Join the points smoothly.

**Curve:** Archimedean spiral."""),
  q("S26","2(a)",5,(1,712,510,1262,547), r"""
1. **General method:** draw side AB = 40, its perpendicular bisector, mark centres for a square (4) and hexagon (6), and step the same gap up to centre 8. Draw the circle and step off 8 sides.
2. String length $=8\times40=320$ mm.
3. Extend each side in turn and draw arcs with radii **40, 80, 120, 160, 200, 240, 280, 320** about successive corners."""),
  q("S26","2(c)",5,(1,712,620,1262,655), r"""
1. Radius vectors every $30^\circ$: 12 lines from O.
2. Start at 15 mm and add 5 mm per line: $15, 20, 25, \ldots, 75$ mm (at $360^\circ$).
3. Join the points with a smooth curve."""),
  q("S26","2(c) OR",5,(1,785,665,1215,775), r"""
The link swings $40^\circ$ right, $80^\circ$ left, then $40^\circ$ back: $160^\circ$ in all.

1. Draw the centre line 150 long and the extreme positions at $40^\circ$ each side.
2. Divide the motion into 16 steps of $10^\circ$.
3. P goes from 22 to 150 mm, so $128/16 = 8$ mm per step.
4. Mark radius $22+8i$ on position $i$ in order (right, back through centre, left, back to centre) and join.""")])]),

("3. Projections of points, lines and planes", [
 ("Projections of points", 3, [
  q("S25","1(a) III",1,(1,712,461,1262,493), r"**Answer:** the point is in the **fourth quadrant**. Front view $p'$ is **50 mm below XY**; top view $p$ is **20 mm below XY**."),
  q("S26","4(a)",1,(2,65,121,620,160), r"""
Front view 50 below XY means 50 below the H.P. The top view is 30 above that, so 20 below XY, which means 20 in front of the V.P.

**Answer:** 50 mm below H.P., 20 mm in front of V.P. (fourth quadrant).""")]),
 ("Projections of lines", 8, [
  q("S25","3(b)",6,(2,65,611,620,698), r"""
Distances across the V.P.: $\Delta y = 20+60 = 80$. End projectors: $\Delta x = 60$.
$$TL=\frac{80}{\sin45^\circ}=113.1\ \text{mm}$$
$$\Delta z=\sqrt{TL^2-80^2-60^2}=52.9,\qquad \theta=\sin^{-1}\frac{\Delta z}{TL}$$
**Answer:** true length $113.1$ mm, $\theta \approx 27.9^\circ$ to the H.P. (B is 62.9 mm below the H.P.)

**Draw:** $a'$ 10 below XY, $a$ 20 below; $b$ 60 above XY, $b'$ 62.9 below."""),
  q("S25","3(b) OR",6,(2,65,724,620,815), r"""
$\Delta x = 50\cos30^\circ=43.3$, height rise $\Delta z=25$, depth $\Delta y = 43.3\tan40^\circ = 36.3$.
$$TL=\sqrt{43.3^2+25^2+36.3^2}$$
**Answer:** $TL\approx61.8$ mm, $\theta\approx23.9^\circ$ to H.P., $\phi\approx36^\circ$ to V.P.

**Draw:** $m'$ 15 above XY, $m$ 10 below; $m'n'=50$ at $30^\circ$; top view at $40^\circ$. Rotate each view parallel to XY to show the true length."""),
  q("S26","4(b)",7,(2,65,168,620,252), r"""
$\Delta z=\sqrt{90^2-70^2}=56.6$ mm.
$$TL=\frac{\Delta z}{\sin30^\circ}=113.1\ \text{mm}$$
Top view length $=TL\cos30^\circ=98$, so $\Delta y=\sqrt{98^2-70^2}=68.6$ mm.

**Answer:** true length $113.1$ mm, inclination with V.P. $\phi\approx37.3^\circ$. B is 16.6 mm below H.P. and 73.6 mm in front of V.P.""")]),
 ("Projections of planes", 8, [
  q("S25","3(c)",5,[(2,65,825,620,844),(2,720,82,1262,133)], r"""
The top view of the 60 side is 30, so $\cos\theta=30/60$ and the plate is at $\theta=60^\circ$ to the H.P.

1. **Stage 1:** plate flat on the H.P. with the 30 side perpendicular to XY.
2. **Stage 2:** tilt until the top view is a $30\times30$ square.
3. **Stage 3:** turn that top view so the side lying in the H.P. is at $30^\circ$ to XY, then project the front view.

**Answer:** inclination with H.P. $=60^\circ$."""),
  q("S26","4(c)",7,(2,65,260,620,342), r"""
An equilateral front view with base 40 has height $34.6$. So
$$\cos\phi=\frac{34.6}{55}$$
**Answer:** the plane is at $\phi\approx51^\circ$ to the V.P.

1. Start with the plane parallel to the V.P.: draw the true triangle in the front view with base AB perpendicular to XY.
2. Tilt it in the top view until the front view height is 34.6.
3. Turn that front view so AB is at $70^\circ$ to XY (the paper prints "700", meaning $70^\circ$), and project the top view with AB 20 from the V.P.""")])]),

("4. Orthographic and isometric projections", [
 ("Orthographic views", 6, [
  q("S25","2(a)",3,(2,65,107,620,142), r"""
| First angle | Third angle |
|---|---|
| Object between observer and plane | Plane between observer and object |
| Top view **below** the front view | Top view **above** the front view |
| Left side view drawn on the **right** | Left side view drawn on the **left** |
| Used in India and Europe | Used in the USA |"""),
  q("S25","2(c)",8,(2,65,184,620,505), r"""
1. Look along the arrow for the **front view**: it shows the long face ($40+30$) with the step and the slope.
2. **Left hand side view:** the end with the R10 half-round groove, width 40. In first angle it goes to the **right** of the front view.
3. **Top view** goes **below** the front view: show the groove, the slot (width 16) and the slope edges.
4. Use dashed lines for hidden edges, centre lines for the groove, and copy the dimensions from the figure."""),
  q("S26","3",10,[(1,712,770,1262,808), (2,825,80,1175,480)], r"""
1. Look along the arrow for the **front view**.
2. Draw the **top view below** it (first angle) and the **side view** beside it.
3. Key features: the R25 rounded top with a Ø25 hole, the R24 lug with a Ø20 hole, the slanting rib 15 thick, and the notched block on the front.
4. Show hidden edges dashed, add centre lines to holes, then dimension.""")]),
 ("Isometric views and projections", 6, [
  q("S25","1(a) II",1,(1,712,445,1262,461), r"**Answer:** a **circle of radius 50 mm**. A sphere looks the same from every direction, so its isometric projection keeps the true radius."),
  q("S25","1(a) V",1,(1,712,507,1262,537), r"""
Isometric projection length $\approx 0.816 \times$ true length.

**Answer:** true length $=16/0.816\approx19.6$ cm"""),
  q("S25","4(b)",8,(2,720,190,1262,570), r"""
1. Read the overall width, depth and height from the three views and box out the object.
2. Draw the isometric axes at $30^\circ$ and mark the box.
3. Transfer the slots and sloping sides point by point; sloping lines are found by their end points.
4. Use true dimensions (isometric **view**, not projection). Leave hidden lines out."""),
  q("S26","5",7,[(2,75,355,605,385), (2,830,495,1180,830)], r"""
1. Base plate $120\times40\times15$.
2. In the middle, the U-shaped arch: outer R30, inner R15, with its centre 35 above the bottom.
3. Two Ø15 holes, 15 from the ends and 20 from the edge.
4. Draw arcs and circles as isometric ellipses using the **four-centre method**.""")])]),

("5. 3D geometric modelling", [
 ("Modelling features", 3, [
  q("S25","3(a)",4,(2,65,565,620,600), r"""
- **Extrude:** pushes a closed sketch in a straight line to add depth. Parameters: profile, start, direction, distance or extent, taper angle, operation (join, cut, intersect, new body).
- **Revolve:** spins a profile about an axis. Parameters: profile, axis, angle, direction, operation.

**Sketch:** a rectangle pulled into a box; the same rectangle spun into a cylinder."""),
  q("S25","4(c)",3,(2,720,575,1262,807), r"""
**Procedure (2 sketches at minimum):**
1. Sketch 1 on the base plane: the outer circles of both bosses (centres 100 apart) joined by tangent lines.
2. Extrude each region to its own height (large boss, small boss and web, as dimensioned).
3. Sketch 2 on top: the two hole circles. Extrude as a cut through all.

One sketch can be reused for several extrudes by picking different regions."""),
  q("S26","6(a)",2,(2,65,398,620,434), r"**Answer:** **Extrude** for a plain cylinder: one circle and one length. Use **Revolve** when the diameter changes along the axis (steps, grooves, chamfers), since one profile makes them all."),
  q("S26","6(b)",2,(2,65,443,620,482), r"**Answer:** use **Hole** for drilled, tapped, counterbored or countersunk holes: it stores standard sizes and threads and shows correctly on drawings. Extrude Cut only removes a sketched shape, fine for odd-shaped openings."),
  q("S26","6(c)",2,(2,65,490,620,527), r"**Answer:** a pattern places all holes from one feature, with exact spacing. Changing the count or diameter once updates them all, so it is faster and has fewer mistakes."),
  q("S26","6(d)",2,(2,65,535,620,572), r"**Answer:** **Rib** makes a thin wall from a single open line, sets the thickness and extends it to meet the faces. Extrude needs a fully closed profile and manual trimming.")])]),

("6. Assembly and animation", [
 ("Assembly joints", 3, [
  q("S25","4(a)",4,(2,720,143,1262,179), r"""
**Answer:** Fusion 360 joints: **Rigid, Revolute, Slider, Cylindrical, Pin-slot, Planar, Ball**.
- **Revolute:** one rotation about an axis, for example a hinge or a wheel.
- **Slider:** one straight-line movement, for example a drawer or a piston.""")])])]
