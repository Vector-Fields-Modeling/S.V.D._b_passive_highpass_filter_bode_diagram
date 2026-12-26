# Passive High-Pass Filter — Frequency Response (Bode Diagram)

This component computes the transfer function and generates the logarithmic magnitude frequency response for the **passive RC high-pass filter** acting as the interface between the unified sensing node and the instrumentation system (oscilloscope). It validates the attenuation profile and the exact system cutoff threshold.

## 📊 Visual Output

The script outputs a precise high-resolution frequency domain layout:
* **Phase 3 (Bode Diagram of the Equivalent Node-Instrumentation Filter):** Renders a continuous magenta transfer curve across a broad logarithmic frequency span (from \(1 \text{ Hz}\) to \(100 \text{ MHz}\)). 
* **Key Reference Anchors:** Superimposes a vertical dashed indicator marking the exact mathematical cutoff threshold (\(f_c = 28.62 \text{ kHz}\)) and a horizontal dotted line validating the characteristic \(-3 \text{ dB}\) signal attenuation drop.

## 🛠️ Technical Details & Specifications

* **Mathematical Foundations:** Evaluates the filter's transfer magnitude profile derived from the unified node capacitance (\(5.56 \text{ pF}\)) direct load boundary working against the oscilloscope internal impedance constraint (\(1 \text{ M}\Omega\)):
  \[H(j\omega) = \frac{R_{\text{load}} \cdot C_{\text{total}} \cdot \omega}{\sqrt{1 + (R_{\text{load}} \cdot C_{\text{total}} \cdot \omega)^2}}\]
* **Core Dependencies:** `numpy`, `matplotlib`.
* **Execution Paradigm:** Employs logarithmic base spacing bounds (`np.logspace`) and semilogarithmic plotting axes (`ax.semilogx`) to handle immense multi-decade frequency ranges cleanly.

## 🚀 Quick Start

1. Ensure you have the dependencies installed:
   ```bash
   pip install numpy matplotlib
   ```
2. Run the computational script:
   ```bash
   python passive_highpass_filter_bode_diagram.py
   ```

## ⚖️ Legal Notice & Institutional Disclaimer

### Copyright & Intellectual Property
**Second Edition: Expanded and Revised**
© 2026, Javier Hidalgo Fernández. All rights reserved.
**ISBN:** 979-81-5319-284-0 
**D.L.:** CO 2406-2026

Without the written authorization of the copyright holder, the reproduction of this work, in whole or in part, is strictly prohibited. This explicitly includes the extraction, isolation, translation, or reuse for commercial purposes of the all-original Python source code scripts, and technical illustrations.

### Institutional Disclaimer & Academic Independence Statement
This academic work is an independent development that builds upon the public solution to the “Week 15: Maximal gravity” problem authored by David Morin (Department of Physics, Harvard University) on December 23, 2002. The simulations and adaptations to the electric field presented herein were designed, coded, and executed independently using Python, without the intervention of the original author.  This publication is an independent academic endeavor and is not affiliated with, sponsored by, or endorsed by David Morin or Harvard University.

### Digital Registry & Indexing
This volume and its associated technical supplements are officially registered in the **Safe Creative** international copyright registry under the verification tracking code: `2612208007842`. 

In strict compliance with global Open Science paradigms, the preliminary research manuscripts, source datasets, and executable computational models linked to this monograph are permanently archived and indexed for scholarly review across international scientific repositories, including **Zenodo (CERN)** and the **ResearchGate Scientific Network**.

* **Zenodo (CERN):** *https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Hidalgo%20Fern%C3%A1ndez%2C%20Javier%22&l=list&p=1&s=10&sort=bestmatch*

* **ResearchGate:**
*https://www.researchgate.net/profile/Javier-Hidalgo-Fernandez-2*

## 📄 Open-Source Code License

The computational Python source code contained in this repository is distributed openly under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0)**.

Under the explicit legal provisions of this Creative Commons framework:
* **Attribution (BY):** You must give appropriate credit, provide a link to the license, and indicate if changes were made.
* **Non-Commercial (NC):** You may not use this material or the underlying source code for commercial purposes, commercial distributions, or direct financial gain.
* **No-Derivatives (ND):** If you remix, transform, or build upon the material, you may not distribute the modified material or derivative source code.
