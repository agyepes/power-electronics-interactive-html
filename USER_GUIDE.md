# Interactive HTML Learning Resources for Power Electronics

## User guide

**Version 1.1** · Alejandro Gómez Yepes · Universidade de Vigo

Start from [index.html](index.html). All 16 labs run offline. **Export your work before leaving.**

### Open the collection

Use the supplied version 1.1 ZIP. The [published website](https://agyepes.github.io/power-electronics-interactive-html/) may show a different version.

1. Extract the entire ZIP into one folder. Keep the filenames unchanged.
2. Open [index.html](index.html) with JavaScript enabled. Choose **English**, **Español** or **Galego** and select a lab. **Quick guide** gives a short introduction in that language.
3. Change the language inside the lab if needed. A saved preference takes priority over the homepage link. A lab opened directly without a saved preference starts in English.
4. Read the assumptions. Predict what will happen, change one setting and explain what you see. Higher levels reveal more detail.
5. Try each question before revealing the solution. Use the conditions in the question, even if your sliders show other values.
6. Export your work and open the downloaded file to check your notes.

To compare two labs, open the second link in a new tab. The index link in each lab takes you back to its card.

### Find the experiment

- Use **Go to section** in any lab. In 01–02, choose a chapter from the sidebar or the compact list. In 03–05, use the direct links.
- In Lab 04, enable a nonzero third harmonic to use **Edit phase φ₃**. Return to the combined current and compare RMS values. In Lab 05, swap the probes and check polarity.
- In 06–16, the menu takes you to the experiment, waveforms or an available activity. **Model and assumptions** and **What to notice now** start open at Essentials and closed at higher levels. Select a heading to change it. Each level remembers these choices during the visit.
- In 03–05, open **Self-assessment** when ready. In 06–16, it starts closed on each level and remembers your choice when you return to that level during the same visit.
- In 06–16, use **Examples** to load a case. Loading a case changes parameters. Moving the electrical angle only inspects the current solution.

### Entering numbers

In decimal fields, enter 12.5 or 12,5 for twelve and a half. Omit thousands separators. Check the value when you leave the field.

In Lab 04, lowering the component limit can reduce existing amplitudes. Check the confirmation before accepting.

### On a phone

- **Change a value.** In Labs 06–16, try a circuit parameter slider. If the results are off screen, two readings can appear briefly.
- **Read a circuit.** Scroll within a wide diagram to see individual labels. Where available, **Fit diagram** shows the whole circuit.
- **Choose curves.** Look below a waveform for its trace checkboxes, where available. In Lab 16, each current checkbox also controls its fundamental when shown.
- **Follow conduction.** Drag **Electrical angle** under the circuit, type an angle or select **Animate**. Watch the highlighted path change. Tapping or dragging on a plot moves the same cursor. Turn off **Fit diagram** to zoom in.

### Know what is saved

All 16 labs can save work in the current browser. Check the save notice. **If a save fails, export before closing or reloading.** A browser warning may not appear.

### Choose the appropriate export

Open **Export** in the header. Use **TXT** for your reasoning and answers. Use **CSV** for numerical data. Save both if you need both. Use **Print / PDF** for diagrams and plots.

| Labs | Saved in this browser | Export your work (TXT) | Numerical data |
| --- | --- | --- | --- |
| 01–02 · Devices and protection | Notes, pending answers, first scored and latest recorded attempts | **Export my work** includes selected model summaries in 01 and model settings in 02. | 01 has no CSV. In 02, use **Export model** in any of the 14 models. |
| 03 · Mean and RMS | Notes, selected answers and attempts | **Export my work** includes settings and results. | Results in TXT only. |
| 04 · Fourier | Answers, attempts, revealed solutions and reasoning | Choose **Export self-assessment** here or in **Self-assessment**. | **Model (CSV)** uses a semicolon separator and the decimal mark of the interface language. |
| 05 · Three-phase systems | Notes, quiz history, amplitude, frequency, cursor and probes | **Export my work** includes current settings. | Use the header or **Export waveform** below the voltage table or at the end of the lab. |
| 06–13 · Rectifiers | Answers, attempts, revealed solutions and reasoning | Choose **Export self-assessment** here or in **Self-assessment**. | In 06, use **Waveforms (CSV)** and **Metrics (CSV)**. In 07–13, use **Export data**. |
| 14–16 · Inverters | Predictions, observations, explanations and self-assessment records | **Export my work** | **Export data** includes settings, metrics, harmonics, waveforms and switching events. |

To keep a particular operating point, save the numerical data or a PDF. Keep the original filename to help identify the lab and export date. The internal HTML identifier is separate from the collection version.

Moving files, using private browsing or clearing browser data can make earlier work unavailable. Offline and online copies do not synchronise. You cannot import an export to restore a session.

**Importing CSV data**

1. **Lab 04** separates fields with semicolons. Use a decimal point for English or a decimal comma for Spanish and Galician. The other CSV files use commas between fields and a decimal point.
2. Check that the preview separates the columns. Read the headers for units and definitions. Keep missing values unchanged.
3. For averages, use the full-period metrics or integrate over time. An ordinary average of rows can be misleading because switching events can add samples or repeat a time stamp.

If a calculation fails, correct the settings or retry as indicated. Printing and numerical exports may pause until results are valid. Save your notes separately where possible. Lab 03 offers **Export notes and answers (TXT)**.

### Use the rectifier configuration controls

In Labs 06–13, **Load type** selects the circuit. Each change shows periodic steady state.

- **Essentials** offers R and RL. **Intermediate** and higher levels also offer RE, RLE and R‖C. Presets follow the selected level. In Labs 11–13, the case that returns power to the AC supply is in **Advanced**.
- **Returning to Essentials** changes RE and R‖C to R, and RLE to RL. Values are kept. Reselect the full load at a higher level.
- **Reset** starts with R. The defaults are 10 Ω, 100 mH, 40 V for E and 2,200 µF. Exercises may set other values.
- **Forward voltage drops** are optional from **Intermediate**. If enabled, they stay visible in Essentials. Switch them off for ideal devices. The value is kept. A bridge path has two drops and a half-wave path has one.
- **DC source E.** Check the polarity in RE and RLE. Labs 06–08 and 10 use E ≥ 0. Labs 09 and 11–13 also allow negative E.
- **Zero settings.** RLE behaves like RE if L = 0, like RL if E = 0 and like R if both are zero.

With all paths blocked, a series load has zero current and its voltage equals E (zero for R or RL). To check for energy return to the AC supply, look for negative mean input power. Negative E alone is insufficient.

**R‖C** puts a capacitor branch across R and disconnects E and the freewheeling diode. Returning to a series load restores the diode selection.

Compare capacitor-branch resistance first. Labs 06–08 use 0 Ω. Lab 09 offers both models. Labs 10–13 require a positive resistance and start at 0.1 Ω.

In Labs 07 and 08, an invalid entry leaves the last result visible. Leaving the field restores the valid value. In 09–13, correct the highlighted entry before using or exporting results.

**Try the freewheeling diode.** Its anode connects to − and its cathode to +. When it conducts alone, source currents are zero and the output voltage equals minus its forward drop.

In 08 and 09, select RL, keep the default voltages and connect the diode. Can load current remain continuous while the freewheeling current stays at zero?

- **08, half-wave.** The highest phase voltage is at least half the phase peak. Both paths have the same diode drop. The freewheeling diode never conducts.
- **09, full-wave.** With ideal diodes it never conducts. With forward drops enabled, the bridge has two drops and the freewheeling path one. Freewheeling requires positive load current and a difference between the highest and lowest phase voltages below one diode drop.

Compare with 07 near a source zero crossing using RL and nonzero drops.

The CSV files in 08 and 09 include the diode setting, current and related metrics. Match columns by name across versions.

### Read the rectifier data

CSV columns use a decimal point. If a ratio is unavailable, the field may be blank or contain `undefined`. Neither represents zero. With R‖C, `load_current_A` in 06–07 is resistor current. In 08–13, `output_current_A` includes the capacitor current and `resistor_current_A` gives the resistor current. In 08 the CSV phases R/S/T denote U/V/W.

A repeated time can describe both sides of a switching event. Use time-weighted readings for a mean. Giving every row equal weight can distort the result.

### Use the inverter controls

Labs 14–16 have four levels, from Essentials to Advanced. Open **Equations and calculation details** inside the model for the full explanation. Technical references start open only at Essentials. Printing includes the details even when folded.

Choose **Load type** at any level. The default load is RL with R = 20 Ω and L = 40 mH. **R** sets L to zero. **RL** restores the last positive inductance, initially 40 mH. Entering zero also selects R. Examples set both the load and its values.

- **14 and 15.** Compare a half bridge and a full bridge with the same load.
- **16.** Choose 180° or 120° switching, SPWM, third-harmonic injection or carrier-based SVPWM. Select star or delta separately under **Load connection**. R and L apply to each physical branch.

**Dead time** starts at 0 µs. From **Intermediate**, use the slider, enter a value or try the 20 µs case. A nonzero delay stays editable in Essentials. Set it to 0 µs to switch it off.

The slider range adapts to the switching method and frequency. The number field accepts up to 1,000 µs. A smaller slider range leaves a valid larger delay unchanged.

Dead time delays turn-on only. A pulse disappears if the delayed start reaches or passes its scheduled end.

In 120° operation, some gates are deliberately off even at zero dead time. An antiparallel diode can still conduct. Check the current path on the diagram and plots.

**Star or delta.** Lab 16 starts and resets in floating star (Y). Select delta (Δ) and compare line and branch currents. Each change computes a new periodic solution. The lab omits the switching transient between connections.

**Reading the CSV.** All documented channels are exported, including hidden traces. Two rows at the same time can give the values just before and after a switching event.

In Labs 15 and 16, if all output terminals float at zero current with a nonzero DC link, the absolute pole and common-mode voltages are undefined. Lab 15 writes `undefined` in the affected CSV fields. Lab 16 leaves them blank. Differential voltages and currents remain defined. With a zero DC link the ideal rails coincide, so pole and common-mode voltages are zero.

### Practice at your level

Use the conditions in each question. Unless stated otherwise, assume zero forward drops and a disconnected freewheeling diode in Labs 06–13, or zero added dead time in Labs 14–16.

Open **Self-assessment** to resume. On phones, use the question selector where available. Follow a review link to revisit a lesson and return to the same question. In Lab 03, check each calculation in place.

In Lab 04 and Labs 06–16, **Questions tried** counts questions checked before viewing the solution. A retry updates the feedback and keeps the first score. Solutions viewed before a first attempt are counted separately.

In 06–16, the worksheet follows the selected level. Changing levels keeps your answers. Return to a higher level to resume a hidden question, unless you have already chosen another. The rectifier score covers the available questions. TXT exports keep work from all levels.

### Print or save a PDF

Use **Print / PDF** and choose a printer or PDF destination. Check the language, operating point, notes and questions in the preview. Some labs let you include solutions or explanations of incorrect options. Lab 03 always prints all eight questions with their solutions.

Keep a TXT export for the attempt history. The PDF captures a worksheet at the selected settings. Labs 01–02 print all chapters. Lab 05 prints all four views.

To print this guide, use the browser print command. Page breaks and colours depend on print settings.

### Recover or clear work carefully

If a lab cannot read an earlier record or the questions have changed, export the record before erasing it. Check the TXT file for recovery information.

Resetting the circuit keeps your work. Erasing work keeps your language preference. Read the confirmation before deleting notes or answers.

Use the quizzes for practice. Scores do not count as official grades. Nothing is submitted automatically. Follow the submission instructions for your course.

### Find related information

See the [collection description](COLLECTION_DESCRIPTION.md) for objectives and model limits, [LICENSING.txt](LICENSING.txt) for reuse and [CITATION.md](CITATION.md) for citations. [DOCUMENTATION.html](DOCUMENTATION.html) brings these sections together in English.
