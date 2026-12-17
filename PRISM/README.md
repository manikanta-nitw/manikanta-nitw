![Sculptural interpretation of a tilted wavefront over a patterned panel](./wavefront.svg)

*AI-generated concept art · 3.3–4.3 GHz · Analytical model*

# PRISM · 5G reflectarray inverse design

PRISM stands for **Physics-Informed Reflectarray Inverse System Modelling**. Our three-person team modelled a 5G reflectarray with 400 copper cells. Its beam peaked at **20°** even though nearly half the square Phoenix test predictions missed our width tolerance.

## Reading the 20 × 20 surface

![Calculated target phase across a 20 by 20 reflectarray](./phase.svg)

Each colour represents the required reflection phase. Feed distance creates the curved bands. Steering the beam shifts them across the panel.

<details>
<summary><strong>Why the phase map has curved bands</strong></summary>

The feed is farther from the corners of the aperture than from its centre. The required phase compensates for that varying path length. Steering adds a second term that varies across the aperture.

For the principal plane used here, the phase before wrapping is

$$
\Phi(x,y) = \frac{2\pi}{\lambda} \left(\sqrt{x^2+y^2+F^2} - x\sin\theta_0\right).
$$

Here, *F* is the feed distance, *λ* is wavelength and *θ₀* is the desired beam angle. The map wraps each value into a single turn. A sudden colour change at the wrap boundary can therefore represent two phases that are close together.

</details>

<details>
<summary><strong>Explore the cell designs and five regression methods</strong></summary>

*B.Tech major project · Electronics and Communication Engineering · NIT Warangal · 2026–27 · Three-person team*

#### How wide should each copper loop be?

A reflectarray steers radio waves by changing the phase of the reflection at each point on a flat board. Our design problem ran in reverse. We knew the phase we wanted at each cell and needed to find a copper dimension that would produce it.

The map above shows the **required phase** at each cell, calculated for a centred feed 300 mm above a 300 × 300 mm aperture. The rings compensate for differences in distance from the feed. The shift to the right comes from steering the beam 20° along the positive x-axis. Each colour represents a phase between −180° and +180°.

#### Choosing a cell

We modelled 11 copper patterns on 1.6 mm FR-4 at a 15 mm pitch. We used equivalent circuits and transmission-line theory to estimate reflection phase across 3.3–4.3 GHz. A useful cell needs a wide phase range and a response that tolerates small changes in copper dimensions.

| Selected geometry | Mean phase range | Peak sensitivity |
|---|---:|---:|
| Solid square patch | 9.4° | 18.4°/mm |
| Square loop | 325.0° | 2,039.6°/mm |
| Double square loop | 348.6° | 1,258.7°/mm |
| Square Phoenix | 344.9° | 1,263.3°/mm |

The square Phoenix offered nearly a full turn of phase with lower peak sensitivity than the single square loop. We used it for the array study.

#### From geometry to a beam

1. **Generate examples.** We swept geometry in 0.1 mm increments across frequency, incidence angle and TE/TM polarisation to produce 106,040 analytical samples.
2. **Predict dimensions.** We compared random forest, XGBoost, a multilayer perceptron, support vector regression and k-nearest neighbours for each geometry. K-nearest neighbours gave the lowest test error for the square Phoenix.
3. **Check the result.** A Streamlit dashboard assembled the array and exported dimensions as CSV for CAD use. We passed predicted widths back through the forward model to calculate phase error and the resulting array factor.

</details>

## How often did the width prediction pass?

![KNN tolerance by geometry, ranging from 44.7% to 67.9%.](./widths.svg)

For a like-for-like comparison, this chart uses the k-nearest neighbours rerun for all 11 geometries. The square Phoenix cell passed in **52.4%** of test cases. The threshold applies to predicted widths, not manufacturing yield.

<details>
<summary><strong>Compare the square Phoenix metrics</strong></summary>

The square Phoenix cell places a copper patch inside a square loop. In the illustrated 14 mm example, the trace is 1 mm wide and the inner patch measures 10 mm across. Varying the outer width changes both features together. The illustration shows one example from the design range.

| Question | Evidence | Interpretation |
|---|---|---|
| Does the model follow the overall dimension trend? | R² = 0.9987 | It tracks most variation across the sampled range. |
| How large is a typical width error? | Mean absolute error of 0.0731 mm | The average exceeds the project’s 0.05 mm threshold. |
| How often is the prediction within tolerance? | 52.4% of test predictions | Nearly half require closer review under that criterion. |

These figures come from the square Phoenix rerun in Table 5.6. The width check uses held-out numerical examples. The phase-error comparison in the next figure uses the separate 400-cell array study. Neither quantity measures the yield of a fabricated board.

</details>

## Why the beam can still point in the right direction

![Square Phoenix geometry, 52.4 percent within the width tolerance and phase error for two methods.](./phoenix.svg)

The peak angle stayed at 20°, but the side lobes rose by **3.8 dB**. A single beam-direction check would have missed that change.

<details>
<summary><strong>See the full array comparison and phase-error analysis</strong></summary>

#### Did the beam reach 20°?

At 3.5 GHz, all 400 predicted widths fell within the allowed design range. The peak landed at the intended angle, but the side lobes rose.

| Array-factor metric | Ideal phases | Predicted geometry |
|---|---:|---:|
| Main beam direction | 20.0° | 20.0° |
| Peak relative to ideal | 0 dB | −1.01 dB |
| Half-power beamwidth | 17.5° | 17.5° |
| Highest side lobe | −19.6 dB | −15.8 dB |

### Why a good width prediction can still miss the phase

Near resonance, a tiny width change can move the phase sharply. The predicted widths produced a **20.8° mean absolute phase error**. Searching the same forward model in finer 0.01 mm steps reduced that error to **1.6°**. That comparison pointed to a way to improve training coverage, sampling at equal phase intervals where the response changes fastest.

</details>

<details>
<summary><strong>Review model limitations and sources</strong></summary>

#### What remains to be tested

These are numerical results from the team's analytical model. The forward check uses the same physics as the training data. It cannot independently verify resonance positions, losses or coupling between neighbouring cells. Next steps are full-wave calibration, PCB fabrication and antenna measurements in an anechoic chamber.

*Source · Team project report, Chapter 5, Tables 5.2, 5.6, 5.9 and 5.10, and Chapter 6. The phase illustration uses Equation 3.26. This public overview omits the full report, presentation and implementation.*

</details>

[Portfolio](https://github.com/manikanta-nitw)  /  [Radar design](https://github.com/manikanta-nitw/manikanta-nitw/tree/main/Counter-UAS-Radar)  ·  [CMOS mixer](https://github.com/manikanta-nitw/manikanta-nitw/tree/main/RFIC)  ·  [Antenna array](https://github.com/manikanta-nitw/manikanta-nitw/tree/main/Antenna-Array)  ·  **PRISM**
