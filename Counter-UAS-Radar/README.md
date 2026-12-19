> **[Open the standalone SDR-Passive-Radar repository](https://github.com/manikanta-nitw/SDR-Passive-Radar)** for the current project. This copy keeps earlier portfolio links working.

![Coastal listening station, broadcast tower and aircraft in a sunset illustration](./coast.svg)

*AI-generated concept art · Design only · No field trials*

# Passive radar & RF direction finding

A reflection and a radio transmission can arrive from the same direction and still have different sources. I designed a two-path software-defined radio (SDR) study around that ambiguity.

## What each receiver can tell us

![Passive radar compares reference and reflected signals for delay and Doppler. RF direction finding estimates a bearing from phase differences.](./paths.svg)

One path looks for a reflection. The other estimates a transmitter’s direction. Neither establishes identity.

<details>
<summary><strong>Read the system design and scope</strong></summary>

#### What I completed

I designed the two sensing paths, compared hardware options, documented five failure modes and wrote an evaluation plan. Hardware assembly, signal capture, field trials and interference testing remain proposed work. Both illustrations are conceptual.

#### Two ways to observe the same area

**Passive bistatic radar** uses an existing broadcast as a reference. A delayed or frequency-shifted copy in the surveillance channel can suggest a moving reflector. A candidate return still needs independent evidence before it can be classified.

**RF direction finding** uses differences between antenna signals to estimate the direction of a transmission. One bearing cannot establish a unique position or confirm which device sent the signal.

</details>

## The bird and the camera

![Hypothetical case review separating two observations from a claim of identity.](./review.svg)

Suppose a bird crosses the scene while someone operates a wireless camera nearby. Both observations could be genuine. Joining them into one track would be the mistake.

<details>
<summary><strong>Compare the possible explanations</strong></summary>

![One reflection and one bearing can have several explanations. Identity remains unresolved.](./evidence.svg)

| A statement in a draft report | What the evidence actually supports |
|---|---|
| “The receiver located the transmitter.” | A bearing describes a direction. The distance along that direction remains unknown. |
| “The aircraft disappeared.” | The receiver stopped reporting a return. The cause remains uncertain. |
| “Two peaks indicate two aircraft.” | The display contains two peaks. Reflections can create more than one peak from a single source. |

The distinction matters for technical review. A statement can accurately describe a display and still overstate what happened in the scene.

</details>

<details>
<summary><strong>Explore five failure modes and the proposed evaluation</strong></summary>

#### Five ways the evidence can mislead

| Failure mode | What a reviewer might see | Why it matters |
|---|---|---|
| Receiver clipping | Flattened waveform peaks | A strong signal can hide a weaker return. |
| Channel phase drift | A bearing that shifts over time | Apparent motion may originate in the receiver. |
| Multipath | Several peaks from one source | Reflections can inflate the apparent number of objects. |
| Detection threshold masking | A weak return disappears near a stronger one | A missed detection can look like an empty scene. |
| Loss of micro-Doppler detail | A return without clear periodic features | The evidence may be insufficient to distinguish a bird from a drone. |

#### Proposed evaluation

The first evaluation would use labelled recordings and simulated interference offline. I would compare the same scenes before and after interference, track the fraction of known events detected and count false alarms in background-only intervals. I would review ambiguous cases separately, including scenes where the two sensing paths disagree.

</details>

<details>
<summary><strong>How I would document a disputed observation</strong></summary>

A useful review record would preserve the original observation, the interpretation being tested, plausible alternatives and the independent evidence available to the reviewer. A scene with no reliable reference label would remain unresolved.

For example, if the radio bearing changed while the reflected signal remained stable, I would record the disagreement without assuming either sensor was correct. A test summary would report how many cases remained ambiguous so that excluding them could not quietly inflate the apparent success rate.

</details>

<details>
<summary><strong>Limits of the design</strong></summary>

### Why a passive design still needs validation

The proposed receiver uses an external signal source. Its performance therefore depends on what that source illuminates and what reaches the antennas. Passive operation alone establishes neither the quality of the observations nor the electromagnetic signature of the complete electronics.

**Evidence boundary** · This study makes no measured claims about detection range, classification accuracy, location accuracy or interference resilience.

</details>

[Portfolio](https://github.com/manikanta-nitw)  /  **Radar design**  ·  [CMOS mixer](https://github.com/manikanta-nitw/manikanta-nitw/tree/main/RFIC)  ·  [Antenna array](https://github.com/manikanta-nitw/manikanta-nitw/tree/main/Antenna-Array)  ·  [PRISM](https://github.com/manikanta-nitw/manikanta-nitw/tree/main/PRISM)
