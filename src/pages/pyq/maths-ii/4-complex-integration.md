---
title: "PYQ: Complex integration"
---

[All PYQ subjects](/pyq)

# Mathematics-II: 4. Complex integration

Scores use these papers: Summer 2025, Summer 2026. Hardness is an AI estimate. Marks include both sides of an OR choice.

:::caution
Only 2 papers so far, so treat the scores as a rough guide.
:::

## Cauchy integral theorem and formula

**Asked 4 times, in 2 of 2 papers. Topic score: 7.0/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 9/10 | 6/10 | 6/10 (11 marks) |

### Summer 2025, Q4(d) (3 marks)

![Summer 2025 question 4(d)](pathname:///pyq/maths-ii/S25-4d.png)

<details>
<summary>Show solution</summary>

$z=2+i$ is inside the ellipse, since $\tfrac49+\tfrac14<1$. Use the formula for derivatives with $g=3z^2+7z+1$.

$$I=\frac{2\pi i}{2!}g''(2+i)=\pi i(6)$$

**Answer:** $6\pi i$

</details>

### Summer 2025, Q4(d) OR (3 marks)

![Summer 2025 question 4(d) OR](pathname:///pyq/maths-ii/S25-4dOR.png)

<details>
<summary>Show solution</summary>

The poles are $2\pm2i$. Only $2+2i$ is inside $|z-2-i|=2$.

$$I=2\pi i\,\frac{(2+2i)+2}{4i}$$

**Answer:** $\pi(2+i)$

</details>

### Summer 2026, Q5(c) (2 marks)

![Summer 2026 question 5(c)](pathname:///pyq/maths-ii/S26-5c.png)

<details>
<summary>Show solution</summary>

The poles $\pm2$ are outside $|z|=3/2$.

**Answer:** $0$, by the Cauchy integral theorem.

</details>

### Summer 2026, Q6(c) OR (3 marks)

![Summer 2026 question 6(c) OR](pathname:///pyq/maths-ii/S26-6cOR.png)

<details>
<summary>Show solution</summary>

Poles $0$ and $-1$ are inside $|z+1|=2$; $3$ is outside.

Residue at $0$ is $-4$, at $-1$ is $3$.

**Answer:** $2\pi i(-4+3)=-2\pi i$

</details>

## Residue theorem

**Asked 2 times, in 2 of 2 papers. Topic score: 6.3/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 7/10 | 8/10 | 4/10 (8 marks) |

### Summer 2025, Q4(a) (4 marks)

![Summer 2025 question 4(a)](pathname:///pyq/maths-ii/S25-4a.png)

<details>
<summary>Show solution</summary>

**Residue theorem:** $\oint_C f\,dz=2\pi i\times$ (sum of residues at the singular points inside $C$).

Only $2i$ is inside. It is a pole of order $2$.

$$\text{Res}=\left.\frac{d}{dz}(z+2i)^{-2}\right|_{2i}=-\frac{i}{32}$$

**Answer:** $\pi/16$

</details>

### Summer 2026, Q5(b) (4 marks)

![Summer 2026 question 5(b)](pathname:///pyq/maths-ii/S26-5b.png)

<details>
<summary>Show solution</summary>

**Residue theorem:** $\oint_C f\,dz=2\pi i\sum$ residues inside $C$. Both $-1$ and $3$ are inside.

$$\text{Res}_{3}=\tfrac9{16},\qquad \text{Res}_{-1}=\tfrac7{16}$$

**Answer:** $2\pi i$

</details>

## Laurent series

**Asked 2 times, in 2 of 2 papers. Topic score: 6.3/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 7/10 | 8/10 | 4/10 (8 marks) |

### Summer 2025, Q4(b) (4 marks)

![Summer 2025 question 4(b)](pathname:///pyq/maths-ii/S25-4b.png)

<details>
<summary>Show solution</summary>

Let $u=z+1$, so $1<|u|<3$.

$$f=\frac{1}{u-1}-\frac{3}{u}+\frac{2}{u-3}$$

$$f=\sum_{n=1}^{\infty}u^{-n}-\frac3u-\frac23\sum_{n=0}^{\infty}\left(\frac u3\right)^n$$

**Answer:** the line above with $u=z+1$.

</details>

### Summer 2026, Q6(a) (4 marks)

![Summer 2026 question 6(a)](pathname:///pyq/maths-ii/S26-6a.png)

<details>
<summary>Show solution</summary>

$$f=\frac{1}{z-1}+\frac{1}{2-z}$$

**For $0<|z-2|<1$,** with $t=z-2$:

$$f=-\sum_{n=0}^{\infty}(-1)^nt^{\,n-1}$$

**For $|z|>1$** there is a pole at $z=2$, so it splits in two.

$1<|z|<2$:

$$f=\sum_{n=1}^{\infty}z^{-n}+\sum_{n=0}^{\infty}\frac{z^n}{2^{n+1}}$$

$|z|>2$:

$$f=\sum_{n=1}^{\infty}(1-2^{n-1})z^{-n}$$

</details>

## Line integrals

**Asked 2 times, in 2 of 2 papers. Topic score: 5.0/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 7/10 | 5/10 | 3/10 (5 marks) |

### Summer 2025, Q4(c)(i) (2 marks)

![Summer 2025 question 4(c)(i)](pathname:///pyq/maths-ii/S25-4ci.png)

<details>
<summary>Show solution</summary>

On $y=x^2$, $dz=(1+2ix)\,dx$.

$$I=\int_0^1(x^2-ix^4)(1+2ix)\,dx$$

**Answer:** $\dfrac23+\dfrac{3}{10}i$

</details>

### Summer 2026, Q6(c) (3 marks)

![Summer 2026 question 6(c)](pathname:///pyq/maths-ii/S26-6c.png)

<details>
<summary>Show solution</summary>

Go along each side: from $0$ to $2$ gives $2$; from $2$ to $2+2i$ gives $4i$; from $2+2i$ back to $0$ gives $-2-2i$.

**Answer:** $2i$

</details>

## Types of singularities

**Asked 2 times, in 2 of 2 papers. Topic score: 4.7/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 7/10 | 4/10 | 3/10 (5 marks) |

### Summer 2025, Q4(c)(ii) (2 marks)

![Summer 2025 question 4(c)(ii)](pathname:///pyq/maths-ii/S25-4cii.png)

<details>
<summary>Show solution</summary>

Types: **removable**, **pole** and **essential**.

**Answer:** $z=3$ is a pole of order $2$; $z=2$ and $z=-2$ are simple poles.

</details>

### Summer 2026, Q6(b) (3 marks)

![Summer 2026 question 6(b)](pathname:///pyq/maths-ii/S26-6b.png)

<details>
<summary>Show solution</summary>

$(z^2+1)(z-i)^2=(z+i)(z-i)^3$.

**Answer:** first function: $z=i$ is a pole of order $3$, $z=-i$ a simple pole. $z\cos(1/z)$ has an essential singularity at $z=0$.

</details>

import PaginatorNavLink from '@theme/PaginatorNavLink';

<nav className="pagination-nav" aria-label="Mathematics-II chapters">
<PaginatorNavLink subLabel="Previous" title="3. Complex differentiation" permalink="/pyq/maths-ii/3-complex-differentiation" isNext={false} />
</nav>
