# Interactive HTML Learning Resources for Power Electronics

## Collection description

**Version 1.1** · Alejandro Gómez Yepes · Universidade de Vigo

This collection supports university-level Power Electronics teaching through interactive explanations, calculations, plots, guided investigations and self-assessment. It is intended for students, instructors preparing demonstrations or guided activities, and independent learners with basic circuit knowledge.

### Scope of version 1.1

The **16 labs** cover semiconductors, control and protection, mean and RMS values, harmonics, balanced three-phase voltages, four diode rectifiers, four SCR rectifiers and three voltage-source inverters. The homepage and documentation are separate from the labs.

The labs offer **257 self-assessment questions**. Labs 01–13 contain 194 questions. Labs 14, 15 and 16 have 15, 20 and 28 respectively. In the converter labs, the number available depends on the selected level.

Controlled rectifiers can operate in inversion under specific conditions. Labs 14–16 study a different circuit family, voltage-source inverters. DC/DC converters are outside this collection.

### Prerequisites

Students should know Kirchhoff’s circuit laws, basic R, L and C behaviour, algebra, trigonometry and AC signals. Labs 03–05 review RMS values, harmonics and three-phase voltages. Advanced rectifier topics use differential equations and periodic steady state.

### Common learning objectives

- Identify voltage and current reference directions. Distinguish peak, RMS, mean and instantaneous values.
- Predict the conducting devices before viewing the plots.
- Relate settings to waveforms, device currents, power and harmonics. Explain when each formula applies.

Predict an outcome, change one setting, observe and explain. Record your reasoning in the lab and export it for later use. Self-assessment is for practice.

### Module inventory

| No. | Laboratory | Learning objectives |
| --- | --- | --- |
| 01 | [Power semiconductor devices](01%20-%20Power%20Semiconductor%20Devices.html) | Distinguish diode, SCR, BJT, MOSFET and IGBT behaviour. Interpret conduction and switching losses, drive requirements and thermal constraints. |
| 02 | [Control and protection in power electronics](02%20-%20Control%20and%20Protection%20in%20Power%20Electronics.html) | Explain gate drive, reference potentials, isolation, triggering, cooling, snubbers, clamps, fuses and crowbar coordination using their separate teaching models. |
| 03 | [RMS and mean value calculation](03%20-%20RMS%20and%20Mean%20Value%20Calculation%20Review.html) | Calculate and distinguish mean, mean square and RMS. Relate RMS to resistive heating and separate DC and zero-mean AC contributions. |
| 04 | [Fourier harmonic decomposition](04%20-%20Fourier%20Harmonic%20Decomposition.html) | Construct and decompose periodic currents. Interpret coefficients, phase, RMS, DC, THD, truncation and the distinction between source and output currents. |
| 05 | [Three-phase electrical system review](05%20-%20Three-Phase%20Electrical%20System%20Review.html) | Relate balanced phase and line voltages, subtraction polarity, phase sequence, RMS/peak values and three-pulse/six-pulse voltage envelopes. |
| 06 | [Single-phase half-wave diode rectifier](06%20-%20Uncontrolled%20Rectifiers%20-%20Single-Phase%20Half-Wave.html) | Explain single-device conduction, inductive current continuity, freewheeling, an opposing DC source, capacitor filtering and source-current distortion. |
| 07 | [Single-phase full-wave diode bridge](07%20-%20Uncontrolled%20Rectifiers%20-%20Single-Phase%20Full-Wave.html) | Follow the conducting diode pair, output polarity, load-current continuity, capacitor charging and the difference between source and output current. |
| 08 | [Three-phase half-wave diode rectifier](08%20-%20Uncontrolled%20Rectifiers%20-%20Three-Phase%20Half-Wave.html) | Follow the conducting phase and the neutral return. Explain three-pulse output, load branches, phase currents and harmonics. |
| 09 | [Three-phase full-wave diode bridge](09%20-%20Uncontrolled%20Rectifiers%20-%20Three-Phase%20Full-Wave.html) | Follow the conducting diode pair and six-pulse output; distinguish phase, line, device, resistor and complete output quantities. |
| 10 | [Single-phase half-wave SCR rectifier](10%20-%20Controlled%20Rectifiers%20-%20Single-Phase%20Half-Wave.html) | Relate firing delay and gate-window duration to conduction, freewheeling, load current and power. |
| 11 | [Single-phase fully controlled SCR bridge](11%20-%20Controlled%20Rectifiers%20-%20Single-Phase%20Full-Wave.html) | Explain paired SCR triggering, discontinuous/continuous current and rectifying or inverting operation under the stated load conditions. |
| 12 | [Three-phase half-wave SCR rectifier](12%20-%20Controlled%20Rectifiers%20-%20Three-Phase%20Half-Wave.html) | Relate firing delay from natural commutation to three-pulse operation, which phase conducts, load behaviour and signed power. |
| 13 | [Three-phase fully controlled SCR bridge](13%20-%20Controlled%20Rectifiers%20-%20Three-Phase%20Full-Wave.html) | Explain six-pulse pair commutation, gate timing, load behaviour, harmonics and rectifying or inverting operation under the stated conditions. |
| 14 | [Single-phase half-bridge inverter](14%20-%20Inverters%20-%20Single-Phase%20Half-Bridge.html) | Relate the split DC bus to output voltage. Compare square-wave operation with sinusoidal PWM (SPWM). Follow switch and diode conduction, current continuity and turn-on dead-time effects. |
| 15 | [Single-phase full-bridge inverter](15%20-%20Inverters%20-%20Single-Phase%20Full-Bridge.html) | Relate pole voltages to load voltage. Compare square-wave switching, phase shift, equal-width pulses and bipolar or unipolar SPWM. Follow zero states, source current and dead-time effects. |
| 16 | [Three-phase inverter](16%20-%20Inverters%20-%20Three-Phase.html) | Compare 180°, 120° and PWM modes. Distinguish pole, line and branch voltages and line and branch currents in balanced star and delta loads. Explain diode paths and turn-on dead time. |

