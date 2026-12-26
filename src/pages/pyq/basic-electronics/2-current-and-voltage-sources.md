---
title: "PYQ: Current and voltage sources"
---

[All PYQ subjects](/pyq)

# Basic Electronics: 2. Current and voltage sources

Scores use these papers: Winter 2024, Summer 2025, Winter 2025, Summer 2026. Hardness is an AI estimate. Marks include both sides of an OR choice.

## Source and load calculations

**Asked 3 times, in 3 of 4 papers. Topic score: 5.3/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 7/10 | 5/10 | 4/10 (15 marks) |

### Winter 2024, Q1(b) (5 marks)

![Winter 2024 question 1(b)](pathname:///pyq/basic-electronics/W24-1b.png)

<details>
<summary>Show solution</summary>

$Z_S=2\ k\Omega$, $Z_1=20\ k\Omega$ and $Z_2=60\ k\Omega$ are all in parallel across the $2$ mA source.
$$V=\frac{2\ \text{mA}}{\frac12+\frac1{20}+\frac1{60}\ \text{mS}}=3.53\ \text{V}$$
$$I_{60k}=\frac{3.53}{60\ k\Omega}$$
**Answer:** $\approx 58.8\ \mu$A

</details>

### Winter 2025, Q2(b) (5 marks)

![Winter 2025 question 2(b)](pathname:///pyq/basic-electronics/W25-2b.png)

<details>
<summary>Show solution</summary>

**(a)** $V_{AB}=20\times\dfrac{20}{620}=0.645$ V, current $=32.3$ mA

**(b)** $V_{AB}=20\times\dfrac{1200}{1800}=13.33$ V, current $=11.1$ mA

**Answer:** (b) is the better **voltage** source condition, because the load is larger than the internal resistance. (a) is the better **current** source condition, because the load is much smaller, so the current is almost $20/600$.

</details>

### Summer 2026, Q1(b) (5 marks)

![Summer 2026 question 1(b)](pathname:///pyq/basic-electronics/S26-1b.png)

<details>
<summary>Show solution</summary>

The $15\ k\Omega$ and $470\ k\Omega$ resistors are in parallel:
$$R_P=\frac{15\times470}{485}=14.54\ k\Omega$$
They are in series with $5\ k\Omega$ across the $10$ V source:
$$V_0=10\times\frac{14.54}{19.54}$$
**Answer:** $V_0 \approx 7.44$ V

</details>

## Ideal and practical sources

**Asked 4 times, in 3 of 4 papers. Topic score: 4.7/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 8/10 | 4/10 | 2/10 (9 marks) |

### Winter 2024, Q1(a)5 (1 mark)

![Winter 2024 question 1(a)5](pathname:///pyq/basic-electronics/W24-1a5.png)

<details>
<summary>Show solution</summary>

**Answer (draw V on the vertical axis, I on the horizontal):**
- **Ideal voltage source:** a flat horizontal line at $V_S$.
- **Practical voltage source:** a line starting at $V_S$ and sloping down, because $V = V_S - I R_S$.

</details>

### Summer 2025, Q1(8) (1 mark)

![Summer 2025 question 1(8)](pathname:///pyq/basic-electronics/S25-18.png)

<details>
<summary>Show solution</summary>

**Answer: True.** An ideal current source has infinite internal resistance, so its current does not depend on the load.

</details>

### Winter 2025, Q1(a)(iii) (2 marks)

![Winter 2025 question 1(a)(iii)](pathname:///pyq/basic-electronics/W25-1aiii.png)

<details>
<summary>Show solution</summary>

- **Practical voltage source:** an ideal source $V_S$ in **series** with a small internal resistance $R_S$. Terminal voltage is $V = V_S - I R_S$.
- **Ideal current source:** supplies the same current to any load. Its internal resistance is infinite. Its V-I graph is a vertical line at $I = I_S$.

</details>

### Winter 2025, Q2(a) (5 marks)

![Winter 2025 question 2(a)](pathname:///pyq/basic-electronics/W25-2a.png)

<details>
<summary>Show solution</summary>

**Voltage source:** internal impedance $Z_S$ is in **series** with the source.
$$I_L=\frac{V_S}{Z_S+Z_L},\qquad V_L=V_S\frac{Z_L}{Z_S+Z_L}$$
It behaves well when $Z_S \ll Z_L$. An ideal one has $Z_S=0$.

**Current source:** internal impedance is in **parallel** with the source.
$$I_L=I_S\frac{Z_S}{Z_S+Z_L}$$
It behaves well when $Z_S \gg Z_L$. An ideal one has $Z_S=\infty$.

**Draw** both equivalent circuits with a load connected.

</details>

import PaginatorNavLink from '@theme/PaginatorNavLink';

<nav className="pagination-nav" aria-label="Basic Electronics chapters">
<PaginatorNavLink subLabel="Previous" title="1. Introduction to electronics" permalink="/pyq/basic-electronics/1-introduction-to-electronics" isNext={false} />
<PaginatorNavLink subLabel="Next" title="3. Semiconductor diodes" permalink="/pyq/basic-electronics/3-semiconductor-diodes" isNext={true} />
</nav>
