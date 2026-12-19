> **[Open the standalone Microstrip-Antenna-Array repository](https://github.com/manikanta-nitw/Microstrip-Antenna-Array)** for the current project. This copy keeps earlier portfolio links working.

![Illustrated wavefronts overlapping above an array of radiating patches](./interference.svg)

*AI-generated concept art · 2.4 GHz · MATLAB and Ansys HFSS*

# 20-element microstrip antenna array

Our two-person team tested whether moving the patches was worth the extra layout complexity. The second MATLAB run showed **0.25 dB** of additional sidelobe suppression.

## One patch, nineteen gaps

![Rectangular patch dimensions and the 19 intervals in the uniform 20-element array.](./geometry.svg)

A 20-element row has 19 centre-to-centre intervals. That distinction matters when estimating the board length.

<details>
<summary><strong>Read the patch and spacing calculations</strong></summary>

At 2.4 GHz, the free-space wavelength is about 125 mm. Half a wavelength gives a convenient starting separation of 62.5 mm. There are **19 gaps between 20 centres**, so the baseline spans about 1.19 m before adding edge margins. This makes element position a practical layout decision as well as a mathematical variable.

Each patch contributes a field with its own amplitude and phase. Adjusting the amplitudes changes how strongly the elements contribute. Moving an element changes how its contribution lines up with the others at different viewing angles.

</details>

## Why sidelobes matter

![Uniform array factor showing a first sidelobe at about −13.2 dB.](./broadside.svg)

The central peak is the intended beam. The smaller peaks on either side show radiation in other directions. This reference curve assumes equal amplitudes and phases, with values below −40 dB clipped for display.

<details>
<summary><strong>Reproduce the analytical baseline</strong></summary>

For an ideal broadside row of 20 equally excited elements spaced half a wavelength apart, the normalised field magnitude at angle θ from broadside is

$$
A(\theta)=\left|\frac{\sin(20u)}{20\sin u}\right|,\qquad u=\frac{\pi}{2}\sin\theta.
$$

At θ = 0 the limiting value is 1. The graph uses 20 log₁₀ A. It shows the array factor alone, without a patch element pattern or coupling.

</details>

## Three algorithms, fixed spacing

![Amplitude-only comparison at fixed spacing. CTPOA reached −29.47 dB.](./comparison.svg)

The best amplitude-only run improved on the genetic algorithm by **2.51 dB**. The smaller **0.25 dB** gain came from changing positions in a separate experiment.

<details>
<summary><strong>Review the MATLAB runs</strong></summary>

#### 1 · Keep geometry fixed

We set the spacing to half a wavelength (62.5 mm) and held the phases at zero for a broadside beam. Each algorithm adjusted the 20 excitation amplitudes. A more negative peak sidelobe level means less radiation in the strongest sidelobe relative to the main beam.

| MATLAB run | Peak sidelobe level |
|---|---:|
| Genetic algorithm | −26.96 dB |
| Particle swarm optimisation | −28.08 dB |
| Chaotic Tracking and Pelican Optimization Algorithm (CTPOA) | −29.47 dB |

CTPOA improved on the genetic algorithm by **2.51 dB** in this comparison. We used it for the next set of experiments.

#### 2 · Allow the spacing to change

In a separate optimisation run, amplitude control alone gave **−30.23 dB**. Varying both amplitude and position gave **−30.48 dB**. That extra **0.25 dB** came with a nonuniform layout. Before committing to the more complex design, I would check whether the improvement survives coupling and fabrication tolerances.

</details>

<details>
<summary><strong>Reading the two comparisons without mixing up the runs</strong></summary>

The first experiment asked which algorithm gave the lowest sidelobe level with spacing fixed. The second asked which variables to optimise using the selected algorithm. The report gives different amplitude-only values in those experiments.

| Experiment | Starting result | Comparison result | Change |
|---|---:|---:|---:|
| Algorithm selection at fixed spacing | GA −26.96 dB | CTPOA −29.47 dB | 2.51 dB |
| Choice of adjustable variables | Amplitude −30.23 dB | Amplitude and position −30.48 dB | 0.25 dB |

The second row isolates the layout question within that run. Subtracting the first row’s CTPOA value from the second row’s joint result would mix two experiments. The detailed plot in Figure 6.5 gives −30.48 dB, while the report summary gives −30.6 dB. I use the plotted result throughout this page.

</details>

<details>
<summary><strong>See how six configurations were checked in HFSS</strong></summary>

#### 3 · Check the pattern in HFSS

We designed a 38.03 × 29.4 mm rectangular patch on FR-4, simulated its element pattern and imported six sets of coordinates and weights through HFSS Custom Array. The resulting pattern retained the broadside main beam and showed sidelobe suppression near −30 dB.

### Following the data from MATLAB to HFSS

| Input | What it contributes | What to check |
|---|---|---|
| Simulated FR-4 patch | Directional response of one element | Resonance and orientation |
| MATLAB coordinates | Relative locations of all 20 elements | Length units and ordering |
| Excitation weights | Relative drive at each position | Each weight stays attached to the correct element |
| HFSS Custom Array | Combined pattern for the given configuration | Main-beam direction and relative sidelobe heights |

The six imports covered the three first-stage amplitude solutions and three later CTPOA configurations. This allowed us to inspect how a directional patch pattern changed the interpretation of the mathematical array factor.

**Validation boundary** · HFSS combined the isolated patch pattern with the array factor. Mutual coupling and active impedance changes require a separate full-array analysis. The numbers above are MATLAB results, with no fabricated-board measurements.

*Source · Team project report, sections 3.2 and 6.1–6.3. The joint result uses the value in Figure 6.5 and its accompanying text.*

</details>

[Portfolio](https://github.com/manikanta-nitw)  /  [Radar design](https://github.com/manikanta-nitw/manikanta-nitw/tree/main/Counter-UAS-Radar)  ·  [CMOS mixer](https://github.com/manikanta-nitw/manikanta-nitw/tree/main/RFIC)  ·  **Antenna array**  ·  [PRISM](https://github.com/manikanta-nitw/manikanta-nitw/tree/main/PRISM)