### Model assumptions and limitations

The on-page definitions and assumptions govern each model. Use the offered parameter ranges and the actual active load configuration. The following overview identifies the main limits needed when interpreting or comparing results.

| Modules | Important modelling limits |
| --- | --- |
| 01 | Device characteristics, losses, recovery, gate charge, SCR/GTO behaviour and IGBT tail current use simplified models. The steady thermal network omits temperature feedback and thermal dynamics. Check actual device ratings and safe operating areas separately. |
| 02 | RC gate models omit the Miller effect. Flux and fault curves cannot predict saturation or fuse operation. Thermal networks assume steady state. Drive, isolation, triggering, snubber, clamp and protection examples illustrate principles only. |
| 03 | The model prescribes ideal periodic current waveforms. Mean and RMS values use analytical expressions. Sampling serves only to draw plots. Heating examples use a constant 2 Ω resistor. Meter bandwidth, transients, switching loss and temperature dependence are outside the model. |
| 04 | Metrics describe the active **finite** Fourier reconstruction. Changing the maximum order, order filter or enabled components changes the analysed waveform. The optional ideal reference and its complete-waveform metrics are separate. The ideal rectifier source-current presets assume sinusoidal sources, ideal diodes and a pure resistive load. |
| 05 | Ideal balanced sinusoidal voltages with a fixed U–V–W sequence, equal phase peaks and an ideal neutral reference. The model constructs voltage differences and envelopes. It omits load and neutral currents, power and semiconductor states. The √3 and 30° relations require the stated balance, waveform and voltage ordering. |
| 06–16 | Optional forward drops in the rectifiers and turn-on delays in the inverters start at Intermediate. Both are off by default. Active settings remain accessible in Essentials. |
| 06–13 | Periodic steady state with sinusoidal sources and balanced phases for three-phase circuits. No startup, source impedance, finite commutation overlap, recovery, leakage, switching loss or thermal effects. Ideal charging peaks cannot establish device ratings. |
| 06–13, series loads | Choose ideal devices or constant forward drops. The allowed range of E depends on the circuit. The optional freewheeling diode stays off in 08. In 09 conduction requires positive load current and a spread between the highest and lowest phase voltages below one forward drop. This excludes the ideal case. |
| 06–13, R‖C | The capacitor filter excludes E and the freewheeling diode. Returning to a series load restores the diode selection. |
| 10–13 | SCRs have adequate gate drive, zero latching and holding thresholds and zero recovery time. The firing-angle cosine rule requires continuous series current and the other stated assumptions. An angle above 90° alone cannot establish inversion. |
| 14 | Ideal balanced split DC bus, passive R/RL load, square wave/SPWM and optional imposed turn-on delay. The periodic steady-state model omits DC-link capacitor dynamics, opposing EMF, parasitic elements, switching loss and startup transients. |
| 15 | Ideal DC source, four switches with antiparallel diodes, passive R/RL load and the five documented modulation modes. Includes optional equal turn-on delays, pulse suppression and current extinction. Omits opposing EMF, DC-link dynamics, semiconductor loss and startup transients. |
| 16 | Ideal two-level three-phase inverter with balanced R/RL branches in floating star or delta. Five modulation modes and optional equal turn-on dead time. No external neutral, imbalance, EMF, magnetic coupling, independent delta circulating-current state, driver spread, switching losses or dead-time compensation. R and L apply per physical branch. Switching connections recomputes periodic steady state without a reconnection transient. |

