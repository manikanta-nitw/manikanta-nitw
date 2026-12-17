# UWB impulse-radio mixer in 180 nm CMOS
**RF integrated circuits · Schematic design · Transient and spectral analysis**

My work covered the pulse generator, oscillator and double-balanced Gilbert mixer, from circuit design through simulation. The central design question was how to generate a brief RF burst and use it to drive frequency translation.

![A three-stage delay chain gates an LC oscillator that drives the Gilbert switching quad.](./signal-path.svg)

## Following the signal

| Stage | Design choice | Simulation check |
|---|---|---|
| Pulse generator | Three current-starved inverters and edge logic | Compare the rising input edge with the trigger pulse. |
| Oscillator | Gate a cross-coupled LC oscillator using a tail-current switch | Inspect the differential burst during the trigger window. |
| Mixer | Route the oscillator outputs to the switching quad and the RF input to the transconductance pair | Check the output waveform and spectrum for frequency translation. |

## A frequency check that can catch wiring errors

The design calculation used a **3.53 GHz RF input** and a **3.33 GHz local oscillator**. The expected intermediate frequency is the absolute difference.

**|3.53 − 3.33| GHz = 0.20 GHz = 200 MHz**, corresponding to a 5 ns period.

A useful diagnostic is to compare that period with the transient waveform and look for the same component in the output spectrum. With a gated oscillator, the burst envelope also affects the spectrum. A peak alone cannot establish conversion gain or port isolation.

## Scope of the evidence

This is a circuit simulation study using 180 nm CMOS parameters. The signal path above is a functional diagram. The numerical example follows the design calculation and is separate from the additional RF input sweeps. Chip fabrication, measured power savings and regulatory compliance are outside the demonstrated results.

*Source · UWB-IR mixer project, design calculations and circuit simulation sections 3–5. This page summarises my project work. The original report and simulator files are omitted.*

[Back to portfolio](https://github.com/manikanta-nitw)
