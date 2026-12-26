---
title: "PYQ: 3D geometric modelling"
---

[All PYQ subjects](/pyq)

# Engineering Graphics and Design: 5. 3D geometric modelling

Scores use these papers: Summer 2025, Summer 2026. Hardness is an AI estimate. Marks include both sides of an OR choice.

:::caution
Only 2 papers so far, so treat the scores as a rough guide.
:::

## Modelling features

**Asked 6 times, in 2 of 2 papers. Topic score: 6.3/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 10/10 | 3/10 | 6/10 (15 marks) |

### Summer 2025, Q3(a) (4 marks)

![Summer 2025 question 3(a)](pathname:///pyq/engineering-graphics/S25-3a.png)

<details>
<summary>Show solution</summary>

- **Extrude:** pushes a closed sketch in a straight line to add depth. Parameters: profile, start, direction, distance or extent, taper angle, operation (join, cut, intersect, new body).
- **Revolve:** spins a profile about an axis. Parameters: profile, axis, angle, direction, operation.

**Sketch:** a rectangle pulled into a box; the same rectangle spun into a cylinder.

</details>

### Summer 2025, Q4(c) (3 marks)

![Summer 2025 question 4(c)](pathname:///pyq/engineering-graphics/S25-4c.png)

<details>
<summary>Show solution</summary>

**Procedure (2 sketches at minimum):**
1. Sketch 1 on the base plane: the outer circles of both bosses (centres 100 apart) joined by tangent lines.
2. Extrude each region to its own height (large boss, small boss and web, as dimensioned).
3. Sketch 2 on top: the two hole circles. Extrude as a cut through all.

One sketch can be reused for several extrudes by picking different regions.

</details>

### Summer 2026, Q6(a) (2 marks)

![Summer 2026 question 6(a)](pathname:///pyq/engineering-graphics/S26-6a.png)

<details>
<summary>Show solution</summary>

**Answer:** **Extrude** for a plain cylinder: one circle and one length. Use **Revolve** when the diameter changes along the axis (steps, grooves, chamfers), since one profile makes them all.

</details>

### Summer 2026, Q6(b) (2 marks)

![Summer 2026 question 6(b)](pathname:///pyq/engineering-graphics/S26-6b.png)

<details>
<summary>Show solution</summary>

**Answer:** use **Hole** for drilled, tapped, counterbored or countersunk holes: it stores standard sizes and threads and shows correctly on drawings. Extrude Cut only removes a sketched shape, fine for odd-shaped openings.

</details>

### Summer 2026, Q6(c) (2 marks)

![Summer 2026 question 6(c)](pathname:///pyq/engineering-graphics/S26-6c.png)

<details>
<summary>Show solution</summary>

**Answer:** a pattern places all holes from one feature, with exact spacing. Changing the count or diameter once updates them all, so it is faster and has fewer mistakes.

</details>

### Summer 2026, Q6(d) (2 marks)

![Summer 2026 question 6(d)](pathname:///pyq/engineering-graphics/S26-6d.png)

<details>
<summary>Show solution</summary>

**Answer:** **Rib** makes a thin wall from a single open line, sets the thickness and extends it to meet the faces. Extrude needs a fully closed profile and manual trimming.

</details>

import PaginatorNavLink from '@theme/PaginatorNavLink';

<nav className="pagination-nav" aria-label="Engineering Graphics and Design chapters">
<PaginatorNavLink subLabel="Previous" title="4. Orthographic and isometric projections" permalink="/pyq/engineering-graphics/4-orthographic-and-isometric-projections" isNext={false} />
<PaginatorNavLink subLabel="Next" title="6. Assembly and animation" permalink="/pyq/engineering-graphics/6-assembly-and-animation" isNext={true} />
</nav>
