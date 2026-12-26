---
title: "PYQ: Bipolar junction transistor"
---

[All PYQ subjects](/pyq)

# Basic Electronics: 5. Bipolar junction transistor

Scores use these papers: Winter 2024, Summer 2025, Winter 2025, Summer 2026. Hardness is an AI estimate. Marks include both sides of an OR choice.

## Transistor configurations and structure

**Asked 11 times, in 4 of 4 papers. Topic score: 8.7/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 10/10 | 6/10 | 10/10 (39 marks) |

### Winter 2024, Q4(a) (5 marks)

![Winter 2024 question 4(a)](pathname:///pyq/basic-electronics/W24-4a.png)

<details>
<summary>Show solution</summary>

**Structure:** three layers, NPN or PNP, with two junctions. Draw both symbols; the arrow is on the emitter.

| | Emitter | Base | Collector |
|---|---|---|---|
| Doping | Heavy | Light | Medium |
| Size | Medium | Very thin | Largest |
| Current | $I_E$ (largest) | $I_B$ (very small) | $I_C\approx I_E$ |

$$I_E=I_B+I_C$$

</details>

### Winter 2024, Q2(c) (5 marks)

![Winter 2024 question 2(c)](pathname:///pyq/basic-electronics/W24-2c.png)

<details>
<summary>Show solution</summary>

| | CE | CB | CC |
|---|---|---|---|
| Input resistance | Medium | Low | High |
| Output resistance | Medium | High | Low |
| Current gain | High ($\beta$) | Below 1 ($\alpha$) | High ($1+\beta$) |
| Voltage gain | High | High | About 1 |
| Phase shift | $180^\circ$ | $0^\circ$ | $0^\circ$ |
| Use | Audio amplifiers | High-frequency circuits | Impedance matching, buffer |

</details>

### Winter 2024, Q4(c)4 (1 mark)

![Winter 2024 question 4(c)4](pathname:///pyq/basic-electronics/W24-4c4.png)

<details>
<summary>Show solution</summary>

**Answer:** $\beta=\dfrac{\alpha}{1-\alpha}$ and $\alpha=\dfrac{\beta}{1+\beta}$

</details>

### Winter 2024, Q4(c)6 (1 mark)

![Winter 2024 question 4(c)6](pathname:///pyq/basic-electronics/W24-4c6.png)

<details>
<summary>Show solution</summary>

**Answer:** CC has high input and low output resistance, with voltage gain near 1. It is used as a **buffer** (emitter follower) and for impedance matching.

</details>

### Summer 2025, Q1(3) (1 mark)

![Summer 2025 question 1(3)](pathname:///pyq/basic-electronics/S25-13.png)

<details>
<summary>Show solution</summary>

$I_{CBO}$ is the collector leakage with the **emitter open** (common base). $I_{CEO}$ is the leakage with the **base open** (common emitter), and it is much larger.

**Answer:** $I_{CEO}=(1+\beta)\,I_{CBO}=\dfrac{I_{CBO}}{1-\alpha}$

</details>

### Summer 2025, Q1(5) (1 mark)

![Summer 2025 question 1(5)](pathname:///pyq/basic-electronics/S25-15.png)

<details>
<summary>Show solution</summary>

**Answer:** common collector. The output is taken at the emitter and it follows the input: voltage gain is about 1 with no phase shift.

</details>

### Summer 2025, Q2(B) (4 marks)

![Summer 2025 question 2(B)](pathname:///pyq/basic-electronics/S25-2B.png)

<details>
<summary>Show solution</summary>

**CE:** the emitter is common, input at the base, output at the collector. Draw it with $V_{BB}$ and $V_{CC}$.

Since $I_E=I_B+I_C$, $\alpha=I_C/I_E$ and $\beta=I_C/I_B$:
$$\alpha=\frac{I_C}{I_C+I_B}=\frac{\beta}{\beta+1}$$

</details>

### Summer 2025, Q2(B) OR (4 marks)

![Summer 2025 question 2(B) OR](pathname:///pyq/basic-electronics/S25-2BOR.png)

<details>
<summary>Show solution</summary>

**CC:** the collector is common, input at the base, output at the emitter. Draw it with a load $R_E$.

Current gain $\gamma=\dfrac{I_E}{I_B}=\dfrac{I_B+I_C}{I_B}=1+\beta=\dfrac{1}{1-\alpha}$

Output current: $I_E=(1+\beta)I_B+(1+\beta)I_{CBO}$

</details>

### Winter 2025, Q3(b) OR (5 marks)

![Winter 2025 question 3(b) OR](pathname:///pyq/basic-electronics/W25-3bOR.png)

<details>
<summary>Show solution</summary>

| | CB | CE | CC |
|---|---|---|---|
| Common terminal | Base | Emitter | Collector |
| Input resistance | Low | Medium | High |
| Output resistance | High | Medium | Low |
| Current gain | $\alpha<1$ | $\beta$, high | $1+\beta$, high |
| Voltage gain | High | High | About 1 |
| Phase shift | $0^\circ$ | $180^\circ$ | $0^\circ$ |

</details>

### Winter 2025, Q4(a) (6 marks)

![Winter 2025 question 4(a)](pathname:///pyq/basic-electronics/W25-4a.png)

<details>
<summary>Show solution</summary>

**Circuit:** NPN, emitter common, $V_{BB}$ and $R_B$ at the base, $V_{CC}$ and $R_C$ at the collector.

**Input:** $I_B$ against $V_{BE}$ with $V_{CE}$ fixed; current starts near $0.7$ V (Si).
**Output:** $I_C$ against $V_{CE}$ for several $I_B$ values, showing **saturation**, **active** (flat, $I_C\approx\beta I_B$) and **cut-off** regions. Draw both sets of curves.

</details>

### Summer 2026, Q4(a) (6 marks)

![Summer 2026 question 4(a)](pathname:///pyq/basic-electronics/S26-4a.png)

<details>
<summary>Show solution</summary>

**Circuit:** NPN with emitter common; $V_{BB}$ on the base side, $V_{CC}$ on the collector side.

**Input characteristics** ($I_B$ against $V_{BE}$ at fixed $V_{CE}$): like a forward diode. Raising $V_{CE}$ shifts the curve slightly right.

**Output characteristics** ($I_C$ against $V_{CE}$ at fixed $I_B$):
- **Saturation:** small $V_{CE}$, $I_C$ rises steeply.
- **Active:** $I_C\approx\beta I_B$, nearly flat. Used for amplifying.
- **Cut-off:** below the $I_B=0$ line.

</details>

## Biasing and operating point

**Asked 3 times, in 2 of 4 papers. Topic score: 5.7/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 6/10 | 7/10 | 4/10 (16 marks) |

### Summer 2025, Q3(2) (5 marks)

![Summer 2025 question 3(2)](pathname:///pyq/basic-electronics/S25-32.png)

<details>
<summary>Show solution</summary>

$$I_B=\frac{5-0.7}{15\,k\Omega}=286.7\ \mu\text{A},\qquad I_C=200I_B=57.3\ \text{mA}$$
$$V_{CE}=10-I_C(50)=7.13\ \text{V}$$
**Q point:** $(V_{CE},I_C)=(7.13\ \text{V},\ 57.3\ \text{mA})$

**Load line:** join $(10\ \text{V},0)$ to $(0,\ 10/50=200\ \text{mA})$ and mark Q on it.

</details>

### Summer 2025, Q3(3) (5 marks)

![Summer 2025 question 3(3)](pathname:///pyq/basic-electronics/S25-33.png)

<details>
<summary>Show solution</summary>

Germanium, so $V_{BE}=0.3$ V.
$$I_B=\frac{10-0.3}{47\,k\Omega}=206.4\ \mu\text{A},\qquad I_C=100I_B=20.64\ \text{mA}$$
$$V_{CE}=20-I_C(330)$$
**Answer:** $V_{CE}\approx13.19$ V

</details>

### Summer 2026, Q4(a) OR (6 marks)

![Summer 2026 question 4(a) OR](pathname:///pyq/basic-electronics/S26-4aOR.png)

<details>
<summary>Show solution</summary>

**Why biasing:** it sets fixed DC values of $I_C$ and $V_{CE}$ (the Q point) so the AC signal is amplified without clipping.

**If Q shifts:** towards saturation, the positive half of the collector current is clipped; towards cut-off, the other half is clipped. Both distort the output.

**A biasing circuit should:**
1. Keep the transistor in the active region.
2. Keep Q steady when temperature or $\beta$ changes.
3. Forward bias the emitter junction and reverse bias the collector junction.
4. Not load the signal source much.

</details>

## Current gain numericals

**Asked 3 times, in 3 of 4 papers. Topic score: 5.0/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 7/10 | 5/10 | 3/10 (13 marks) |

### Summer 2025, Q3(1) (5 marks)

![Summer 2025 question 3(1)](pathname:///pyq/basic-electronics/S25-31.png)

<details>
<summary>Show solution</summary>

Given $\alpha=0.993$, $I_E=10$ mA, $I_{CO}=0.5\ \mu$A.

- $I_C=\alpha I_E+I_{CO}=9.9305$ mA
- $I_B=I_E-I_C=69.5\ \mu$A
- $\beta=\dfrac{\alpha}{1-\alpha}=141.9$
- $I_{CEO}=\dfrac{I_{CO}}{1-\alpha}=71.4\ \mu$A

</details>

### Winter 2025, Q4(b) (4 marks)

![Winter 2025 question 4(b)](pathname:///pyq/basic-electronics/W25-4b.png)

<details>
<summary>Show solution</summary>

$$\alpha=\frac{\Delta I_C}{\Delta I_E}=0.995,\qquad \beta=\frac{\alpha}{1-\alpha}=\frac{0.995}{0.005}$$
**Answer:** $\alpha=0.995$, $\beta=199$

</details>

### Summer 2026, Q4(b) (4 marks)

![Summer 2026 question 4(b)](pathname:///pyq/basic-electronics/S26-4b.png)

<details>
<summary>Show solution</summary>

$$I_C=\alpha I_E+I_{CO}=0.98(1)+0.001=0.981\ \text{mA}$$
$$I_B=I_E-I_C$$
**Answer:** $I_C=0.981$ mA, $I_B=19\ \mu$A

</details>

## Transistor as a switch

**Asked 3 times, in 2 of 4 papers. Topic score: 5.0/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 6/10 | 5/10 | 4/10 (15 marks) |

### Winter 2024, Q3(b) (5 marks)

![Winter 2024 question 3(b)](pathname:///pyq/basic-electronics/W24-3b.png)

<details>
<summary>Show solution</summary>

- **OFF (cut-off):** $V_{in}$ low, $I_B=0$, $I_C\approx0$, $V_{CE}\approx V_{CC}$: an open switch.
- **ON (saturation):** $V_{in}$ high enough that $I_B>I_C/\beta$, $V_{CE}\approx V_{CE(sat)}$: a closed switch.

Silicon needs $V_{BE}\approx0.7$ V to turn on and saturates near $0.2$ V. Germanium needs about $0.3$ V and saturates near $0.1$ V. Silicon has far less leakage, so it is preferred. **Draw** the circuit with $R_B$ and $R_C$.

</details>

### Winter 2024, Q3(b) OR (5 marks)

![Winter 2024 question 3(b) OR](pathname:///pyq/basic-electronics/W24-3bOR.png)

<details>
<summary>Show solution</summary>

With the output taken at the collector, a common-emitter switch is a **NOT gate**:

| Input | Transistor | Output |
|---|---|---|
| Low (0 V) | Cut-off | $V_{CC}$ (high) |
| High | Saturated | about 0.2 V (low) |

Si turns on near $0.7$ V, Ge near $0.3$ V. **Draw** $R_B$ to the base, $R_C$ to $V_{CC}$, emitter grounded.

</details>

### Winter 2025, Q3(b) (5 marks)

![Winter 2025 question 3(b)](pathname:///pyq/basic-electronics/W25-3b.png)

<details>
<summary>Show solution</summary>

A transistor switches using the **cut-off** and **saturation** modes.

- **OFF:** both junctions reverse biased, $I_B=0$, $V_{CE}\approx V_{CC}$.
- **ON:** both junctions forward biased, large $I_B$, $V_{CE}\approx0.2$ V and $I_C\approx V_{CC}/R_C$.

</details>

import PaginatorNavLink from '@theme/PaginatorNavLink';

<nav className="pagination-nav" aria-label="Basic Electronics chapters">
<PaginatorNavLink subLabel="Previous" title="4. Regulated power supply" permalink="/pyq/basic-electronics/4-regulated-power-supply" isNext={false} />
<PaginatorNavLink subLabel="Next" title="6. Operational amplifiers" permalink="/pyq/basic-electronics/6-operational-amplifiers" isNext={true} />
</nav>
