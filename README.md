![Manikanta Mommileti · NIT Warangal · Electronics and Communication Engineering · A conceptual detail of the PRISM reflectarray](https://raw.githubusercontent.com/manikanta-nitw/manikanta-nitw/main/portfolio/array-detail.svg)

[**Project directory**](#project-directory) &nbsp; / &nbsp; [AI and software](#ai-and-software) &nbsp; / &nbsp; [RF and electronics](#rf-and-electronics) &nbsp; / &nbsp; [Experience](#experience)

I build software for AI evaluation and design radio-frequency circuits. A question I keep coming back to is **what does the test actually prove?** Here are three examples from my work.

## AI and software

### [NOVA · What happens between a prompt and a reply?](https://github.com/manikanta-nitw/NOVA-AI-Firewall)

[![Recorded NOVA dashboard with 776 cumulative requests, including 553 rewrites and five redactions](https://raw.githubusercontent.com/manikanta-nitw/NOVA-AI-Firewall/main/evidence/dashboard.jpg)](https://github.com/manikanta-nitw/NOVA-AI-Firewall#inside-the-recorded-demo)

My teammate and I built a FastAPI gateway that screens prompts and checks the model’s reply for sensitive text. The dashboard above shows **776 requests across sessions**. We evaluated a separate set of 63 prompts and counted rewrites separately from hard blocks in the interface.

[Source code](https://github.com/manikanta-nitw/NOVA-AI-Firewall/blob/main/main.py) · [Demo frames](https://github.com/manikanta-nitw/NOVA-AI-Firewall#inside-the-recorded-demo) · [Offline demo](https://github.com/manikanta-nitw/NOVA-AI-Firewall/blob/main/demo.html) · [Evaluation limits](https://github.com/manikanta-nitw/NOVA-AI-Firewall#review-the-results)

### [Fashion search · Which garment is red?](https://github.com/manikanta-nitw/fashion-retrieval)

A red tie with a white shirt and a white tie with a red shirt use exactly the same words. I added a second ranking step to check which colours belong to which garments. In one development example, the target image moved **from fifth to first**.

<details><summary><strong>Compare the two rows of image results</strong></summary>

![FashionCLIP baseline above the reranked results for a red tie and white shirt](https://raw.githubusercontent.com/manikanta-nitw/fashion-retrieval/main/results/query_5.png)

The first row shows the baseline. The second uses colour and garment pairs to rerank the FAISS candidates. [See all five test queries](https://github.com/manikanta-nitw/fashion-retrieval#results).

</details>

## RF and electronics

### [PRISM · Can a beam point in the right direction when some cell widths are wrong?](https://github.com/manikanta-nitw/PRISM-5G-Reflectarray)

Our team modelled a **20 × 20 reflectarray**. The simulated beam peaked at 20°, even though nearly half of the square Phoenix predictions missed the width tolerance. That’s why we evaluated the array and its individual cells separately.

<table>
<tr>
<td width="50%" valign="top"><a href="https://github.com/manikanta-nitw/PRISM-5G-Reflectarray"><img src="https://raw.githubusercontent.com/manikanta-nitw/PRISM-5G-Reflectarray/main/wavefront.svg" width="100%" alt="PRISM · Reflectarray modelling"/><br/><strong>PRISM · Reflectarray modelling</strong></a><br/>Our three-person team modelled 400 cells. The beam peaked at 20° even when individual width predictions missed tolerance.</td>
<td width="50%" valign="top"><a href="https://github.com/manikanta-nitw/RFIC-CMOS-Mixer"><img src="https://raw.githubusercontent.com/manikanta-nitw/RFIC-CMOS-Mixer/main/silicon.svg" width="100%" alt="180 nm CMOS mixer · Circuit simulation"/><br/><strong>180 nm CMOS mixer · Circuit simulation</strong></a><br/>I simulated a Gilbert mixer in Cadence Virtuoso and checked the 200 MHz difference frequency.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://github.com/manikanta-nitw/Microstrip-Antenna-Array"><img src="https://raw.githubusercontent.com/manikanta-nitw/Microstrip-Antenna-Array/main/interference.svg" width="100%" alt="20-element array · MATLAB and HFSS"/><br/><strong>20-element array · MATLAB and HFSS</strong></a><br/>Our two-person team studied 19 gaps between 20 patches. Adjusting the spacing improved simulated sidelobe suppression by 0.25 dB.</td>
<td width="50%" valign="top"><a href="https://github.com/manikanta-nitw/SDR-Passive-Radar"><img src="https://raw.githubusercontent.com/manikanta-nitw/SDR-Passive-Radar/main/coast.svg" width="100%" alt="Passive radar · System design"/><br/><strong>Passive radar · System design</strong></a><br/>I designed an SDR study around a question of identity. Can a reflection and a transmission from the same direction be attributed to one source? Design only, with no field trials.</td>
</tr>
</table>

*The four cover illustrations are concept art. Each project page separates design assumptions from calculated or simulated results.*

## Project directory

| Area | Projects |
|---|---|
| AI security and review | [NOVA](https://github.com/manikanta-nitw/NOVA-AI-Firewall) · [EvalDesk](https://github.com/manikanta-nitw/evaldesk-llm-evaluation) · [ByteVox document retrieval](https://github.com/manikanta-nitw/bytevox-assignment) |
| Machine learning | [Fashion search](https://github.com/manikanta-nitw/fashion-retrieval) · [Heart and sleep analysis](https://github.com/manikanta-nitw/Predictive-Analysis-of-Heart-Disease-and-Sleep-Irregularities) · [CardioTrace](https://github.com/manikanta-nitw/Heart-Disease-Risk-Prediction-using-ML) |
| Backend and agents | [Booking API](https://github.com/manikanta-nitw/booking-platform-api) · [Voice scheduling](https://github.com/manikanta-nitw/quensultingai-voice-agent) · [CommerceOS routing simulation](https://github.com/manikanta-nitw/commerce-os-agent) |
| Interfaces and data | [Andhra storefronts](https://github.com/manikanta-nitw/Ecommerce-websites) · [Message delivery](https://github.com/manikanta-nitw/signal-clone) · [Signal Elite](https://github.com/manikanta-nitw/signal-clone-elite) · [Commodity Pulse](https://github.com/manikanta-nitw/commodity-pulse-ai) |
| Embedded systems | [Solar ESP32 field station](https://github.com/manikanta-nitw/olar-Powered-IoT-Environmental-Monitoring-and-Data-Logging-System-Using-ESP32) · [Piezoelectric detector](https://github.com/manikanta-nitw/seismic-detector) · [Arduino touchless lid](https://github.com/manikanta-nitw/automatic-dustbin-opener) |
| RF engineering | [PRISM](https://github.com/manikanta-nitw/PRISM-5G-Reflectarray) · [CMOS mixer](https://github.com/manikanta-nitw/RFIC-CMOS-Mixer) · [Antenna array](https://github.com/manikanta-nitw/Microstrip-Antenna-Array) · [Passive radar](https://github.com/manikanta-nitw/SDR-Passive-Radar) |

## Experience

**Mercor · Telugu safety and RLHF annotation** &nbsp; Sep–Nov 2026  
I reviewed Telugu conversations and wrote English rationales explaining how cultural context and phrasing influenced response rankings.

**NIT Warangal · Cybersecurity and machine learning internships** &nbsp; May–Jun 2026  
My teammate and I worked on NOVA and ECG classification in parallel. For ECG classification, we prepared images with OpenCV and used a confusion matrix to examine errors across eight classes in a TensorFlow CNN.
