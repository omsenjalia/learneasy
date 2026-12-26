---
title: "PYQ: Regulated power supply"
---

[All PYQ subjects](/pyq)

# Basic Electronics: 4. Regulated power supply

Scores use these papers: Winter 2024, Summer 2025, Winter 2025, Summer 2026. Hardness is an AI estimate. Marks include both sides of an OR choice.

## Rectifiers

**Asked 5 times, in 4 of 4 papers. Topic score: 7.3/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 10/10 | 6/10 | 6/10 (22 marks) |

### Winter 2024, Q2(b) (5 marks)

![Winter 2024 question 2(b)](pathname:///pyq/basic-electronics/W24-2b.png)

<details>
<summary>Show solution</summary>

**Ripple factor:** rms value of the AC part of the output divided by its DC value.

With diode resistance $r_d$: $I_m=\dfrac{V_m}{r_d+R_L}$, $I_{dc}=I_m/\pi$, $I_{rms}=I_m/2$.

$$P_{dc}=\left(\frac{I_m}{\pi}\right)^2R_L,\qquad P_{ac}=\left(\frac{I_m}{2}\right)^2(r_d+R_L)$$
$$\eta=\frac{P_{dc}}{P_{ac}}=\frac{4}{\pi^2}\cdot\frac{R_L}{r_d+R_L}=\frac{40.6\%}{1+r_d/R_L}$$

</details>

### Summer 2025, Q4(B) (5 marks)

![Summer 2025 question 4(B)](pathname:///pyq/basic-electronics/S25-4B.png)

<details>
<summary>Show solution</summary>

For a half-wave rectifier with input $V_m\sin\omega t$ and ideal diode:

- $I_{dc}=\dfrac{I_m}{\pi}$, $\quad V_{dc}=\dfrac{V_m}{\pi}$
- $I_{rms}=\dfrac{I_m}{2}$
- Ripple factor $r=\sqrt{(I_{rms}/I_{dc})^2-1}=\sqrt{(\pi/2)^2-1}=1.21$
- Efficiency $\eta=\dfrac{I_{dc}^2R_L}{I_{rms}^2(R_L+r_d)}=\dfrac{0.406}{1+r_d/R_L}$, at most $40.6\%$
- PIV $=V_m$, output frequency $=f$

</details>

### Winter 2025, Q1(a)(vi) (2 marks)

![Winter 2025 question 1(a)(vi)](pathname:///pyq/basic-electronics/W25-1avi.png)

<details>
<summary>Show solution</summary>

**Answer (draw both under a sine input):**
- **Half wave:** only positive half-sines, with a gap every other half cycle. Frequency $f$, $V_{dc}=V_m/\pi$.
- **Full wave:** a positive half-sine in every half cycle. Frequency $2f$, $V_{dc}=2V_m/\pi$.

</details>

### Summer 2026, Q3(a) (5 marks)

![Summer 2026 question 3(a)](pathname:///pyq/basic-electronics/S26-3a.png)

<details>
<summary>Show solution</summary>

**Half-wave rectifier:** one diode in series with the load. It conducts in the positive half cycle and blocks the negative half, so the output is pulses of one polarity. **Draw** the circuit and the input and output waveforms.

**Why bridge is preferred to center-tap:** it needs no center-tapped transformer, so it is cheaper and smaller. (Also, each diode's PIV is only $V_m$.)

</details>

### Summer 2026, Q3(b) (5 marks)

![Summer 2026 question 3(b)](pathname:///pyq/basic-electronics/S26-3b.png)

<details>
<summary>Show solution</summary>

Secondary rms voltage $=220/12=18.33$ V, so $V_m=18.33\sqrt2=25.93$ V.

| | Bridge | Center tap |
|---|---|---|
| $V_{dc}$ | $2V_m/\pi=16.5$ V | $2(V_m/2)/\pi=8.25$ V |
| PIV | $V_m=25.9$ V | $2(V_m/2)=25.9$ V |

This takes $25.93$ V as the **whole** secondary, center-tapped for the second circuit.

</details>

## Zener voltage regulator

**Asked 3 times, in 3 of 4 papers. Topic score: 5.0/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 7/10 | 5/10 | 3/10 (11 marks) |

### Summer 2025, Q6(2) (4 marks)

![Summer 2025 question 6(2)](pathname:///pyq/basic-electronics/S25-62.png)

<details>
<summary>Show solution</summary>

First check whether the Zener turns on. Without it, the load voltage would be
$$V=20\times\frac{3}{5+3}=7.5\ \text{V}$$
This is **less than** $V_Z=8$ V, so the Zener stays off.

**Answer:** $I_Z=0$ and $I_L=\dfrac{20}{8\,k\Omega}=2.5$ mA

</details>

### Winter 2025, Q1(a)(iv) (2 marks)

![Winter 2025 question 1(a)(iv)](pathname:///pyq/basic-electronics/W25-1aiv.png)

<details>
<summary>Show solution</summary>

**Answer (draw):** $V_{in}$, then series resistor $R_S$, then a Zener in reverse (cathode to the positive side) in parallel with load $R_L$. Output $V_{out}=V_Z$.

</details>

### Summer 2026, Q2(a) (5 marks)

![Summer 2026 question 2(a)](pathname:///pyq/basic-electronics/S26-2a.png)

<details>
<summary>Show solution</summary>

The Zener is connected in **reverse** across the load, with a series resistor $R_S$. In breakdown its voltage stays at $V_Z$.

$$I_S=\frac{V_{in}-V_Z}{R_S},\qquad I_Z=I_S-I_L,\qquad V_{out}=V_Z$$

- **Input rises:** $I_S$ rises, the Zener takes the extra current, and the extra voltage drops across $R_S$.
- **Load current rises:** $I_Z$ falls by the same amount, so $I_S$ and $V_{out}$ stay the same.

It works while $I_Z$ stays between $I_{Z(min)}$ and $I_{Z(max)}$. **Draw** the circuit.

</details>

import PaginatorNavLink from '@theme/PaginatorNavLink';

<nav className="pagination-nav" aria-label="Basic Electronics chapters">
<PaginatorNavLink subLabel="Previous" title="3. Semiconductor diodes" permalink="/pyq/basic-electronics/3-semiconductor-diodes" isNext={false} />
<PaginatorNavLink subLabel="Next" title="5. Bipolar junction transistor" permalink="/pyq/basic-electronics/5-bipolar-junction-transistor" isNext={true} />
</nav>
