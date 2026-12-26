---
title: "PYQ: Semiconductor diodes"
---

[All PYQ subjects](/pyq)

# Basic Electronics: 3. Semiconductor diodes

Scores use these papers: Winter 2024, Summer 2025, Winter 2025, Summer 2026. Hardness is an AI estimate. Marks include both sides of an OR choice.

## Special purpose diodes

**Asked 9 times, in 4 of 4 papers. Topic score: 7.0/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 10/10 | 4/10 | 7/10 (27 marks) |

### Winter 2024, Q3(c)1 (3 marks)

![Winter 2024 question 3(c)1](pathname:///pyq/basic-electronics/W24-3c1.png)

<details>
<summary>Show solution</summary>

A **Shockley diode** has four layers (PNPN) and two terminals. It stays **off** until the forward voltage reaches the **breakover voltage**, then switches **on** with a low voltage drop. It turns off only when current falls below the **holding current**.

As a **trigger switch**, a capacitor charges through a resistor until it reaches the breakover voltage. The diode then fires and sends a sharp pulse, for example to the gate of an SCR. **Draw** this RC relaxation circuit.

</details>

### Winter 2024, Q3(c)3 (3 marks)

![Winter 2024 question 3(c)3](pathname:///pyq/basic-electronics/W24-3c3.png)

<details>
<summary>Show solution</summary>

An **optocoupler** puts an LED and a light sensor in one sealed package, giving electrical isolation.

**Types by output:** photodiode, phototransistor, photo-Darlington, photo-SCR and photo-TRIAC.

**Draw** the LED, the arrows of light and the chosen sensor.

</details>

### Summer 2025, Q1(6) (1 mark)

![Summer 2025 question 1(6)](pathname:///pyq/basic-electronics/S25-16.png)

<details>
<summary>Show solution</summary>

**Answer:** a photodiode works in **reverse bias**. Light falling on the junction creates electron-hole pairs, so the reverse current rises in proportion to the light intensity.

</details>

### Summer 2025, Q1(10) (1 mark)

![Summer 2025 question 1(10)](pathname:///pyq/basic-electronics/S25-110.png)

<details>
<summary>Show solution</summary>

**Answer:** Zener diode, photodiode, varactor diode (and avalanche diode).

</details>

### Summer 2025, Q2(C) (2 marks)

![Summer 2025 question 2(C)](pathname:///pyq/basic-electronics/S25-2C.png)

<details>
<summary>Show solution</summary>

A **varactor** is a reverse-biased diode used as a voltage-controlled capacitor. The depletion layer is the dielectric. More reverse voltage widens it, so capacitance **falls**.

**Applications:** tuning circuits in radio and TV, voltage-controlled oscillators, frequency modulators.

</details>

### Summer 2025, Q5(A) (5 marks)

![Summer 2025 question 5(A)](pathname:///pyq/basic-electronics/S25-5A.png)

<details>
<summary>Show solution</summary>

A **tunnel diode** is a very heavily doped PN diode (about 1000 times normal), so its depletion layer is extremely thin and electrons **tunnel** through it.

**V-I curve:** current rises to a **peak** ($I_P$ at $V_P$), then **falls** to a **valley** ($I_V$ at $V_V$) as voltage increases, then rises again like a normal diode. The falling part is **negative resistance**.

**Uses:** high-frequency oscillators, very fast switches, microwave amplifiers.
**Draw** the symbol and the N-shaped curve.

</details>

### Winter 2025, Q1(a)(i) (2 marks)

![Winter 2025 question 1(a)(i)](pathname:///pyq/basic-electronics/W25-1ai.png)

<details>
<summary>Show solution</summary>

| LED | Photodiode |
|---|---|
| Turns current into light | Turns light into current |
| Forward biased | Reverse biased |
| Used in displays and lighting | Used in light sensors and receivers |

</details>

### Summer 2026, Q2(b) (5 marks)

![Summer 2026 question 2(b)](pathname:///pyq/basic-electronics/S26-2b.png)

<details>
<summary>Show solution</summary>

An **LED** is a forward-biased diode. Electrons recombine with holes and release energy as **light**. Materials such as GaAsP and GaN set the colour.

**Advantages:** low power, long life, fast switching, small, rugged, little heat.
**Applications:** indicators, seven-segment displays, room and street lighting, screens, remote controls (infrared), optocouplers.

</details>

### Summer 2026, Q2(b) OR (5 marks)

![Summer 2026 question 2(b) OR](pathname:///pyq/basic-electronics/S26-2bOR.png)

<details>
<summary>Show solution</summary>

A **photodiode** is operated in **reverse bias** with a window over the junction. With no light only a small **dark current** flows. Light creates electron-hole pairs, and the reverse current rises in proportion to the light.

**Characteristics:** reverse current against reverse voltage gives nearly flat lines, one for each light level.

**Applications:** light meters, smoke detectors, remote-control receivers, optical fibre receivers, optocouplers, counters.

</details>

## PN junction diode

**Asked 5 times, in 3 of 4 papers. Topic score: 6.0/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 9/10 | 5/10 | 4/10 (17 marks) |

### Winter 2024, Q2(a) (5 marks)

![Winter 2024 question 2(a)](pathname:///pyq/basic-electronics/W24-2a.png)

<details>
<summary>Show solution</summary>

| Zener breakdown | Avalanche breakdown |
|---|---|
| Heavily doped, thin junction | Lightly doped, wide junction |
| Strong electric field pulls electrons out of bonds | Fast carriers knock out more electrons (chain reaction) |
| Usually below about 6 V | Usually above about 6 V |
| Breakdown voltage falls as temperature rises | Breakdown voltage rises as temperature rises |
| Sharp V-I curve | Less sharp curve |

</details>

### Winter 2024, Q4(c)5 (1 mark)

![Winter 2024 question 4(c)5](pathname:///pyq/basic-electronics/W24-4c5.png)

<details>
<summary>Show solution</summary>

**Answer (draw):** in reverse bias only a tiny leakage current flows until the breakdown voltage $V_Z$. There the current rises sharply while the voltage stays almost constant at $V_Z$.

</details>

### Winter 2024, Q2(a) OR (5 marks)

![Winter 2024 question 2(a) OR](pathname:///pyq/basic-electronics/W24-2aOR.png)

<details>
<summary>Show solution</summary>

A **PN junction diode** joins p-type and n-type material. A depletion layer and a barrier (about 0.7 V for silicon, 0.3 V for germanium) form at the junction.

- **Forward bias** (p positive): the barrier shrinks and current rises quickly after the knee voltage.
- **Reverse bias:** the barrier widens and only a tiny leakage current flows until breakdown.

**Static (DC) resistance:** $R_{dc}=V/I$ at one point.
**Dynamic (AC) resistance:** $r_d=\Delta V/\Delta I$, about $26\ \text{mV}/I$ in forward bias.

**Draw** the circuit and the V-I curve.

</details>

### Summer 2025, Q1(7) (1 mark)

![Summer 2025 question 1(7)](pathname:///pyq/basic-electronics/S25-17.png)

<details>
<summary>Show solution</summary>

**Answer:** plot $I$ against $V$. In reverse bias the current is zero (the line lies along the negative voltage axis). At $V=0$ it turns straight up: unlimited current with no voltage drop.

</details>

### Winter 2025, Q3(a) (5 marks)

![Winter 2025 question 3(a)](pathname:///pyq/basic-electronics/W25-3a.png)

<details>
<summary>Show solution</summary>

**Forward bias:** almost no current until the knee voltage (0.7 V Si, 0.3 V Ge), then current rises exponentially.
**Reverse bias:** a very small saturation current until breakdown, then current rises sharply.

**Equivalent circuits:**
- Ideal: a closed switch when forward biased, open when reverse biased.
- Simplified: a $0.7$ V battery in series with an ideal diode.
- Piecewise linear: battery, plus forward resistance $r_f$, plus ideal diode.

**Draw** the V-I curve and the circuits.

</details>

import PaginatorNavLink from '@theme/PaginatorNavLink';

<nav className="pagination-nav" aria-label="Basic Electronics chapters">
<PaginatorNavLink subLabel="Previous" title="2. Current and voltage sources" permalink="/pyq/basic-electronics/2-current-and-voltage-sources" isNext={false} />
<PaginatorNavLink subLabel="Next" title="4. Regulated power supply" permalink="/pyq/basic-electronics/4-regulated-power-supply" isNext={true} />
</nav>
