---
title: "PYQ: Introduction to electronics"
---

[All PYQ subjects](/pyq)

# Basic Electronics: 1. Introduction to electronics

Scores use these papers: Winter 2024, Summer 2025, Winter 2025, Summer 2026. Hardness is an AI estimate. Marks include both sides of an OR choice.

## Passive components and colour code

**Asked 7 times, in 3 of 4 papers. Topic score: 5.3/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 10/10 | 3/10 | 3/10 (11 marks) |

### Winter 2024, Q1(a)1 (1 mark)

![Winter 2024 question 1(a)1](pathname:///pyq/basic-electronics/W24-1a1.png)

<details>
<summary>Show solution</summary>

| Component | Voltage-current relation |
|---|---|
| Resistor | $v = iR$ |
| Inductor | $v = L\,di/dt$ |
| Capacitor | $i = C\,dv/dt$ |

</details>

### Winter 2024, Q1(a)2 (1 mark)

![Winter 2024 question 1(a)2](pathname:///pyq/basic-electronics/W24-1a2.png)

<details>
<summary>Show solution</summary>

**Answer:** fixed types (ceramic, mica, paper, plastic film, electrolytic, tantalum) and variable types (air-gang, trimmer).

</details>

### Winter 2024, Q1(a)3 (1 mark)

![Winter 2024 question 1(a)3](pathname:///pyq/basic-electronics/W24-1a3.png)

<details>
<summary>Show solution</summary>

Grey, blue, gold, gold gives $8.6\ \Omega \pm 5\%$.

**Answer:** between $8.17\ \Omega$ and $9.03\ \Omega$.

</details>

### Winter 2024, Q1(a)4 (1 mark)

![Winter 2024 question 1(a)4](pathname:///pyq/basic-electronics/W24-1a4.png)

<details>
<summary>Show solution</summary>

**Answer (draw these):**
- **PN diode:** a triangle pointing at a bar (anode to cathode).
- **LED:** the diode symbol with two arrows pointing **away**.
- **BJT:** a base line with a collector lead and an emitter lead. The emitter arrow points **out** for NPN and **in** for PNP.

</details>

### Summer 2025, Q1(1) (1 mark)

![Summer 2025 question 1(1)](pathname:///pyq/basic-electronics/S25-11.png)

<details>
<summary>Show solution</summary>

**Answer:** a passive component cannot amplify or generate power; it only uses or stores energy. Three examples: **resistor, capacitor, inductor**.

</details>

### Summer 2025, Q1(2) (1 mark)

![Summer 2025 question 1(2)](pathname:///pyq/basic-electronics/S25-12.png)

<details>
<summary>Show solution</summary>

Grey = 8, blue = 6, gold multiplier = $0.1$, gold tolerance = $\pm5\%$.

**Answer:** $R = 86\times0.1 = 8.6\ \Omega \pm 5\%$

</details>

### Summer 2026, Q1(a) (5 marks)

![Summer 2026 question 1(a)](pathname:///pyq/basic-electronics/S26-1a.png)

<details>
<summary>Show solution</summary>

An **inductor** is a coil of wire that stores energy in a magnetic field and opposes any change in current: $v = L\,\dfrac{di}{dt}$.

The unit of inductance is the **henry (H)**.

**Applications:** filters and chokes in power supplies, transformers, tuned (LC) circuits in radios, energy storage in switching regulators, relays and motors.

</details>

## Series resonance

**Asked 1 time, in 1 of 4 papers. Topic score: 3.3/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 3/10 | 6/10 | 1/10 (5 marks) |

### Winter 2024, Q1(c) (5 marks)

![Winter 2024 question 1(c)](pathname:///pyq/basic-electronics/W24-1c.png)

<details>
<summary>Show solution</summary>

In a series R-L-C circuit fed by AC, **resonance** happens when $X_L = X_C$, that is $2\pi f L = \dfrac{1}{2\pi f C}$.

$$f_r=\frac{1}{2\pi\sqrt{LC}}$$

At resonance: impedance is minimum ($Z=R$), current is maximum ($I=V/R$), and voltage and current are in phase. $V_L$ and $V_C$ are equal and opposite.

**Draw:** the series R, L, C circuit with an AC source, and a graph of current against frequency with a peak at $f_r$. Below $f_r$ the circuit is capacitive; above it, inductive.

</details>

## Applications of electronics

**Asked 1 time, in 1 of 4 papers. Topic score: 2.0/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 3/10 | 2/10 | 1/10 (2 marks) |

### Winter 2025, Q1(a)(v) (2 marks)

![Winter 2025 question 1(a)(v)](pathname:///pyq/basic-electronics/W25-1av.png)

<details>
<summary>Show solution</summary>

**Answer:** radio and TV broadcasting, mobile phones, satellite communication, radar, optical fibre links, Wi-Fi and Bluetooth, internet modems and routers.

</details>

import PaginatorNavLink from '@theme/PaginatorNavLink';

<nav className="pagination-nav" aria-label="Basic Electronics chapters">
<PaginatorNavLink subLabel="Next" title="2. Current and voltage sources" permalink="/pyq/basic-electronics/2-current-and-voltage-sources" isNext={true} />
</nav>
