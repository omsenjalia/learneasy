---
title: "PYQ: Electronic communication"
---

[All PYQ subjects](/pyq)

# Basic Electronics: 7. Electronic communication

Scores use these papers: Winter 2024, Summer 2025, Winter 2025, Summer 2026. Hardness is an AI estimate. Marks include both sides of an OR choice.

## Frequency modulation and comparison

**Asked 5 times, in 4 of 4 papers. Topic score: 6.3/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 10/10 | 4/10 | 5/10 (18 marks) |

### Winter 2024, Q4(c)1 (1 mark)

![Winter 2024 question 4(c)1](pathname:///pyq/basic-electronics/W24-4c1.png)

<details>
<summary>Show solution</summary>

**Answer (draw three waves):** slow sine (information), fast sine (carrier), and an FM wave of constant height that is crowded where the information is high and spread where it is low.

</details>

### Summer 2025, Q6(3) (2 marks)

![Summer 2025 question 6(3)](pathname:///pyq/basic-electronics/S25-63.png)

<details>
<summary>Show solution</summary>

| AM | FM |
|---|---|
| Amplitude varies | Frequency varies |
| Noise affects it a lot | Good noise immunity |
| Bandwidth $2f_m$ | Much wider bandwidth |
| Simple and cheap | More complex |

</details>

### Winter 2025, Q6(a) OR (5 marks)

![Winter 2025 question 6(a) OR](pathname:///pyq/basic-electronics/W25-6aOR.png)

<details>
<summary>Show solution</summary>

**91.9 FM** means the station's carrier frequency is $91.9$ MHz and it uses frequency modulation.

**FM:** the carrier frequency follows the message while the amplitude stays fixed. $m_f=\Delta f/f_m$. Broadcast FM uses up to $\pm75$ kHz deviation in the 88-108 MHz band. **Draw** message, carrier and FM waves.

</details>

### Summer 2026, Q6(a) (6 marks)

![Summer 2026 question 6(a)](pathname:///pyq/basic-electronics/S26-6a.png)

<details>
<summary>Show solution</summary>

| | AM | FM |
|---|---|---|
| What varies | Carrier amplitude | Carrier frequency |
| Stays constant | Frequency | Amplitude |
| Noise | High | Low |
| Bandwidth | $2f_m$ | $2(\Delta f+f_m)$ |
| Range | Longer | Mostly line of sight |
| Power use | Wasteful | Efficient |

**Draw** message, carrier, AM wave (height changes) and FM wave (waves bunch and spread).

</details>

### Summer 2026, Q6(b) (4 marks)

![Summer 2026 question 6(b)](pathname:///pyq/basic-electronics/S26-6b.png)

<details>
<summary>Show solution</summary>

- **AM:** carrier amplitude varies with the message.
- **FM:** carrier frequency varies with the message.
- **Modulation index:** $m=V_m/V_c$ for AM; $m_f=\Delta f/f_m$ for FM.
- **Frequency deviation:** $\Delta f$, the largest shift of the carrier frequency from its rest value.

</details>

## Amplitude modulation

**Asked 4 times, in 3 of 4 papers. Topic score: 5.3/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 8/10 | 4/10 | 4/10 (16 marks) |

### Winter 2024, Q4(b) (5 marks)

![Winter 2024 question 4(b)](pathname:///pyq/basic-electronics/W24-4b.png)

<details>
<summary>Show solution</summary>

In **AM** the carrier amplitude follows the message: $v=V_c(1+m\sin\omega_mt)\sin\omega_ct$, where $m=\dfrac{V_{max}-V_{min}}{V_{max}+V_{min}}$.

- $m<1$: under-modulation, envelope copies the message.
- $m=1$: 100% modulation, envelope just touches zero.
- $m>1$: over-modulation, the envelope is distorted and the message cannot be recovered cleanly.

**Draw** all three waves.

</details>

### Winter 2024, Q4(c)2 (1 mark)

![Winter 2024 question 4(c)2](pathname:///pyq/basic-electronics/W24-4c2.png)

<details>
<summary>Show solution</summary>

**Answer (draw):** AM input, then a diode, then a capacitor and resistor in parallel to ground. Output is taken across them; the RC follows the envelope.

</details>

### Summer 2025, Q4(A) (5 marks)

![Summer 2025 question 4(A)](pathname:///pyq/basic-electronics/S25-4A.png)

<details>
<summary>Show solution</summary>

**Modulation** is changing a property of a high-frequency carrier according to the message signal, so it can be sent far with a small antenna.

**AM:** the carrier's **amplitude** follows the message; frequency stays fixed.
$$v=V_c(1+m\sin\omega_mt)\sin\omega_ct,\qquad m=V_m/V_c$$
It contains the carrier $f_c$ and two sidebands $f_c\pm f_m$. Bandwidth $=2f_m$. **Draw** message, carrier and AM waves.

</details>

### Winter 2025, Q6(a) (5 marks)

![Winter 2025 question 6(a)](pathname:///pyq/basic-electronics/W25-6a.png)

<details>
<summary>Show solution</summary>

**Modulation:** varying a property of a carrier with the message signal. **Types:** amplitude (AM), frequency (FM) and phase (PM).

**AM:** amplitude follows the message; $v=V_c(1+m\sin\omega_mt)\sin\omega_ct$; bandwidth $2f_m$. **Draw** message, carrier and AM waves.

</details>

import PaginatorNavLink from '@theme/PaginatorNavLink';

<nav className="pagination-nav" aria-label="Basic Electronics chapters">
<PaginatorNavLink subLabel="Previous" title="6. Operational amplifiers" permalink="/pyq/basic-electronics/6-operational-amplifiers" isNext={false} />
</nav>
