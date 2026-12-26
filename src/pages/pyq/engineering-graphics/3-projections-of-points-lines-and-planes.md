---
title: "PYQ: Projections of points, lines and planes"
---

[All PYQ subjects](/pyq)

# Engineering Graphics and Design: 3. Projections of points, lines and planes

Scores use these papers: Summer 2025, Summer 2026. Hardness is an AI estimate. Marks include both sides of an OR choice.

:::caution
Only 2 papers so far, so treat the scores as a rough guide.
:::

## Projections of lines

**Asked 3 times, in 2 of 2 papers. Topic score: 7.7/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 8/10 | 8/10 | 7/10 (19 marks) |

### Summer 2025, Q3(b) (6 marks)

![Summer 2025 question 3(b)](pathname:///pyq/engineering-graphics/S25-3b.png)

<details>
<summary>Show solution</summary>

Distances across the V.P.: $\Delta y = 20+60 = 80$. End projectors: $\Delta x = 60$.
$$TL=\frac{80}{\sin45^\circ}=113.1\ \text{mm}$$
$$\Delta z=\sqrt{TL^2-80^2-60^2}=52.9,\qquad \theta=\sin^{-1}\frac{\Delta z}{TL}$$
**Answer:** true length $113.1$ mm, $\theta \approx 27.9^\circ$ to the H.P. (B is 62.9 mm below the H.P.)

**Draw:** $a'$ 10 below XY, $a$ 20 below; $b$ 60 above XY, $b'$ 62.9 below.

</details>

### Summer 2025, Q3(b) OR (6 marks)

![Summer 2025 question 3(b) OR](pathname:///pyq/engineering-graphics/S25-3bOR.png)

<details>
<summary>Show solution</summary>

$\Delta x = 50\cos30^\circ=43.3$, height rise $\Delta z=25$, depth $\Delta y = 43.3\tan40^\circ = 36.3$.
$$TL=\sqrt{43.3^2+25^2+36.3^2}$$
**Answer:** $TL\approx61.8$ mm, $\theta\approx23.9^\circ$ to H.P., $\phi\approx36^\circ$ to V.P.

**Draw:** $m'$ 15 above XY, $m$ 10 below; $m'n'=50$ at $30^\circ$; top view at $40^\circ$. Rotate each view parallel to XY to show the true length.

</details>

### Summer 2026, Q4(b) (7 marks)

![Summer 2026 question 4(b)](pathname:///pyq/engineering-graphics/S26-4b.png)

<details>
<summary>Show solution</summary>

$\Delta z=\sqrt{90^2-70^2}=56.6$ mm.
$$TL=\frac{\Delta z}{\sin30^\circ}=113.1\ \text{mm}$$
Top view length $=TL\cos30^\circ=98$, so $\Delta y=\sqrt{98^2-70^2}=68.6$ mm.

**Answer:** true length $113.1$ mm, inclination with V.P. $\phi\approx37.3^\circ$. B is 16.6 mm below H.P. and 73.6 mm in front of V.P.

</details>

## Projections of planes

**Asked 2 times, in 2 of 2 papers. Topic score: 6.3/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 7/10 | 8/10 | 4/10 (12 marks) |

### Summer 2025, Q3(c) (5 marks)

![Summer 2025 question 3(c)](pathname:///pyq/engineering-graphics/S25-3c.png)

<details>
<summary>Show solution</summary>

The top view of the 60 side is 30, so $\cos\theta=30/60$ and the plate is at $\theta=60^\circ$ to the H.P.

1. **Stage 1:** plate flat on the H.P. with the 30 side perpendicular to XY.
2. **Stage 2:** tilt until the top view is a $30\times30$ square.
3. **Stage 3:** turn that top view so the side lying in the H.P. is at $30^\circ$ to XY, then project the front view.

**Answer:** inclination with H.P. $=60^\circ$.

</details>

### Summer 2026, Q4(c) (7 marks)

![Summer 2026 question 4(c)](pathname:///pyq/engineering-graphics/S26-4c.png)

<details>
<summary>Show solution</summary>

An equilateral front view with base 40 has height $34.6$. So
$$\cos\phi=\frac{34.6}{55}$$
**Answer:** the plane is at $\phi\approx51^\circ$ to the V.P.

1. Start with the plane parallel to the V.P.: draw the true triangle in the front view with base AB perpendicular to XY.
2. Tilt it in the top view until the front view height is 34.6.
3. Turn that front view so AB is at $70^\circ$ to XY (the paper prints "700", meaning $70^\circ$), and project the top view with AB 20 from the V.P.

</details>

## Projections of points

**Asked 2 times, in 2 of 2 papers. Topic score: 3.7/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 7/10 | 3/10 | 1/10 (2 marks) |

### Summer 2025, Q1(a) III (1 mark)

![Summer 2025 question 1(a) III](pathname:///pyq/engineering-graphics/S25-1aIII.png)

<details>
<summary>Show solution</summary>

**Answer:** the point is in the **fourth quadrant**. Front view $p'$ is **50 mm below XY**; top view $p$ is **20 mm below XY**.

</details>

### Summer 2026, Q4(a) (1 mark)

![Summer 2026 question 4(a)](pathname:///pyq/engineering-graphics/S26-4a.png)

<details>
<summary>Show solution</summary>

Front view 50 below XY means 50 below the H.P. The top view is 30 above that, so 20 below XY, which means 20 in front of the V.P.

**Answer:** 50 mm below H.P., 20 mm in front of V.P. (fourth quadrant).

</details>

import PaginatorNavLink from '@theme/PaginatorNavLink';

<nav className="pagination-nav" aria-label="Engineering Graphics and Design chapters">
<PaginatorNavLink subLabel="Previous" title="2. Engineering curves" permalink="/pyq/engineering-graphics/2-engineering-curves" isNext={false} />
<PaginatorNavLink subLabel="Next" title="4. Orthographic and isometric projections" permalink="/pyq/engineering-graphics/4-orthographic-and-isometric-projections" isNext={true} />
</nav>
