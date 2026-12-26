# Boxes: (page, left, top, right, bottom) on a 1308x924 (two-page scan) or 827x1169 (single page) view.
NAME, SLUG, CODE = "Basic Electronics", "basic-electronics", "113ES"

def q(paper, label, marks, boxes, sol):
    return (paper, label, marks, boxes if isinstance(boxes, list) else [boxes], sol.strip())

def s1(t, b):  # Summer 2025 Q1 one-mark items (page 1, right half)
    return (1, 760, t, 1215, b)

def w(p, t, b):  # single-page papers
    return (p, 75, t, 760, b)

CHAPTERS = [
("1. Introduction to electronics", [
 ("Passive components and colour code", 3, [
  q("S25","1(1)",1,s1(428,447), r"**Answer:** a passive component cannot amplify or generate power; it only uses or stores energy. Three examples: **resistor, capacitor, inductor**."),
  q("S25","1(2)",1,s1(443,475), r"Grey = 8, blue = 6, gold multiplier = $0.1$, gold tolerance = $\pm5\%$." "\n\n" r"**Answer:** $R = 86\times0.1 = 8.6\ \Omega \pm 5\%$"),
  q("S26","1(a)",5,w(1,440,480), r"""
An **inductor** is a coil of wire that stores energy in a magnetic field and opposes any change in current: $v = L\,\dfrac{di}{dt}$.

The unit of inductance is the **henry (H)**.

**Applications:** filters and chokes in power supplies, transformers, tuned (LC) circuits in radios, energy storage in switching regulators, relays and motors."""),
  q("W24","1(a)1",1,(1,210,470,750,505), r"""
| Component | Voltage-current relation |
|---|---|
| Resistor | $v = iR$ |
| Inductor | $v = L\,di/dt$ |
| Capacitor | $i = C\,dv/dt$ |"""),
  q("W24","1(a)2",1,(1,210,505,750,523), r"**Answer:** fixed types (ceramic, mica, paper, plastic film, electrolytic, tantalum) and variable types (air-gang, trimmer)."),
  q("W24","1(a)3",1,(1,210,524,750,560), r"Grey, blue, gold, gold gives $8.6\ \Omega \pm 5\%$." "\n\n" r"**Answer:** between $8.17\ \Omega$ and $9.03\ \Omega$."),
  q("W24","1(a)4",1,(1,210,559,750,577), r"""
**Answer (draw these):**
- **PN diode:** a triangle pointing at a bar (anode to cathode).
- **LED:** the diode symbol with two arrows pointing **away**.
- **BJT:** a base line with a collector lead and an emitter lead. The emitter arrow points **out** for NPN and **in** for PNP.""")]),
 ("Series resonance", 6, [
  q("W24","1(c)",5,(1,150,840,750,916), r"""
In a series R-L-C circuit fed by AC, **resonance** happens when $X_L = X_C$, that is $2\pi f L = \dfrac{1}{2\pi f C}$.

$$f_r=\frac{1}{2\pi\sqrt{LC}}$$

At resonance: impedance is minimum ($Z=R$), current is maximum ($I=V/R$), and voltage and current are in phase. $V_L$ and $V_C$ are equal and opposite.

**Draw:** the series R, L, C circuit with an AC source, and a graph of current against frequency with a peak at $f_r$. Below $f_r$ the circuit is capacitive; above it, inductive.""")]),
 ("Applications of electronics", 2, [
  q("W25","1(a)(v)",2,(1,130,606,700,624), r"**Answer:** radio and TV broadcasting, mobile phones, satellite communication, radar, optical fibre links, Wi-Fi and Bluetooth, internet modems and routers.")])]),

("2. Current and voltage sources", [
 ("Ideal and practical sources", 4, [
  q("S25","1(8)",1,s1(566,583), r"**Answer: True.** An ideal current source has infinite internal resistance, so its current does not depend on the load."),
  q("W24","1(a)5",1,(1,210,575,750,595), r"""
**Answer (draw V on the vertical axis, I on the horizontal):**
- **Ideal voltage source:** a flat horizontal line at $V_S$.
- **Practical voltage source:** a line starting at $V_S$ and sloping down, because $V = V_S - I R_S$."""),
  q("W25","1(a)(iii)",2,(1,130,561,700,579), r"""
- **Practical voltage source:** an ideal source $V_S$ in **series** with a small internal resistance $R_S$. Terminal voltage is $V = V_S - I R_S$.
- **Ideal current source:** supplies the same current to any load. Its internal resistance is infinite. Its V-I graph is a vertical line at $I = I_S$."""),
  q("W25","2(a)",5,(1,85,690,760,728), r"""
**Voltage source:** internal impedance $Z_S$ is in **series** with the source.
$$I_L=\frac{V_S}{Z_S+Z_L},\qquad V_L=V_S\frac{Z_L}{Z_S+Z_L}$$
It behaves well when $Z_S \ll Z_L$. An ideal one has $Z_S=0$.

**Current source:** internal impedance is in **parallel** with the source.
$$I_L=I_S\frac{Z_S}{Z_S+Z_L}$$
It behaves well when $Z_S \gg Z_L$. An ideal one has $Z_S=\infty$.

**Draw** both equivalent circuits with a load connected.""")]),
 ("Source and load calculations", 5, [
  q("S26","1(b)",5,[(1,75,498,760,520),(2,70,425,412,735)], r"""
The $15\ k\Omega$ and $470\ k\Omega$ resistors are in parallel:
$$R_P=\frac{15\times470}{485}=14.54\ k\Omega$$
They are in series with $5\ k\Omega$ across the $10$ V source:
$$V_0=10\times\frac{14.54}{19.54}$$
**Answer:** $V_0 \approx 7.44$ V"""),
  q("W24","1(b)",5,(1,85,610,760,838), r"""
$Z_S=2\ k\Omega$, $Z_1=20\ k\Omega$ and $Z_2=60\ k\Omega$ are all in parallel across the $2$ mA source.
$$V=\frac{2\ \text{mA}}{\frac12+\frac1{20}+\frac1{60}\ \text{mS}}=3.53\ \text{V}$$
$$I_{60k}=\frac{3.53}{60\ k\Omega}$$
**Answer:** $\approx 58.8\ \mu$A"""),
  q("W25","2(b)",5,(1,85,745,760,980), r"""
**(a)** $V_{AB}=20\times\dfrac{20}{620}=0.645$ V, current $=32.3$ mA

**(b)** $V_{AB}=20\times\dfrac{1200}{1800}=13.33$ V, current $=11.1$ mA

**Answer:** (b) is the better **voltage** source condition, because the load is larger than the internal resistance. (a) is the better **current** source condition, because the load is much smaller, so the current is almost $20/600$.""")])]),

("3. Semiconductor diodes", [
 ("PN junction diode", 5, [
  q("S25","1(7)",1,s1(551,568), r"**Answer:** plot $I$ against $V$. In reverse bias the current is zero (the line lies along the negative voltage axis). At $V=0$ it turns straight up: unlimited current with no voltage drop."),
  q("W24","2(a)",5,(1,85,920,760,952), r"""
| Zener breakdown | Avalanche breakdown |
|---|---|
| Heavily doped, thin junction | Lightly doped, wide junction |
| Strong electric field pulls electrons out of bonds | Fast carriers knock out more electrons (chain reaction) |
| Usually below about 6 V | Usually above about 6 V |
| Breakdown voltage falls as temperature rises | Breakdown voltage rises as temperature rises |
| Sharp V-I curve | Less sharp curve |"""),
  q("W24","4(c)5",1,(2,185,950,700,968), r"**Answer (draw):** in reverse bias only a tiny leakage current flows until the breakdown voltage $V_Z$. There the current rises sharply while the voltage stays almost constant at $V_Z$."),
  q("W24","2(a) OR",5,(1,85,948,760,975), r"""
A **PN junction diode** joins p-type and n-type material. A depletion layer and a barrier (about 0.7 V for silicon, 0.3 V for germanium) form at the junction.

- **Forward bias** (p positive): the barrier shrinks and current rises quickly after the knee voltage.
- **Reverse bias:** the barrier widens and only a tiny leakage current flows until breakdown.

**Static (DC) resistance:** $R_{dc}=V/I$ at one point.
**Dynamic (AC) resistance:** $r_d=\Delta V/\Delta I$, about $26\ \text{mV}/I$ in forward bias.

**Draw** the circuit and the V-I curve."""),
  q("W25","3(a)",5,(1,85,1003,760,1040), r"""
**Forward bias:** almost no current until the knee voltage (0.7 V Si, 0.3 V Ge), then current rises exponentially.
**Reverse bias:** a very small saturation current until breakdown, then current rises sharply.

**Equivalent circuits:**
- Ideal: a closed switch when forward biased, open when reverse biased.
- Simplified: a $0.7$ V battery in series with an ideal diode.
- Piecewise linear: battery, plus forward resistance $r_f$, plus ideal diode.

**Draw** the V-I curve and the circuits.""")]),
 ("Special purpose diodes", 4, [
  q("S25","1(6)",1,s1(536,554), r"**Answer:** a photodiode works in **reverse bias**. Light falling on the junction creates electron-hole pairs, so the reverse current rises in proportion to the light intensity."),
  q("S25","1(10)",1,s1(597,615), r"**Answer:** Zener diode, photodiode, varactor diode (and avalanche diode)."),
  q("S25","2(C)",2,(1,760,733,1270,772), r"""
A **varactor** is a reverse-biased diode used as a voltage-controlled capacitor. The depletion layer is the dielectric. More reverse voltage widens it, so capacitance **falls**.

**Applications:** tuning circuits in radio and TV, voltage-controlled oscillators, frequency modulators."""),
  q("S25","5(A)",5,(2,725,78,1265,112), r"""
A **tunnel diode** is a very heavily doped PN diode (about 1000 times normal), so its depletion layer is extremely thin and electrons **tunnel** through it.

**V-I curve:** current rises to a **peak** ($I_P$ at $V_P$), then **falls** to a **valley** ($I_V$ at $V_V$) as voltage increases, then rises again like a normal diode. The falling part is **negative resistance**.

**Uses:** high-frequency oscillators, very fast switches, microwave amplifiers.
**Draw** the symbol and the N-shaped curve."""),
  q("S26","2(b)",5,w(1,612,635), r"""
An **LED** is a forward-biased diode. Electrons recombine with holes and release energy as **light**. Materials such as GaAsP and GaN set the colour.

**Advantages:** low power, long life, fast switching, small, rugged, little heat.
**Applications:** indicators, seven-segment displays, room and street lighting, screens, remote controls (infrared), optocouplers."""),
  q("S26","2(b) OR",5,w(1,668,710), r"""
A **photodiode** is operated in **reverse bias** with a window over the junction. With no light only a small **dark current** flows. Light creates electron-hole pairs, and the reverse current rises in proportion to the light.

**Characteristics:** reverse current against reverse voltage gives nearly flat lines, one for each light level.

**Applications:** light meters, smoke detectors, remote-control receivers, optical fibre receivers, optocouplers, counters."""),
  q("W24","3(c)1",3,(2,75,630,700,690), r"""
A **Shockley diode** has four layers (PNPN) and two terminals. It stays **off** until the forward voltage reaches the **breakover voltage**, then switches **on** with a low voltage drop. It turns off only when current falls below the **holding current**.

As a **trigger switch**, a capacitor charges through a resistor until it reaches the breakover voltage. The diode then fires and sends a sharp pulse, for example to the gate of an SCR. **Draw** this RC relaxation circuit."""),
  q("W24","3(c)3",3,(2,75,705,700,720), r"""
An **optocoupler** puts an LED and a light sensor in one sealed package, giving electrical isolation.

**Types by output:** photodiode, phototransistor, photo-Darlington, photo-SCR and photo-TRIAC.

**Draw** the LED, the arrows of light and the chosen sensor."""),
  q("W25","1(a)(i)",2,(1,130,515,700,534), r"""
| LED | Photodiode |
|---|---|
| Turns current into light | Turns light into current |
| Forward biased | Reverse biased |
| Used in displays and lighting | Used in light sensors and receivers |""")])]),

("4. Regulated power supply", [
 ("Rectifiers", 6, [
  q("S25","4(B)",5,(2,108,782,620,800), r"""
For a half-wave rectifier with input $V_m\sin\omega t$ and ideal diode:

- $I_{dc}=\dfrac{I_m}{\pi}$, $\quad V_{dc}=\dfrac{V_m}{\pi}$
- $I_{rms}=\dfrac{I_m}{2}$
- Ripple factor $r=\sqrt{(I_{rms}/I_{dc})^2-1}=\sqrt{(\pi/2)^2-1}=1.21$
- Efficiency $\eta=\dfrac{I_{dc}^2R_L}{I_{rms}^2(R_L+r_d)}=\dfrac{0.406}{1+r_d/R_L}$, at most $40.6\%$
- PIV $=V_m$, output frequency $=f$"""),
  q("S26","3(a)",5,w(1,725,765), r"""
**Half-wave rectifier:** one diode in series with the load. It conducts in the positive half cycle and blocks the negative half, so the output is pulses of one polarity. **Draw** the circuit and the input and output waveforms.

**Why bridge is preferred to center-tap:** it needs no center-tapped transformer, so it is cheaper and smaller. (Also, each diode's PIV is only $V_m$.)"""),
  q("S26","3(b)",5,w(1,785,862), r"""
Secondary rms voltage $=220/12=18.33$ V, so $V_m=18.33\sqrt2=25.93$ V.

| | Bridge | Center tap |
|---|---|---|
| $V_{dc}$ | $2V_m/\pi=16.5$ V | $2(V_m/2)/\pi=8.25$ V |
| PIV | $V_m=25.9$ V | $2(V_m/2)=25.9$ V |

This takes $25.93$ V as the **whole** secondary, center-tapped for the second circuit."""),
  q("W24","2(b)",5,(2,140,60,760,108), r"""
**Ripple factor:** rms value of the AC part of the output divided by its DC value.

With diode resistance $r_d$: $I_m=\dfrac{V_m}{r_d+R_L}$, $I_{dc}=I_m/\pi$, $I_{rms}=I_m/2$.

$$P_{dc}=\left(\frac{I_m}{\pi}\right)^2R_L,\qquad P_{ac}=\left(\frac{I_m}{2}\right)^2(r_d+R_L)$$
$$\eta=\frac{P_{dc}}{P_{ac}}=\frac{4}{\pi^2}\cdot\frac{R_L}{r_d+R_L}=\frac{40.6\%}{1+r_d/R_L}$$"""),
  q("W25","1(a)(vi)",2,(1,130,627,700,666), r"""
**Answer (draw both under a sine input):**
- **Half wave:** only positive half-sines, with a gap every other half cycle. Frequency $f$, $V_{dc}=V_m/\pi$.
- **Full wave:** a positive half-sine in every half cycle. Frequency $2f$, $V_{dc}=2V_m/\pi$.""")]),
 ("Zener voltage regulator", 5, [
  q("S25","6(2)",4,(2,725,492,1265,705), r"""
First check whether the Zener turns on. Without it, the load voltage would be
$$V=20\times\frac{3}{5+3}=7.5\ \text{V}$$
This is **less than** $V_Z=8$ V, so the Zener stays off.

**Answer:** $I_Z=0$ and $I_L=\dfrac{20}{8\,k\Omega}=2.5$ mA"""),
  q("S26","2(a)",5,w(1,553,592), r"""
The Zener is connected in **reverse** across the load, with a series resistor $R_S$. In breakdown its voltage stays at $V_Z$.

$$I_S=\frac{V_{in}-V_Z}{R_S},\qquad I_Z=I_S-I_L,\qquad V_{out}=V_Z$$

- **Input rises:** $I_S$ rises, the Zener takes the extra current, and the extra voltage drops across $R_S$.
- **Load current rises:** $I_Z$ falls by the same amount, so $I_S$ and $V_{out}$ stay the same.

It works while $I_Z$ stays between $I_{Z(min)}$ and $I_{Z(max)}$. **Draw** the circuit."""),
  q("W25","1(a)(iv)",2,(1,130,583,700,601), r"**Answer (draw):** $V_{in}$, then series resistor $R_S$, then a Zener in reverse (cathode to the positive side) in parallel with load $R_L$. Output $V_{out}=V_Z$.")])]),

("5. Bipolar junction transistor", [
 ("Transistor configurations and structure", 6, [
  q("S25","1(3)",1,s1(474,505), r"""
$I_{CBO}$ is the collector leakage with the **emitter open** (common base). $I_{CEO}$ is the leakage with the **base open** (common emitter), and it is much larger.

**Answer:** $I_{CEO}=(1+\beta)\,I_{CBO}=\dfrac{I_{CBO}}{1-\alpha}$"""),
  q("S25","1(5)",1,s1(519,538), r"**Answer:** common collector. The output is taken at the emitter and it follows the input: voltage gain is about 1 with no phase shift."),
  q("S25","2(B)",4,(1,760,659,1270,692), r"""
**CE:** the emitter is common, input at the base, output at the collector. Draw it with $V_{BB}$ and $V_{CC}$.

Since $I_E=I_B+I_C$, $\alpha=I_C/I_E$ and $\beta=I_C/I_B$:
$$\alpha=\frac{I_C}{I_C+I_B}=\frac{\beta}{\beta+1}$$"""),
  q("S25","2(B) OR",4,(1,760,702,1270,736), r"""
**CC:** the collector is common, input at the base, output at the emitter. Draw it with a load $R_E$.

Current gain $\gamma=\dfrac{I_E}{I_B}=\dfrac{I_B+I_C}{I_B}=1+\beta=\dfrac{1}{1-\alpha}$

Output current: $I_E=(1+\beta)I_B+(1+\beta)I_{CBO}$"""),
  q("S26","4(a)",6,w(1,938,975), r"""
**Circuit:** NPN with emitter common; $V_{BB}$ on the base side, $V_{CC}$ on the collector side.

**Input characteristics** ($I_B$ against $V_{BE}$ at fixed $V_{CE}$): like a forward diode. Raising $V_{CE}$ shifts the curve slightly right.

**Output characteristics** ($I_C$ against $V_{CE}$ at fixed $I_B$):
- **Saturation:** small $V_{CE}$, $I_C$ rises steeply.
- **Active:** $I_C\approx\beta I_B$, nearly flat. Used for amplifying.
- **Cut-off:** below the $I_B=0$ line."""),
  q("W24","4(a)",5,(2,100,718,760,775), r"""
**Structure:** three layers, NPN or PNP, with two junctions. Draw both symbols; the arrow is on the emitter.

| | Emitter | Base | Collector |
|---|---|---|---|
| Doping | Heavy | Light | Medium |
| Size | Medium | Very thin | Largest |
| Current | $I_E$ (largest) | $I_B$ (very small) | $I_C\approx I_E$ |

$$I_E=I_B+I_C$$"""),
  q("W24","2(c)",5,(2,140,125,760,145), r"""
| | CE | CB | CC |
|---|---|---|---|
| Input resistance | Medium | Low | High |
| Output resistance | Medium | High | Low |
| Current gain | High ($\beta$) | Below 1 ($\alpha$) | High ($1+\beta$) |
| Voltage gain | High | High | About 1 |
| Phase shift | $180^\circ$ | $0^\circ$ | $0^\circ$ |
| Use | Audio amplifiers | High-frequency circuits | Impedance matching, buffer |"""),
  q("W24","4(c)4",1,(2,185,915,700,952), r"**Answer:** $\beta=\dfrac{\alpha}{1-\alpha}$ and $\alpha=\dfrac{\beta}{1+\beta}$"),
  q("W24","4(c)6",1,(2,185,968,700,985), r"**Answer:** CC has high input and low output resistance, with voltage gain near 1. It is used as a **buffer** (emitter follower) and for impedance matching."),
  q("W25","3(b) OR",5,(2,130,140,760,178), r"""
| | CB | CE | CC |
|---|---|---|---|
| Common terminal | Base | Emitter | Collector |
| Input resistance | Low | Medium | High |
| Output resistance | High | Medium | Low |
| Current gain | $\alpha<1$ | $\beta$, high | $1+\beta$, high |
| Voltage gain | High | High | About 1 |
| Phase shift | $0^\circ$ | $180^\circ$ | $0^\circ$ |"""),
  q("W25","4(a)",6,(2,85,255,760,295), r"""
**Circuit:** NPN, emitter common, $V_{BB}$ and $R_B$ at the base, $V_{CC}$ and $R_C$ at the collector.

**Input:** $I_B$ against $V_{BE}$ with $V_{CE}$ fixed; current starts near $0.7$ V (Si).
**Output:** $I_C$ against $V_{CE}$ for several $I_B$ values, showing **saturation**, **active** (flat, $I_C\approx\beta I_B$) and **cut-off** regions. Draw both sets of curves.""")]),
 ("Current gain numericals", 5, [
  q("S25","3(1)",5,(1,760,810,1270,842), r"""
Given $\alpha=0.993$, $I_E=10$ mA, $I_{CO}=0.5\ \mu$A.

- $I_C=\alpha I_E+I_{CO}=9.9305$ mA
- $I_B=I_E-I_C=69.5\ \mu$A
- $\beta=\dfrac{\alpha}{1-\alpha}=141.9$
- $I_{CEO}=\dfrac{I_{CO}}{1-\alpha}=71.4\ \mu$A"""),
  q("S26","4(b)",4,(2,110,122,760,158), r"""
$$I_C=\alpha I_E+I_{CO}=0.98(1)+0.001=0.981\ \text{mA}$$
$$I_B=I_E-I_C$$
**Answer:** $I_C=0.981$ mA, $I_B=19\ \mu$A"""),
  q("W25","4(b)",4,(2,130,313,760,372), r"""
$$\alpha=\frac{\Delta I_C}{\Delta I_E}=0.995,\qquad \beta=\frac{\alpha}{1-\alpha}=\frac{0.995}{0.005}$$
**Answer:** $\alpha=0.995$, $\beta=199$""")]),
 ("Biasing and operating point", 7, [
  q("S25","3(2)",5,(2,100,90,620,390), r"""
$$I_B=\frac{5-0.7}{15\,k\Omega}=286.7\ \mu\text{A},\qquad I_C=200I_B=57.3\ \text{mA}$$
$$V_{CE}=10-I_C(50)=7.13\ \text{V}$$
**Q point:** $(V_{CE},I_C)=(7.13\ \text{V},\ 57.3\ \text{mA})$

**Load line:** join $(10\ \text{V},0)$ to $(0,\ 10/50=200\ \text{mA})$ and mark Q on it."""),
  q("S25","3(3)",5,(2,100,398,620,668), r"""
Germanium, so $V_{BE}=0.3$ V.
$$I_B=\frac{10-0.3}{47\,k\Omega}=206.4\ \mu\text{A},\qquad I_C=100I_B=20.64\ \text{mA}$$
$$V_{CE}=20-I_C(330)$$
**Answer:** $V_{CE}\approx13.19$ V"""),
  q("S26","4(a) OR",6,w(1,998,1035), r"""
**Why biasing:** it sets fixed DC values of $I_C$ and $V_{CE}$ (the Q point) so the AC signal is amplified without clipping.

**If Q shifts:** towards saturation, the positive half of the collector current is clipped; towards cut-off, the other half is clipped. Both distort the output.

**A biasing circuit should:**
1. Keep the transistor in the active region.
2. Keep Q steady when temperature or $\beta$ changes.
3. Forward bias the emitter junction and reverse bias the collector junction.
4. Not load the signal source much.""")]),
 ("Transistor as a switch", 5, [
  q("W24","3(b)",5,(2,140,560,760,583), r"""
- **OFF (cut-off):** $V_{in}$ low, $I_B=0$, $I_C\approx0$, $V_{CE}\approx V_{CC}$: an open switch.
- **ON (saturation):** $V_{in}$ high enough that $I_B>I_C/\beta$, $V_{CE}\approx V_{CE(sat)}$: a closed switch.

Silicon needs $V_{BE}\approx0.7$ V to turn on and saturates near $0.2$ V. Germanium needs about $0.3$ V and saturates near $0.1$ V. Silicon has far less leakage, so it is preferred. **Draw** the circuit with $R_B$ and $R_C$."""),
  q("W24","3(b) OR",5,(2,140,595,760,615), r"""
With the output taken at the collector, a common-emitter switch is a **NOT gate**:

| Input | Transistor | Output |
|---|---|---|
| Low (0 V) | Cut-off | $V_{CC}$ (high) |
| High | Saturated | about 0.2 V (low) |

Si turns on near $0.7$ V, Ge near $0.3$ V. **Draw** $R_B$ to the base, $R_C$ to $V_{CC}$, emitter grounded."""),
  q("W25","3(b)",5,(2,130,95,760,135), r"""
A transistor switches using the **cut-off** and **saturation** modes.

- **OFF:** both junctions reverse biased, $I_B=0$, $V_{CE}\approx V_{CC}$.
- **ON:** both junctions forward biased, large $I_B$, $V_{CE}\approx0.2$ V and $I_C\approx V_{CC}/R_C$.""")])]),

("6. Operational amplifiers", [
 ("Op-amp basics and ideal characteristics", 3, [
  q("S25","1(4)",1,s1(505,521), r"**Answer:** common mode rejection ratio $=A_d/A_{cm}$, or $20\log(A_d/A_{cm})$ in dB. Higher means better noise rejection."),
  q("S25","1(9)",1,s1(582,600), r"**Answer:** slew rate is the maximum rate of change of output voltage, $\left(dV_o/dt\right)_{max}$, in V/µs."),
  q("S25","2(A)",4,(1,760,628,1270,648), r"**Answer:** infinite open-loop gain, infinite input resistance, zero output resistance, infinite bandwidth, infinite CMRR, infinite slew rate, and zero offset voltage."),
  q("W25","1(a)(ii)",2,(1,130,538,700,556), r"**Answer:** infinite gain, infinite input impedance, zero output impedance, infinite bandwidth, infinite CMRR, infinite slew rate, zero offset."),
  q("W24","4(c)3",1,(2,185,898,700,916), r"""
**Block diagram:** differential input stage, then intermediate gain stage, then level shifter, then output stage.

**IC 741 pins:** 1 offset null, 2 inverting input, 3 non-inverting input, 4 $-V_{CC}$, 5 offset null, 6 output, 7 $+V_{CC}$, 8 not connected.""")]),
 ("Amplifier and adder circuits", 6, [
  q("S25","6(1)",4,(2,690,245,1270,470), r"""
This is an inverting summing amplifier. (The figure shows the $+$ and $-$ signs the other way round, which looks like a drawing slip.)
$$V_o=-R_f\left(\frac{V_1}{33k}+\frac{V_2}{22k}+\frac{V_3}{12k}\right)$$
$$=-100\left(\frac{0.5}{33}-\frac{0.5}{22}+\frac{0.9}{12}\right)$$
**Answer:** $V_o\approx-6.74$ V"""),
  q("S26","5(a)",6,(2,70,180,760,225), r"""
**Voltage follower:** input to the $+$ terminal, output wired straight back to the $-$ terminal. $V_o=V_{in}$, gain 1, very high input and very low output resistance. Used as a buffer.

**Summing amplifier (inverting):** inputs through $R_1,R_2,R_3$ to the $-$ terminal, $R_f$ as feedback, $+$ grounded. The $-$ terminal is a virtual ground, so
$$V_o=-R_f\left(\frac{V_1}{R_1}+\frac{V_2}{R_2}+\frac{V_3}{R_3}\right)$$"""),
  q("S26","5(b)",4,[(2,110,242,760,285),(2,412,425,780,735)], r"""
Non-inverting adder. With $R_a=R_b$:
$$V_1=\frac{V_a+V_b}{2}=3\ \text{V}$$
$$V_o=\left(1+\frac{R_f}{R_1}\right)V_1=4\times3$$
**Answer:** $V_o=12$ V"""),
  q("W24","3(a)",5,(2,100,252,760,535), r"""
**Virtual ground:** the open-loop gain is huge, so both inputs are at almost the same voltage. With $+$ grounded, point A is at about 0 V though not wired to ground.
$$V_o=-8\left(\frac{1}{2}+\frac{1}{4}+\frac{2}{8}\right)$$
**Answer:** $V_o=-8$ V"""),
  q("W25","5(a)",5,(2,85,393,760,455), r"""
An **op-amp** is a high-gain, direct-coupled differential amplifier. **Blocks:** input differential stage, intermediate gain stage, level shifter, output stage.

**Inverting amplifier:** $V_{in}$ through $R_1$ to $-$, $R_f$ from output to $-$, $+$ grounded. The $-$ input is a virtual ground and takes no current:
$$\frac{V_{in}}{R_1}=-\frac{V_o}{R_f}\quad\Rightarrow\quad A_v=\frac{V_o}{V_{in}}=-\frac{R_f}{R_1}$$"""),
  q("W25","5(b)",5,(2,130,470,760,510), r"""
**Applications:** amplifiers, adder, subtractor, integrator, differentiator, comparator, filters, oscillators, voltage follower.

**Summing amplifier:** inputs through resistors to the $-$ terminal with feedback $R_f$.
$$V_o=-R_f\left(\frac{V_1}{R_1}+\frac{V_2}{R_2}+\frac{V_3}{R_3}\right)$$
If all resistors are equal, $V_o=-(V_1+V_2+V_3)$."""),
  q("W25","6(b)",5,(2,130,643,760,719), r"""
**Circuit:** $V_{in}$ to $+$; $R_F$ from output to $-$; $R_1$ from $-$ to ground.
$$A_v=1+\frac{R_F}{R_1}=13$$
- $V_{in}=250$ mV: $V_o=3.25$ V
- $V_{in}=3$ V: the formula gives $39$ V, above the supply, so the output **saturates** at about $+15$ V.""")]),
 ("Integrator and differentiator", 7, [
  q("S25","5(B)",5,(2,725,113,1265,142), r"""
**Circuit:** $R$ at the $-$ input, capacitor $C$ in the feedback path, $+$ grounded.

The $-$ input is a virtual ground, so $\dfrac{V_{in}}{R}=-C\dfrac{dV_o}{dt}$.
$$V_o=-\frac{1}{RC}\int V_{in}\,dt$$"""),
  q("S25","5(B) OR",5,(2,725,158,1265,188), r"""
**Circuit:** capacitor $C$ at the $-$ input, resistor $R$ in the feedback path, $+$ grounded.

$C\dfrac{dV_{in}}{dt}=-\dfrac{V_o}{R}$, so
$$V_o=-RC\frac{dV_{in}}{dt}$$
(The paper's second line says "integrator"; it should say differentiator.)"""),
  q("W24","3(c)2",3,(2,75,690,700,705), r"""
$R$ at the $-$ input, $C$ in feedback, $+$ grounded.
$$V_o=-\frac{1}{RC}\int V_{in}\,dt$$
A square wave in gives a triangular wave out. **Draw** the circuit and waveforms.""")])]),

("7. Electronic communication", [
 ("Amplitude modulation", 4, [
  q("S25","4(A)",5,(2,108,735,620,755), r"""
**Modulation** is changing a property of a high-frequency carrier according to the message signal, so it can be sent far with a small antenna.

**AM:** the carrier's **amplitude** follows the message; frequency stays fixed.
$$v=V_c(1+m\sin\omega_mt)\sin\omega_ct,\qquad m=V_m/V_c$$
It contains the carrier $f_c$ and two sidebands $f_c\pm f_m$. Bandwidth $=2f_m$. **Draw** message, carrier and AM waves."""),
  q("W24","4(b)",5,(2,100,788,760,830), r"""
In **AM** the carrier amplitude follows the message: $v=V_c(1+m\sin\omega_mt)\sin\omega_ct$, where $m=\dfrac{V_{max}-V_{min}}{V_{max}+V_{min}}$.

- $m<1$: under-modulation, envelope copies the message.
- $m=1$: 100% modulation, envelope just touches zero.
- $m>1$: over-modulation, the envelope is distorted and the message cannot be recovered cleanly.

**Draw** all three waves."""),
  q("W24","4(c)2",1,(2,185,880,700,897), r"**Answer (draw):** AM input, then a diode, then a capacitor and resistor in parallel to ground. Output is taken across them; the RC follows the envelope."),
  q("W25","6(a)",5,(2,85,527,760,568), r"""
**Modulation:** varying a property of a carrier with the message signal. **Types:** amplitude (AM), frequency (FM) and phase (PM).

**AM:** amplitude follows the message; $v=V_c(1+m\sin\omega_mt)\sin\omega_ct$; bandwidth $2f_m$. **Draw** message, carrier and AM waves.""")]),
 ("Frequency modulation and comparison", 4, [
  q("S25","6(3)",2,(2,725,718,1265,742), r"""
| AM | FM |
|---|---|
| Amplitude varies | Frequency varies |
| Noise affects it a lot | Good noise immunity |
| Bandwidth $2f_m$ | Much wider bandwidth |
| Simple and cheap | More complex |"""),
  q("S26","6(a)",6,(2,70,305,760,345), r"""
| | AM | FM |
|---|---|---|
| What varies | Carrier amplitude | Carrier frequency |
| Stays constant | Frequency | Amplitude |
| Noise | High | Low |
| Bandwidth | $2f_m$ | $2(\Delta f+f_m)$ |
| Range | Longer | Mostly line of sight |
| Power use | Wasteful | Efficient |

**Draw** message, carrier, AM wave (height changes) and FM wave (waves bunch and spread)."""),
  q("S26","6(b)",4,(2,110,362,760,405), r"""
- **AM:** carrier amplitude varies with the message.
- **FM:** carrier frequency varies with the message.
- **Modulation index:** $m=V_m/V_c$ for AM; $m_f=\Delta f/f_m$ for FM.
- **Frequency deviation:** $\Delta f$, the largest shift of the carrier frequency from its rest value."""),
  q("W24","4(c)1",1,(2,185,862,700,880), r"**Answer (draw three waves):** slow sine (information), fast sine (carrier), and an FM wave of constant height that is crowded where the information is high and spread where it is low."),
  q("W25","6(a) OR",5,(2,85,590,760,635), r"""
**91.9 FM** means the station's carrier frequency is $91.9$ MHz and it uses frequency modulation.

**FM:** the carrier frequency follows the message while the amplitude stays fixed. $m_f=\Delta f/f_m$. Broadcast FM uses up to $\pm75$ kHz deviation in the 88-108 MHz band. **Draw** message, carrier and FM waves.""")])])]
