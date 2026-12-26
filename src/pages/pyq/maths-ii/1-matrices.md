---
title: "PYQ: Matrices"
---

[All PYQ subjects](/pyq)

# Mathematics-II: 1. Matrices

Scores use these papers: Summer 2025, Summer 2026. Hardness is an AI estimate. Marks include both sides of an OR choice.

:::caution
Only 2 papers so far, so treat the scores as a rough guide.
:::

## Eigenvalues, eigenvectors and diagonalisation

**Asked 4 times, in 2 of 2 papers. Topic score: 8.0/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 9/10 | 7/10 | 8/10 (15 marks) |

### Summer 2025, Q1(c) (4 marks)

![Summer 2025 question 1(c)](pathname:///pyq/maths-ii/S25-1c.png)

<details>
<summary>Show solution</summary>

Solve $\det(A-\lambda I)=0$. The eigenvalues are $1,2,5$, so the smallest is $1$.

Solve $(A-I)v=0$:

$$3x+2y-2z=0$$

$$-2x+4y=0$$

So $x=2y$ and $z=4y$.

**Answer:** $v=(2,1,4)^T$

</details>

### Summer 2025, Q1(d) OR (3 marks)

![Summer 2025 question 1(d) OR](pathname:///pyq/maths-ii/S25-1dOR.png)

<details>
<summary>Show solution</summary>

$$\lambda^2-5\lambda-6=0\Rightarrow\lambda=6,\,-1$$

The largest is $6$. It appears once, and $A-6I$ has rank $1$.

**Answer:** algebraic multiplicity $1$, geometric multiplicity $1$.

</details>

### Summer 2026, Q1(a) (4 marks)

![Summer 2026 question 1(a)](pathname:///pyq/maths-ii/S26-1a.png)

<details>
<summary>Show solution</summary>

The eigenvalues are $2,-1,-1$, so the largest is $2$.

$(A-2I)v=0$ gives $x=y=z$.

**Answer:** $v=(1,1,1)^T$

</details>

### Summer 2026, Q2(b) (4 marks)

![Summer 2026 question 2(b)](pathname:///pyq/maths-ii/S26-2b.png)

<details>
<summary>Show solution</summary>

The eigenvalues are $1,1,0$.

For $\lambda=1$, $A-I$ has rank $1$, so there are $2$ independent eigenvectors: $(1,0,0)^T$ and $(0,-2,3)^T$.

For $\lambda=0$: $(-2,1,-2)^T$.

**Answer:** diagonalisable.

$$D=\begin{bmatrix}1&0&0\\0&1&0\\0&0&0\end{bmatrix}$$

</details>

## Systems of linear equations

**Asked 3 times, in 2 of 2 papers. Topic score: 6.0/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 8/10 | 4/10 | 6/10 (10 marks) |

### Summer 2025, Q1(b) (4 marks)

![Summer 2025 question 1(b)](pathname:///pyq/maths-ii/S25-1b.png)

<details>
<summary>Show solution</summary>

A unique solution needs a non-zero determinant.

$$\det=8(\lambda-9)$$

**Answer:** any $\lambda\neq 9$.

</details>

### Summer 2026, Q1(b) (3 marks)

![Summer 2026 question 1(b)](pathname:///pyq/maths-ii/S26-1b.png)

<details>
<summary>Show solution</summary>

$R_2-2R_1$ gives $y+z=2$.

$R_3-3R_1$ gives $2y+(\mu-2)z=5$.

Subtract twice the first from the second:

$$(\mu-4)z=1$$

**Answer:** $\mu=4$ (it becomes $0=1$).

</details>

### Summer 2026, Q1(c) OR (3 marks)

![Summer 2026 question 1(c) OR](pathname:///pyq/maths-ii/S26-1cOR.png)

<details>
<summary>Show solution</summary>

The determinant is $0$, so there are infinitely many solutions.

$2E_1+E_2$ gives $6x=0$. Then $E_1$ gives $y=3z$.

**Answer:** $(x,y,z)=t(0,3,1)$

</details>

## Inverse by Gauss-Jordan

**Asked 2 times, in 2 of 2 papers. Topic score: 4.7/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 7/10 | 4/10 | 3/10 (6 marks) |

### Summer 2025, Q1(d) (3 marks)

![Summer 2025 question 1(d)](pathname:///pyq/maths-ii/S25-1d.png)

<details>
<summary>Show solution</summary>

Start with $[A\,|\,I]$. Apply $R_3-R_2$, then $R_2-R_1$.

Then $R_1-6R_2-6R_3$, and divide $R_1$ by $2$.

$$A^{-1}=\begin{bmatrix}7/2&0&-3\\-1&1&0\\0&-1&1\end{bmatrix}$$

</details>

### Summer 2026, Q1(c) (3 marks)

![Summer 2026 question 1(c)](pathname:///pyq/maths-ii/S26-1c.png)

<details>
<summary>Show solution</summary>

Start with $[A\,|\,I]$. Apply $R_2-2R_1$ and $R_3-R_1$, then $R_3+2R_2$.

Make the third pivot $1$, then clear above the pivots.

$$A^{-1}=\begin{bmatrix}-40&16&9\\13&-5&-3\\5&-2&-1\end{bmatrix}$$

</details>

## Echelon form and rank

**Asked 2 times, in 2 of 2 papers. Topic score: 4.7/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 7/10 | 4/10 | 3/10 (6 marks) |

### Summer 2025, Q1(a) (4 marks)

![Summer 2025 question 1(a)](pathname:///pyq/maths-ii/S25-1a.png)

<details>
<summary>Show solution</summary>

Use row operations to make each pivot $1$ and clear the rest of its column.

$$\text{RREF}=\left[\begin{matrix}1 & 0 & 0 & 1\\0 & 1 & 0 & -1\\0 & 0 & 1 & 0\\0 & 0 & 0 & 0\end{matrix}\right]$$

**Answer:** rank $=3$, nullity $=1$.

</details>

### Summer 2026, Q2(a) (2 marks)

![Summer 2026 question 2(a)](pathname:///pyq/maths-ii/S26-2a.png)

<details>
<summary>Show solution</summary>

Matrix (1): every pivot is the only non-zero entry in its column. It is in **both** forms.

Matrix (2): the last pivot column also has $1$ and $2$ above it. It is in **row echelon form only**.

</details>

import PaginatorNavLink from '@theme/PaginatorNavLink';

<nav className="pagination-nav" aria-label="Mathematics-II chapters">
<PaginatorNavLink subLabel="Next" title="2. Differential equations" permalink="/pyq/maths-ii/2-differential-equations" isNext={true} />
</nav>
