# 2.4 GHz microstrip antenna array
**20 elements · MATLAB · Ansys HFSS · NIT Warangal ECE**

How much does moving the patches help once their excitation amplitudes are already optimised? In our two-person project, we separated that question from the choice of optimisation algorithm.

![Amplitude-only comparison at fixed spacing. CTPOA reached −29.47 dB.](./comparison.svg)

## 1 · Keep geometry fixed

We set the spacing to half a wavelength (62.5 mm) and held the phases at zero for a broadside beam. Each algorithm adjusted the 20 excitation amplitudes. A more negative peak sidelobe level means less radiation in the strongest sidelobe relative to the main beam.

| MATLAB run | Peak sidelobe level |
|---|---:|
| Genetic algorithm | −26.96 dB |
| Particle swarm optimisation | −28.08 dB |
| Chaotic Tracking and Pelican Optimization Algorithm (CTPOA) | −29.47 dB |

CTPOA improved on the genetic algorithm by **2.51 dB** in this comparison. We used it for the next set of experiments.

## 2 · Allow the spacing to change

In a separate optimisation run, amplitude control alone gave **−30.23 dB**. Varying both amplitude and position gave **−30.48 dB**. That extra **0.25 dB** came with a nonuniform layout. Before committing to the more complex design, I would check whether the improvement survives coupling and fabrication tolerances.

## 3 · Check the pattern in HFSS

We designed a 38.03 × 29.4 mm rectangular patch on FR-4, simulated its element pattern and imported six sets of coordinates and weights through HFSS Custom Array. The resulting pattern retained the broadside main beam and showed sidelobe suppression near −30 dB.

**Validation boundary** · HFSS combined the isolated patch pattern with the array factor. Mutual coupling and active impedance changes require a separate full-array analysis. The numbers above are MATLAB results, with no fabricated-board measurements.

*Source · Team project report, sections 3.2 and 6.1–6.3. The joint result uses the value in Figure 6.5 and its accompanying text.*

[Back to portfolio](https://github.com/manikanta-nitw)