In the rectifiers, Essentials offers R and RL. Intermediate and higher levels add RE, RLE and R‖C. Labs 06–08 and 10 accept nonnegative E. Labs 09 and 11–13 also accept negative E.

For capacitor filters, Labs 06–08 use an ideal capacitor. Lab 09 offers a choice. The SCR labs include a specified charging resistance in the capacitor branch. It is separate from the AC source.

Before comparing circuits, match the filter, load, voltage convention, device drops and periodic operating point.

For the three-phase rectifiers, enter the phase-to-neutral peak. The half-wave circuit uses a neutral return. The bridge uses three line conductors. In a single-phase bridge, enter the peak across the entire source.

Labs 09 and 13 initially show all six directed line voltages under **Source and output voltages**. A separate control shows phase voltages. Trace visibility leaves the calculation unchanged.

With a capacitor, distinguish resistor current from total output current. Check the denominator used for distortion, power factor and efficiency. An undefined ratio differs from zero.

Where a lab offers different periodic states, follow the conditions for each. Selecting a state skips the full startup transient.

These models support circuit reasoning within their disclosed assumptions. Real hardware also requires appropriate datasheets, parasitic and thermal behaviour, ratings, layout, insulation and experimental validation.

### Languages and delivery

The laboratory interfaces are available in English, Spanish and Galician. The official collection title remains in English. The documentation is written in English. Each laboratory is a self-contained HTML and runs offline with JavaScript enabled. External reference links are optional.

Open [index.html](index.html) and consult the [user guide](USER_GUIDE.md) for export options. All 16 labs can save notes and assessments locally. If saving fails, export before leaving. Online and offline copies do not synchronise.

### Verification scope

Checks of the teaching models cover selected operating points, switching events, numerical limits and physical consistency. Interface checks cover exercises, diagrams, saved work, assessments, export, print and responsive layouts. Development checks included Chromium, Firefox and WebKit on Linux. Checks on the release package used Chromium with desktop and simulated phone layouts.

Emulation cannot establish usability on every physical handset. The checks do not cover the Safari application, screen-reader speech or native printer dialogs. Numerical results apply within the assumptions of each teaching model.

### Authorship and reuse

Alejandro Gómez Yepes is the named author, affiliated with Universidade de Vigo. He used ChatGPT (OpenAI) and Claude (Anthropic) as AI tools to help generate and refine the HTML resources. The acknowledgement does not imply personal assistance, collaboration or endorsement by those companies.

Original educational content, diagrams, explanatory documentation and collection metadata use CC BY 4.0. Original implementation code uses MIT. The licences cover the respective components within the rights held by the author. Student-authored work and third-party material have their own rights. See [LICENSING.txt](LICENSING.txt), [LICENSE-CONTENT.txt](LICENSE-CONTENT.txt), [LICENSE-CODE.txt](LICENSE-CODE.txt) and [THIRD_PARTY_NOTICES.txt](THIRD_PARTY_NOTICES.txt).

See [CITATION.md](CITATION.md) for citation guidance and [CHANGELOG.md](CHANGELOG.md) for the comparison with 1.0.1. [MANIFEST.json](MANIFEST.json) and [SHA256SUMS.txt](SHA256SUMS.txt) identify the exact files in version 1.1.
