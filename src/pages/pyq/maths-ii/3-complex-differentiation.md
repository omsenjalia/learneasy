---
title: "PYQ: Complex differentiation"
---

[All PYQ subjects](/pyq)

# Mathematics-II: 3. Complex differentiation

Scores use these papers: Summer 2025, Summer 2026. Hardness is an AI estimate. Marks include both sides of an OR choice.

:::caution
Only 2 papers so far, so treat the scores as a rough guide.
:::

## Analytic functions and Cauchy-Riemann

**Asked 5 times, in 2 of 2 papers. Topic score: 8.7/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 10/10 | 6/10 | 10/10 (18 marks) |

### Summer 2025, Q2(a) (4 marks)

![Summer 2025 question 2(a)](pathname:///pyq/maths-ii/S25-2a.png)

<details>
<summary>Show solution</summary>

Here $u=\tfrac12\ln(x^2+y^2)$ and $v=\tan^{-1}(kx/y)$. $f$ is analytic if the partial derivatives are continuous and $u_x=v_y$, $u_y=-v_x$.

$$u_x=\frac{x}{x^2+y^2},\qquad v_y=\frac{-kx}{y^2+k^2x^2}$$

**Answer:** $k=-1$ (the second equation then holds too).

</details>

### Summer 2025, Q2(b) (4 marks)

![Summer 2025 question 2(b)](pathname:///pyq/maths-ii/S25-2b.png)

<details>
<summary>Show solution</summary>

$u=x^3+3x^2y-3xy^2-y^3$. By Milne-Thomson, $f'(z)=u_x-iu_y$ at $y=0$, which is $3z^2-3iz^2$.

$$f(z)=(1-i)z^3+C$$

$$v=-x^3+3x^2y+3xy^2-y^3+c$$

</details>

### Summer 2025, Q2(d) (3 marks)

![Summer 2025 question 2(d)](pathname:///pyq/maths-ii/S25-2d.png)

<details>
<summary>Show solution</summary>

$$u_r=\tfrac1r v_\theta,\qquad v_r=-\tfrac1r u_\theta$$

With $u=r^2\cos2\theta$ and $v=r^2\sin k\theta$: $2r\cos2\theta=rk\cos k\theta$.

**Answer:** $k=2$

</details>

### Summer 2026, Q4(a) (4 marks)

![Summer 2026 question 4(a)](pathname:///pyq/maths-ii/S26-4a.png)

<details>
<summary>Show solution</summary>

$v=\cos x\cosh y$ satisfies $v_{xx}+v_{yy}=0$.

$$u_x=v_y=\cos x\sinh y,\quad u_y=-v_x=\sin x\cosh y$$

$$u=\sin x\sinh y+c$$

**Answer:** $f(z)=\sin x\sinh y+i\cos x\cosh y+c=i\cos z+c$

</details>

### Summer 2026, Q4(c) OR (3 marks)

![Summer 2026 question 4(c) OR](pathname:///pyq/maths-ii/S26-4cOR.png)

<details>
<summary>Show solution</summary>

$f$ is analytic exactly when $u_x=v_y$ and $u_y=-v_x$, with continuous partial derivatives.

$2z+3\bar z=5x-iy$, so $u=5x$, $v=-y$. Then $u_x=5$ but $v_y=-1$ everywhere.

**Answer:** $f$ is nowhere analytic.

</details>

## Harmonic functions

**Asked 3 times, in 2 of 2 papers. Topic score: 6.3/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 8/10 | 5/10 | 6/10 (10 marks) |

### Summer 2025, Q2(d) OR (3 marks)

![Summer 2025 question 2(d) OR](pathname:///pyq/maths-ii/S25-2dOR.png)

<details>
<summary>Show solution</summary>

A **harmonic** function has continuous second derivatives and $g_{xx}+g_{yy}=0$.

$u=x^2-y^2+2x+1$ and $v=2xy+2y$, so $g=u+v$ has $g_{xx}=2$, $g_{yy}=-2$.

**Answer:** yes, $g$ is harmonic.

</details>

### Summer 2026, Q4(c) (3 marks)

![Summer 2026 question 4(c)](pathname:///pyq/maths-ii/S26-4c.png)

<details>
<summary>Show solution</summary>

$$u_{xx}+u_{yy}=(6+2b)x+(2a+12)y=0$$

**Answer:** $a=-6$, $b=-3$

</details>

### Summer 2026, Q5(a) (4 marks)

![Summer 2026 question 5(a)](pathname:///pyq/maths-ii/S26-5a.png)

<details>
<summary>Show solution</summary>

$u_{xx}=-6x$ and $u_{yy}=6x$, so $u$ is harmonic.

$$v_y=u_x=2+3y^2-3x^2\Rightarrow v=2y+y^3-3x^2y+h(x)$$

$v_x=-u_y$ gives $h'(x)=0$.

**Answer:** $v=2y+y^3-3x^2y+c$

</details>

## Mappings (transformations)

**Asked 3 times, in 2 of 2 papers. Topic score: 6.3/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 8/10 | 7/10 | 4/10 (7 marks) |

### Summer 2025, Q2(c)(i) (2 marks)

![Summer 2025 question 2(c)(i)](pathname:///pyq/maths-ii/S25-2ci.png)

<details>
<summary>Show solution</summary>

Put $z=1/w$, $w=u+iv$: $|1+2iw|=2|w|$.

$$(1-2v)^2+4u^2=4u^2+4v^2$$

**Answer:** the straight line $v=\tfrac14$.

</details>

### Summer 2025, Q2(c)(ii) (2 marks)

![Summer 2025 question 2(c)(ii)](pathname:///pyq/maths-ii/S25-2cii.png)

<details>
<summary>Show solution</summary>

Put $z=w/3$: $|w/3+1|=2$.

**Answer:** the circle $|w+3|=6$, centre $-3$, radius $6$.

</details>

### Summer 2026, Q4(b) (3 marks)

![Summer 2026 question 4(b)](pathname:///pyq/maths-ii/S26-4b.png)

<details>
<summary>Show solution</summary>

$z=\dfrac{w}{1+i}$, so $x=\dfrac{u+v}{2}$ and $y=\dfrac{v-u}{2}$.

**Answer:** $x>1$ maps to $u+v>2$, and $y<0$ maps to $v<u$.

Draw the lines $u+v=2$ and $v=u$ and shade above the first and below the second.

</details>

import PaginatorNavLink from '@theme/PaginatorNavLink';

<nav className="pagination-nav" aria-label="Mathematics-II chapters">
<PaginatorNavLink subLabel="Previous" title="2. Differential equations" permalink="/pyq/maths-ii/2-differential-equations" isNext={false} />
<PaginatorNavLink subLabel="Next" title="4. Complex integration" permalink="/pyq/maths-ii/4-complex-integration" isNext={true} />
</nav>
