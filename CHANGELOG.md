# Interactive HTML Learning Resources for Power Electronics

## Changes from 1.0.1 to 1.1

Alejandro Gómez Yepes · Universidade de Vigo

Version **1.1** adds three voltage-source inverter labs and 63 self-assessment questions. The eight rectifier labs now share load and device controls so that students can compare circuits under matching conditions.

The table compares [version 1.0.1 on Zenodo](https://zenodo.org/records/23284179), published on 10 October 2026, with version 1.1.

| Collection | 1.0.1 | 1.1 |
| --- | ---: | ---: |
| Interactive laboratories | 13 | 16 |
| Dedicated inverter laboratories | 0 | 3 |
| Active self-assessment questions | 194 | 257 |
| Labs that can save student work locally | 12 | 16 |
| Files in the course ZIP | 27 | 31 |

### New inverter labs

- **14 · Single-phase half bridge.** Compare square-wave operation with sinusoidal pulse-width modulation (PWM) on a split DC supply. Follow the current through switches and antiparallel diodes. **15 questions.**
- **15 · Single-phase full bridge.** Compare square waves, phase shifts, multiple equal-width pulses and bipolar or unipolar sinusoidal PWM. Examine how current flows at zero output voltage. **20 questions.**
- **16 · Three-phase inverter.** Compare 180° and 120° six-step operation, sinusoidal PWM, third-harmonic injection and carrier-based space-vector PWM. Switch from the default floating star to delta and compare line and branch currents. **28 questions.**

All three labs offer resistive (R) and series resistive–inductive (RL) loads at every level. From **Intermediate**, students can add turn-on dead time and see when it suppresses a pulse. The slider range adapts to the switching pattern and frequency without changing the selected delay.

### Rectifiers and circuit calculations

- **Loads.** All eight rectifiers offer R and RL at **Essentials**. From **Intermediate**, students can add a series DC source (RE or RLE) or study a capacitor filter (R‖C). Examples, questions and guided activities follow the same progression. All eight already supported E in 1.0.1. Each retains its own limits.
- **Freewheeling.** The optional diode across a series load was available in Labs 06 and 10. All eight rectifiers now offer it. Selecting R‖C disconnects it. Returning to a series load restores the selection.
- **Forward drops.** Labs 09–13 join 06–08 in offering an explicit switch between ideal devices and constant forward drops. Previously, users set the drop to zero in 09–13. Turning the switch off now preserves the entered value.
- **Conduction.** In Lab 07 the diode can conduct near a source zero crossing with forward drops enabled. Lab 08 explains why the optional diode stays blocked. In Lab 09 it normally stays blocked, but it can conduct if the load current is positive and the highest and lowest phase voltages differ by less than one diode drop.
- **Switching events.** When a firing instant coincides with the boundary between periods, the corrected left-hand sample gives the state immediately before firing.

### Learning and navigation

- The index groups fundamentals, rectifiers and inverters. Returning from a lab brings its card back into view. Every lab offers **Go to section**. Shorter prompts in English, Spanish and Galician connect predictions to measurements.
- Labs 01–05 clarify device thresholds, gate signals, mean and RMS values, Fourier components and three-phase timing. Revised plots and equations keep labels, units and symbols together on small screens.
- In Labs 06–16 the angle control sits below the circuit. Colour and line weight highlight the conducting path. Trace selectors sit with their plots. Phones can show a brief results preview while a slider moves.
- In the converter labs, **Model and assumptions** and **What to notice now** start open at Essentials and folded at higher levels. Self-assessment starts folded at each level. Returning to a level restores these panel choices during the visit.
- Labs 01–13 still have 194 active questions. Review links lead back to relevant lessons. Lab 09 distinguishes phase-current distortion from diode-current distortion. The RE questions in 10 and 11 first appear at Intermediate.
- Lab 11 replaces an ambiguous capacitor question. Previous attempts remain in the work history and do not affect the current score. Lab 13 corrects the explanation of the 47.75 V alternative.
- In the Fourier and converter labs, feedback distinguishes the first unaided answer, subsequent attempts and solutions viewed before answering.

### Saved work, exports and compatibility

Lab 03 now saves work locally when browser storage is available. Labs 01–02 restore pending choices without counting them as attempts. The labs report save and erase failures. If a saved record can only be read in part, the text export preserves the original record for recovery.

**Export open work before moving or replacing files**, especially in Lab 03 of version 1.0.1. Browser storage depends on the profile and file location. Online and offline copies do not synchronise.

The **Export** menu distinguishes work and answers (TXT) from numerical data (CSV). Rectifier CSV files include additional settings and freewheeling data where applicable. Inverter CSV files include switching events and harmonics. Match columns by name. Printed plots retain keys for the selected traces.

The screen and print footers identify the collection version. Each export also identifies the specific HTML file that produced it. Existing work keys stay independent of these version labels.

The ZIP retains the 27 filenames from 1.0.1 and adds the three inverter files and the [authoring requirements](Common_Power_Electronics_HTML_Requirements.md). The [manifest](MANIFEST.json) lists all 31 files and gives checksums for the 29 payload files. [SHA256SUMS.txt](SHA256SUMS.txt) also covers the manifest. The [licence scopes](LICENSING.txt) remain CC BY 4.0 for original teaching content and MIT for original code.
