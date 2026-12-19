> **[Open the standalone RFIC-CMOS-Mixer repository](https://github.com/manikanta-nitw/RFIC-CMOS-Mixer)** for the current project. This copy keeps earlier portfolio links working.

![Conceptual copper spiral inductors on a silicon die](./silicon.svg)

*AI-generated concept art · Circuit simulation · No fabricated chip*

# 180 nm CMOS impulse-radio mixer

I used Cadence Virtuoso to simulate a gated oscillator driving a Gilbert mixer. The output matched the **200 MHz** difference frequency.

[Signal path](#from-a-trigger-to-a-burst) · [Burst timing](#how-many-cycles-fit) · [LC design](#choosing-the-tank-capacitance) · [Frequency check](#two-frequencies-one-timing-check) · [Walkthrough](#project-walkthrough)

## From a trigger to a burst

![A three-stage delay chain gates an LC oscillator that drives the Gilbert switching quad.](./signal-path.svg)

A short control pulse turns on the oscillator. The burst must reach the mixer with enough amplitude and time for the switching stage to respond.

<details>
<summary><strong>Inspect the three circuit stages</strong></summary>

#### Following the signal

| Stage | Design choice | Simulation check |
|---|---|---|
| Pulse generator | Three current-starved inverters and edge logic | Compare the rising input edge with the trigger pulse. |
| Oscillator | Gate a cross-coupled LC oscillator using a tail-current switch | Inspect the differential burst during the trigger window. |
| Mixer | Route the oscillator outputs to the switching quad and the RF input to the transconductance pair | Check the output waveform and spectrum for frequency translation. |

#### Why the interface matters

The hardest question in the design was whether the oscillator output would be suitable for the next stage. A clean burst at the oscillator can still reach the mixer with the wrong amplitude or bias.

The project used a three-stage current-starved delay chain. Restricting the current changes how quickly each stage switches. The timing difference between the original and delayed edges sets the interval in which the oscillator can build up a burst. A shorter window limits the time available for oscillation to start.

</details>

## How many cycles fit?

![Ideal 3.33 GHz reference gated for 1 ns, corresponding to 3.33 cycles.](./burst-timing.svg)

At 3.33 GHz, one cycle lasts about **300 ps**. The 1 ns pulse in the design calculation leaves just over three cycles for the oscillator to build a useful burst. The drawing assumes an immediate start so the timing is easy to see.

<details>
<summary><strong>Follow a rising edge through the transistor stages</strong></summary>

1. **Set the interval.** A current-starved inverter limits the current available to charge or discharge a node. To first order, the time for a voltage change is approximately C × ΔV / I. With the same load, less current means a longer delay.
2. **Create the burst.** The original input and the delayed edge define a short enable interval. A tail switch controls current through the oscillator during that interval.
3. **Replace tank losses.** The cross-coupled pair supplies negative resistance. At startup, its effect must overcome the losses of the LC tank for the oscillation to grow.
4. **Drive the switching quad.** The RF input pair turns the input voltage into a differential current. The oscillator drives the quad that alternates the direction of that current through the output loads.

A steady-state oscillator can meet its frequency target yet build amplitude too slowly for a short pulse. That is why I would inspect the first few cycles alongside the enable signal.

</details>

## Choosing the tank capacitance

![Ideal LC curve with 1 nH and a 3.33 GHz design point at 2.28 pF.](./tank.svg)

With inductance fixed, doubling the capacitance lowers the ideal frequency by about 29%. The marked point is a calculation. Device parasitics also contribute to the total capacitance.

<details>
<summary><strong>Design notebook · LC resonance and the mixer input</strong></summary>

**Resonance.** For the 1 nH tank assumption in the design calculations, the ideal capacitance at 3.33 GHz is approximately 2.28 pF. This follows from the relation below.

$$
C = \frac{1}{(2\pi f)^2 L}
$$

The result is a target for the total effective capacitance. Device and interconnect capacitances also contribute to that total.

**Signal swing.** The report describes an AC-coupled interface with a 4 kΩ series resistor and a 1 kΩ shunt resistor. The unloaded divider passes one fifth of the input swing. Applying that estimate to the reported 6.5 V peak-to-peak differential swing gives 1.3 V peak-to-peak.

That number alone cannot establish gate reliability. The actual terminal voltages depend on bias, loading and transients. A reliability review would inspect device voltages against the process limits.

</details>

## Two frequencies, one timing check

![Ideal mixing products at 0.20 and 6.86 GHz with a drawn reference waveform showing two five-nanosecond cycles.](./frequency-check.svg)

**3.53 GHz − 3.33 GHz = 200 MHz.** One cycle takes 5 ns. The drawing shows two ideal cycles over 10 ns.

<details>
<summary><strong>Read the waveform checks and simulation limits</strong></summary>

The mixer receives two signals. In an ideal multiplier, the product of their sinusoids contains a component at the sum frequency and another at the difference. The diagram shows both expected frequencies. The drawn waveform represents only the difference term.

The design calculation used a **3.53 GHz RF input** and a **3.33 GHz local oscillator**. The expected intermediate frequency is the absolute difference.

**|3.53 − 3.33| GHz = 0.20 GHz = 200 MHz**, corresponding to a 5 ns period.

A useful diagnostic is to compare that period with the transient waveform and look for the same component in the output spectrum. With a gated oscillator, the burst envelope also affects the spectrum. A peak alone cannot establish conversion gain or port isolation.

#### What I would inspect in each plot

| Plot | Question | Why it matters |
|---|---|---|
| Trigger and oscillator output on the same time axis | Does the burst follow the trigger? | Timing alignment shows whether a short burst belongs to the intended input edge. |
| Differential oscillator outputs | Do the two sides swing in opposition? | A single trace can hide an imbalance between branches. |
| Mixer transient and spectrum | Do time spacing and spectral position agree? | Comparing both views helps catch a mistaken frequency label or time scale. |

The design example, the additional input sweeps and the ideal reference drawing serve different purposes. Only the circuit simulation describes the behaviour of the transistor model.

#### Scope of the evidence

This is a circuit simulation study using 180 nm CMOS parameters. The signal path above is a functional diagram. The numerical example follows the design calculation and is separate from the additional RF input sweeps. Chip fabrication, measured power savings and regulatory compliance are outside the demonstrated results.

*Source · UWB-IR mixer project, design calculations and circuit simulation sections 3–5. This page summarises my project work. The original report and simulator files are omitted.*

</details>

<details>
<summary><strong>Design review · What would I check if the circuit behaved differently?</strong></summary>

| Observation | First comparison | What it can reveal |
|---|---|---|
| Burst starts late | Enable edge versus differential oscillator envelope | Whether the timing circuit or oscillator startup accounts for the delay |
| Frequency shifts when the mixer is connected | Oscillator period before and after loading | Whether the interface changes the effective tank loading |
| Correct frequency but a weak difference component | Differential drive at the switching quad and the output spectrum | Whether the mixer receives enough drive throughout the burst |
| Large peak at the oscillator frequency | Both output branches and their difference | Whether a common signal remains after differential subtraction |

These are proposed diagnostic checks. A complete characterisation would also report conversion gain, port isolation, process and temperature variation, and extracted-layout results.

</details>

## Project walkthrough

**Start at the block diagram.** “I worked in Cadence Virtuoso on the interface between a pulse generator, an LC oscillator and a Gilbert mixer. The tricky part was getting enough oscillator swing during a very short window.”

**Point to the timing figure.** “In one nanosecond there’s room for roughly three cycles. Even if the oscillator settles at the correct frequency, I still need to know how quickly it starts.”

**Finish at the frequency figure.** “The 3.53 GHz input and 3.33 GHz oscillator give a 200 MHz difference. One cycle of that difference signal lasts five nanoseconds. The short burst and the frequency example illustrate different checks. I can’t count a complete five-nanosecond cycle inside a one-nanosecond window.”

*Evidence guide · The illustrations explain the calculations. The underlying work is schematic-level simulation. No fabricated-chip measurements are claimed.*

[Portfolio](https://github.com/manikanta-nitw)  /  [Radar design](https://github.com/manikanta-nitw/manikanta-nitw/tree/main/Counter-UAS-Radar)  ·  **CMOS mixer**  ·  [Antenna array](https://github.com/manikanta-nitw/manikanta-nitw/tree/main/Antenna-Array)  ·  [PRISM](https://github.com/manikanta-nitw/manikanta-nitw/tree/main/PRISM)
