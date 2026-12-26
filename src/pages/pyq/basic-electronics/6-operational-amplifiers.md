---
title: "PYQ: Operational amplifiers"
---

[All PYQ subjects](/pyq)

# Basic Electronics: 6. Operational amplifiers

Scores use these papers: Winter 2024, Summer 2025, Winter 2025, Summer 2026. Hardness is an AI estimate. Marks include both sides of an OR choice.

## Amplifier and adder circuits

**Asked 7 times, in 4 of 4 papers. Topic score: 8.3/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 10/10 | 6/10 | 9/10 (34 marks) |

### Winter 2024, Q3(a) (5 marks)

![Winter 2024 question 3(a)](pathname:///pyq/basic-electronics/W24-3a.png)

<details>
<summary>Show solution</summary>

**Virtual ground:** the open-loop gain is huge, so both inputs are at almost the same voltage. With $+$ grounded, point A is at about 0 V though not wired to ground.
$$V_o=-8\left(\frac{1}{2}+\frac{1}{4}+\frac{2}{8}\right)$$
**Answer:** $V_o=-8$ V

</details>

### Summer 2025, Q6(1) (4 marks)

![Summer 2025 question 6(1)](pathname:///pyq/basic-electronics/S25-61.png)

<details>
<summary>Show solution</summary>

This is an inverting summing amplifier. (The figure shows the $+$ and $-$ signs the other way round, which looks like a drawing slip.)
$$V_o=-R_f\left(\frac{V_1}{33k}+\frac{V_2}{22k}+\frac{V_3}{12k}\right)$$
$$=-100\left(\frac{0.5}{33}-\frac{0.5}{22}+\frac{0.9}{12}\right)$$
**Answer:** $V_o\approx-6.74$ V

</details>

### Winter 2025, Q5(a) (5 marks)

![Winter 2025 question 5(a)](pathname:///pyq/basic-electronics/W25-5a.png)

<details>
<summary>Show solution</summary>

An **op-amp** is a high-gain, direct-coupled differential amplifier. **Blocks:** input differential stage, intermediate gain stage, level shifter, output stage.

**Inverting amplifier:** $V_{in}$ through $R_1$ to $-$, $R_f$ from output to $-$, $+$ grounded. The $-$ input is a virtual ground and takes no current:
$$\frac{V_{in}}{R_1}=-\frac{V_o}{R_f}\quad\Rightarrow\quad A_v=\frac{V_o}{V_{in}}=-\frac{R_f}{R_1}$$

</details>

### Winter 2025, Q5(b) (5 marks)

![Winter 2025 question 5(b)](pathname:///pyq/basic-electronics/W25-5b.png)

<details>
<summary>Show solution</summary>

**Applications:** amplifiers, adder, subtractor, integrator, differentiator, comparator, filters, oscillators, voltage follower.

**Summing amplifier:** inputs through resistors to the $-$ terminal with feedback $R_f$.
$$V_o=-R_f\left(\frac{V_1}{R_1}+\frac{V_2}{R_2}+\frac{V_3}{R_3}\right)$$
If all resistors are equal, $V_o=-(V_1+V_2+V_3)$.

</details>

### Winter 2025, Q6(b) (5 marks)

![Winter 2025 question 6(b)](pathname:///pyq/basic-electronics/W25-6b.png)

<details>
<summary>Show solution</summary>

**Circuit:** $V_{in}$ to $+$; $R_F$ from output to $-$; $R_1$ from $-$ to ground.
$$A_v=1+\frac{R_F}{R_1}=13$$
- $V_{in}=250$ mV: $V_o=3.25$ V
- $V_{in}=3$ V: the formula gives $39$ V, above the supply, so the output **saturates** at about $+15$ V.

</details>

### Summer 2026, Q5(a) (6 marks)

![Summer 2026 question 5(a)](pathname:///pyq/basic-electronics/S26-5a.png)

<details>
<summary>Show solution</summary>

**Voltage follower:** input to the $+$ terminal, output wired straight back to the $-$ terminal. $V_o=V_{in}$, gain 1, very high input and very low output resistance. Used as a buffer.

**Summing amplifier (inverting):** inputs through $R_1,R_2,R_3$ to the $-$ terminal, $R_f$ as feedback, $+$ grounded. The $-$ terminal is a virtual ground, so
$$V_o=-R_f\left(\frac{V_1}{R_1}+\frac{V_2}{R_2}+\frac{V_3}{R_3}\right)$$

</details>

### Summer 2026, Q5(b) (4 marks)

![Summer 2026 question 5(b)](pathname:///pyq/basic-electronics/S26-5b.png)

<details>
<summary>Show solution</summary>

Non-inverting adder. With $R_a=R_b$:
$$V_1=\frac{V_a+V_b}{2}=3\ \text{V}$$
$$V_o=\left(1+\frac{R_f}{R_1}\right)V_1=4\times3$$
**Answer:** $V_o=12$ V

</details>

## Integrator and differentiator

**Asked 3 times, in 2 of 4 papers. Topic score: 5.3/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 6/10 | 7/10 | 3/10 (13 marks) |

### Winter 2024, Q3(c)2 (3 marks)

![Winter 2024 question 3(c)2](pathname:///pyq/basic-electronics/W24-3c2.png)

<details>
<summary>Show solution</summary>

$R$ at the $-$ input, $C$ in feedback, $+$ grounded.
$$V_o=-\frac{1}{RC}\int V_{in}\,dt$$
A square wave in gives a triangular wave out. **Draw** the circuit and waveforms.

</details>

### Summer 2025, Q5(B) (5 marks)

![Summer 2025 question 5(B)](pathname:///pyq/basic-electronics/S25-5B.png)

<details>
<summary>Show solution</summary>

**Circuit:** $R$ at the $-$ input, capacitor $C$ in the feedback path, $+$ grounded.

The $-$ input is a virtual ground, so $\dfrac{V_{in}}{R}=-C\dfrac{dV_o}{dt}$.
$$V_o=-\frac{1}{RC}\int V_{in}\,dt$$

</details>

### Summer 2025, Q5(B) OR (5 marks)

![Summer 2025 question 5(B) OR](pathname:///pyq/basic-electronics/S25-5BOR.png)

<details>
<summary>Show solution</summary>

**Circuit:** capacitor $C$ at the $-$ input, resistor $R$ in the feedback path, $+$ grounded.

$C\dfrac{dV_{in}}{dt}=-\dfrac{V_o}{R}$, so
$$V_o=-RC\frac{dV_{in}}{dt}$$
(The paper's second line says "integrator"; it should say differentiator.)

</details>

## Op-amp basics and ideal characteristics

**Asked 5 times, in 3 of 4 papers. Topic score: 4.7/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 9/10 | 3/10 | 2/10 (9 marks) |

### Winter 2024, Q4(c)3 (1 mark)

![Winter 2024 question 4(c)3](pathname:///pyq/basic-electronics/W24-4c3.png)

<details>
<summary>Show solution</summary>

**Block diagram:** differential input stage, then intermediate gain stage, then level shifter, then output stage.

**IC 741 pins:** 1 offset null, 2 inverting input, 3 non-inverting input, 4 $-V_{CC}$, 5 offset null, 6 output, 7 $+V_{CC}$, 8 not connected.

</details>

### Summer 2025, Q1(4) (1 mark)

![Summer 2025 question 1(4)](pathname:///pyq/basic-electronics/S25-14.png)

<details>
<summary>Show solution</summary>

**Answer:** common mode rejection ratio $=A_d/A_{cm}$, or $20\log(A_d/A_{cm})$ in dB. Higher means better noise rejection.

</details>

### Summer 2025, Q1(9) (1 mark)

![Summer 2025 question 1(9)](pathname:///pyq/basic-electronics/S25-19.png)

<details>
<summary>Show solution</summary>

**Answer:** slew rate is the maximum rate of change of output voltage, $\left(dV_o/dt\right)_{max}$, in V/µs.

</details>

### Summer 2025, Q2(A) (4 marks)

![Summer 2025 question 2(A)](pathname:///pyq/basic-electronics/S25-2A.png)

<details>
<summary>Show solution</summary>

**Answer:** infinite open-loop gain, infinite input resistance, zero output resistance, infinite bandwidth, infinite CMRR, infinite slew rate, and zero offset voltage.

</details>

### Winter 2025, Q1(a)(ii) (2 marks)

![Winter 2025 question 1(a)(ii)](pathname:///pyq/basic-electronics/W25-1aii.png)

<details>
<summary>Show solution</summary>

**Answer:** infinite gain, infinite input impedance, zero output impedance, infinite bandwidth, infinite CMRR, infinite slew rate, zero offset.

</details>

import PaginatorNavLink from '@theme/PaginatorNavLink';

<nav className="pagination-nav" aria-label="Basic Electronics chapters">
<PaginatorNavLink subLabel="Previous" title="5. Bipolar junction transistor" permalink="/pyq/basic-electronics/5-bipolar-junction-transistor" isNext={false} />
<PaginatorNavLink subLabel="Next" title="7. Electronic communication" permalink="/pyq/basic-electronics/7-electronic-communication" isNext={true} />
</nav>
