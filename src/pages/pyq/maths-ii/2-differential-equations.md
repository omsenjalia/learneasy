---
title: "PYQ: Differential equations"
---

[All PYQ subjects](/pyq)

# Mathematics-II: 2. Differential equations

Scores use these papers: Summer 2025, Summer 2026. Hardness is an AI estimate. Marks include both sides of an OR choice.

:::caution
Only 2 papers so far, so treat the scores as a rough guide.
:::

## Variation of parameters

**Asked 2 times, in 2 of 2 papers. Topic score: 6.3/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 7/10 | 8/10 | 4/10 (8 marks) |

### Summer 2025, Q3(a) (4 marks)

![Summer 2025 question 3(a)](pathname:///pyq/maths-ii/S25-3a.png)

<details>
<summary>Show solution</summary>

Complementary part: $c_1\cos x+c_2\sin x$, Wronskian $1$.

$$u_1'=-\tan x\sec^2x,\quad u_2'=\sec^2x$$

$$u_1=-\tfrac12\tan^2x,\quad u_2=\tan x$$

$$y=c_1\cos x+c_2\sin x+\tfrac12\sin x\tan x$$

</details>

### Summer 2026, Q2(c) (4 marks)

![Summer 2026 question 2(c)](pathname:///pyq/maths-ii/S26-2c.png)

<details>
<summary>Show solution</summary>

Complementary part: $c_1e^{2x}+c_2e^{3x}$, Wronskian $e^{5x}$.

$$u_1'=-e^x\cos x,\quad u_2'=\cos x$$

$$u_1=-\tfrac12e^x(\cos x+\sin x),\quad u_2=\sin x$$

$$y=c_1e^{2x}+c_2e^{3x}+\tfrac12e^{3x}(\sin x-\cos x)$$

</details>

## Series solution

**Asked 2 times, in 2 of 2 papers. Topic score: 6.3/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 7/10 | 8/10 | 4/10 (8 marks) |

### Summer 2025, Q3(b) (4 marks)

![Summer 2025 question 3(b)](pathname:///pyq/maths-ii/S25-3b.png)

<details>
<summary>Show solution</summary>

Put $y=\sum a_nx^n$.

$$a_2=0,\quad a_{n+2}=-\frac{a_{n-1}}{(n+2)(n+1)}$$

$$y=a_0\left(1-\frac{x^3}{6}+\frac{x^6}{180}-\cdots\right)$$

$$\quad+a_1\left(x-\frac{x^4}{12}+\frac{x^7}{504}-\cdots\right)$$

</details>

### Summer 2026, Q3(a) (4 marks)

![Summer 2026 question 3(a)](pathname:///pyq/maths-ii/S26-3a.png)

<details>
<summary>Show solution</summary>

Put $y=\sum a_nx^n$.

$$a_{n+2}=\frac{a_{n+1}}{n+2}$$

$$y=a_0+a_1\left(x+\frac{x^2}{2!}+\frac{x^3}{3!}+\cdots\right)$$

This is $c_1+c_2e^x$.

</details>

## Cauchy-Euler equations

**Asked 3 times, in 2 of 2 papers. Topic score: 5.7/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 8/10 | 5/10 | 4/10 (8 marks) |

### Summer 2025, Q3(c)(i) (2 marks)

![Summer 2025 question 3(c)(i)](pathname:///pyq/maths-ii/S25-3ci.png)

<details>
<summary>Show solution</summary>

Expand: $x^2y''+2xy'-2y=0$. Try $y=x^m$: $m^2+m-2=0$, so $m=1,-2$.

$$y_c=c_1x+\frac{c_2}{x^2}$$

</details>

### Summer 2025, Q3(d) OR (3 marks)

![Summer 2025 question 3(d) OR](pathname:///pyq/maths-ii/S25-3dOR.png)

<details>
<summary>Show solution</summary>

Try $y=x^m$: $m^2+4=0$. The particular part is $10/4$.

$$y=c_1\cos(2\ln x)+c_2\sin(2\ln x)+\tfrac52$$

</details>

### Summer 2026, Q3(c) (3 marks)

![Summer 2026 question 3(c)](pathname:///pyq/maths-ii/S26-3c.png)

<details>
<summary>Show solution</summary>

It is Cauchy-Euler. $m^2-4m+4=0$, so $m=2,2$.

$$y=(c_1+c_2\ln x)\,x^2$$

</details>

## Ordinary and singular points

**Asked 2 times, in 2 of 2 papers. Topic score: 5.0/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 7/10 | 5/10 | 3/10 (6 marks) |

### Summer 2025, Q3(d) (3 marks)

![Summer 2025 question 3(d)](pathname:///pyq/maths-ii/S25-3d.png)

<details>
<summary>Show solution</summary>

Singular points: $x=\pm1,\ \pm2i$.

At each one, $(x-x_0)P$ and $(x-x_0)^2Q$ stay finite.

**Answer:** all four are regular singular points.

</details>

### Summer 2026, Q3(b) (3 marks)

![Summer 2026 question 3(b)](pathname:///pyq/maths-ii/S26-3b.png)

<details>
<summary>Show solution</summary>

$$P=\frac{x}{x-1},\quad Q=\frac{1}{x(x-1)}$$

**Answer:** $x=0$ and $x=1$ are regular singular. All other points are ordinary. None are irregular.

</details>

## Constant coefficients with starting values

**Asked 2 times, in 2 of 2 papers. Topic score: 4.3/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 7/10 | 3/10 | 3/10 (5 marks) |

### Summer 2025, Q3(c)(ii) (2 marks)

![Summer 2025 question 3(c)(ii)](pathname:///pyq/maths-ii/S25-3cii.png)

<details>
<summary>Show solution</summary>

$m=1,6$. The conditions give $c_1+c_2=1$ and $c_1+6c_2=0$.

$$y=\tfrac65e^x-\tfrac15e^{6x}$$

</details>

### Summer 2026, Q3(c) OR (3 marks)

![Summer 2026 question 3(c) OR](pathname:///pyq/maths-ii/S26-3cOR.png)

<details>
<summary>Show solution</summary>

$m=-1\pm i$, so $y=e^{-x}(c_1\cos x+c_2\sin x)$. The conditions give $c_1=1,\ c_2=0$.

$$y=e^{-x}\cos x$$

</details>

import PaginatorNavLink from '@theme/PaginatorNavLink';

<nav className="pagination-nav" aria-label="Mathematics-II chapters">
<PaginatorNavLink subLabel="Previous" title="1. Matrices" permalink="/pyq/maths-ii/1-matrices" isNext={false} />
<PaginatorNavLink subLabel="Next" title="3. Complex differentiation" permalink="/pyq/maths-ii/3-complex-differentiation" isNext={true} />
</nav>
