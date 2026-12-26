---
title: "PYQ: Engineering curves"
---

[All PYQ subjects](/pyq)

# Engineering Graphics and Design: 2. Engineering curves

Scores use these papers: Summer 2025, Summer 2026. Hardness is an AI estimate. Marks include both sides of an OR choice.

:::caution
Only 2 papers so far, so treat the scores as a rough guide.
:::

## Involute, spiral and loci

**Asked 5 times, in 2 of 2 papers. Topic score: 8.7/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 10/10 | 6/10 | 10/10 (27 marks) |

### Summer 2025, Q1(c) (6 marks)

![Summer 2025 question 1(c)](pathname:///pyq/engineering-graphics/S25-1c.png)

<details>
<summary>Show solution</summary>

The curve is an **involute**. The string lies along AB with 105 mm free beyond B.

1. Draw the hexagon and string, with G 130 from A.
2. Take $60^\circ$ arcs about B, C, D, E, F with radii **105, 80, 55, 30, 5**. They give the path of G.
3. Midpoint M is 65 from A, so 40 beyond B: draw radius **40** about B, then **15** about C. After that M lies on side CD and stops moving.

![Solution drawing](pathname:///pyq/engineering-graphics/sol-S25-1c.png)

*Check sizes against the steps; the picture is not to scale.*

</details>

### Summer 2025, Q1(c) OR (6 marks)

![Summer 2025 question 1(c) OR](pathname:///pyq/engineering-graphics/S25-1cOR.png)

<details>
<summary>Show solution</summary>

1. Draw OA = 100 vertical. It swings $90^\circ$ left and $90^\circ$ back.
2. Divide into 12 steps of $15^\circ$ (6 out, 6 back).
3. P goes from 10 mm to 100 mm from O, so it moves $90/12 = 7.5$ mm each step.
4. On rod position $i$, mark P at radius $10+7.5i$. Join the points smoothly.

**Curve:** Archimedean spiral.

![Solution drawing](pathname:///pyq/engineering-graphics/sol-S25-1cOR.png)

*Check sizes against the steps; the picture is not to scale.*

</details>

### Summer 2026, Q2(a) (5 marks)

![Summer 2026 question 2(a)](pathname:///pyq/engineering-graphics/S26-2a.png)

<details>
<summary>Show solution</summary>

1. **General method:** draw side AB = 40, its perpendicular bisector, mark centres for a square (4) and hexagon (6), and step the same gap up to centre 8. Draw the circle and step off 8 sides.
2. String length $=8\times40=320$ mm.
3. Extend each side in turn and draw arcs with radii **40, 80, 120, 160, 200, 240, 280, 320** about successive corners.

![Solution drawing](pathname:///pyq/engineering-graphics/sol-S26-2a.png)

*Check sizes against the steps; the picture is not to scale.*

</details>

### Summer 2026, Q2(c) (5 marks)

![Summer 2026 question 2(c)](pathname:///pyq/engineering-graphics/S26-2c.png)

<details>
<summary>Show solution</summary>

1. Radius vectors every $30^\circ$: 12 lines from O.
2. Start at 15 mm and add 5 mm per line: $15, 20, 25, \ldots, 75$ mm (at $360^\circ$).
3. Join the points with a smooth curve.

![Solution drawing](pathname:///pyq/engineering-graphics/sol-S26-2c.png)

*Check sizes against the steps; the picture is not to scale.*

</details>

### Summer 2026, Q2(c) OR (5 marks)

![Summer 2026 question 2(c) OR](pathname:///pyq/engineering-graphics/S26-2cOR.png)

<details>
<summary>Show solution</summary>

The link swings $40^\circ$ right, $80^\circ$ left, then $40^\circ$ back: $160^\circ$ in all.

1. Draw the centre line 150 long and the extreme positions at $40^\circ$ each side.
2. Divide the motion into 16 steps of $10^\circ$.
3. P goes from 22 to 150 mm, so $128/16 = 8$ mm per step.
4. Mark radius $22+8i$ on position $i$ in order (right, back through centre, left, back to centre) and join.

![Solution drawing](pathname:///pyq/engineering-graphics/sol-S26-2cOR.png)

*Check sizes against the steps; the picture is not to scale.*

</details>

## Conic sections (ellipse, parabola, hyperbola)

**Asked 4 times, in 2 of 2 papers. Topic score: 6.3/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 9/10 | 5/10 | 5/10 (14 marks) |

### Summer 2025, Q1(a) IV (1 mark)

![Summer 2025 question 1(a) IV](pathname:///pyq/engineering-graphics/S25-1aIV.png)

<details>
<summary>Show solution</summary>

**Answer:** $x = a\cos\theta,\quad y = b\sin\theta$

</details>

### Summer 2025, Q2(b) (3 marks)

![Summer 2025 question 2(b)](pathname:///pyq/engineering-graphics/S25-2b.png)

<details>
<summary>Show solution</summary>

**Answer:** with $\theta$ the angle of the cutting plane to the axis and $\alpha$ the half cone angle:
- **Ellipse:** the plane cuts all generators, inclined to the axis ($\theta > \alpha$, not $90^\circ$).
- **Parabola:** the plane is parallel to one generator ($\theta = \alpha$).
- **Hyperbola:** the plane is steeper than the generator, often parallel to the axis ($\theta < \alpha$).

</details>

### Summer 2025, Q1(b) (5 marks)

![Summer 2025 question 1(b)](pathname:///pyq/engineering-graphics/S25-1b.png)

<details>
<summary>Show solution</summary>

The curve is an **ellipse** with foci A and B.
$a = 70,\ c = 50,\ b=\sqrt{70^2-50^2}=49$ mm.

1. Draw AB = 100 and the major axis of 140 about its middle O.
2. Arcs of circles: mark points between A and O. Using the two parts of 140 as radii from A and B, cut arcs and join the points.
3. The point 70 from A is also 70 from B, so it is an **end of the minor axis**.
4. There the **tangent** is parallel to AB and the **normal** is along the minor axis.

![Solution drawing](pathname:///pyq/engineering-graphics/sol-S25-1b.png)

*Check sizes against the steps; the picture is not to scale.*

</details>

### Summer 2026, Q2(b) (5 marks)

![Summer 2026 question 2(b)](pathname:///pyq/engineering-graphics/S26-2b.png)

<details>
<summary>Show solution</summary>

Vertices 100 apart gives $a=50$. Directrices 150 apart gives $2a/e=150$, so $e=\tfrac23$, $c=ae=33.3$, $b=37.3$ mm.

1. Draw the major axis 100 and minor axis 74.5.
2. **Arcs of circles (one half):** find foci with radius 50 from a minor axis end. Pick points between the foci; use their distances to the two vertices as radii from the foci.
3. **Concentric circles (other half):** draw circles of radius 50 and 37.3, divide into equal angles, take horizontals from the small circle and verticals from the large one. Join where they meet.

![Solution drawing](pathname:///pyq/engineering-graphics/sol-S26-2b.png)

*Check sizes against the steps; the picture is not to scale.*

</details>

import PaginatorNavLink from '@theme/PaginatorNavLink';

<nav className="pagination-nav" aria-label="Engineering Graphics and Design chapters">
<PaginatorNavLink subLabel="Previous" title="1. Introduction" permalink="/pyq/engineering-graphics/1-introduction" isNext={false} />
<PaginatorNavLink subLabel="Next" title="3. Projections of points, lines and planes" permalink="/pyq/engineering-graphics/3-projections-of-points-lines-and-planes" isNext={true} />
</nav>
