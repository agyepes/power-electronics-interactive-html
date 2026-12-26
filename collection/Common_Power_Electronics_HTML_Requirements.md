# Common Power Electronics HTML Requirements

**Requirements revision:** 2026-12-26  
**Internal requirements identifier:** `PE-REQ-20261226-COLLECTION-1.1`  
**Reference collection** EPyRA 1.1 · 16 laboratories · English, Spanish and Galician

Use this guide when creating or revising an interactive Power Electronics teaching laboratory. Apply the common rules and the requirements for the relevant circuit or topic. An explicit instruction from the user takes precedence over a requirement in this guide.

Use the guide identifier and checksum recorded with the actual laboratory under Section 30.1. This edition accompanies the 1.1 collection.

## Find the applicable requirements

| Task | Start here |
|---|---|
| Plan a lesson, localize the interface or adapt a phone layout | [Course navigation](#51-navigation-and-action-order), Sections 1–10 and 35 |
| Decide what opens, stays visible or follows the learner across levels | [Opening states](#112-opening-states), [changes during a visit](#113-changes-during-a-visit) and Section 12 |
| Check a circuit, a load, a control or its assumptions | [Rectifiers](#142-rectifier-loads-freewheeling-and-forward-drops), [inverters](#143-inverter-controls-and-physical-models), Sections 15–22 |
| Place a question, report progress or return from a lesson | [Quiz availability](#235-quiz-availability-by-level), [assessment and review](#236-assessment-and-review), Sections 23–24 |
| Check saving, exports, print or reset | Sections 2–3, 7.2–7.3 and 24–28 |
| Prepare a release or verify a revision | Sections 29–36, especially the [cross-laboratory checks](#324-cross-laboratory-checks) |

### How to use the reference collection

- Preserve the teaching purpose and validated differences between topics. All laboratories require a working self-assessment. The course index and documentation have separate roles.
- Treat named controls, circuit defaults and question counts as the baseline for the specified labs. A new topic needs appropriate controls and questions of its own. Preserve stable identities when extending a lab.
- Keep the main experiment visible. Put the prediction, control and result close together. Make calculations, references and detailed explanations easy to reach without making them compulsory reading.
- Verify changes against the immediate source. If an earlier result is physically wrong, correct it and establish the expected result independently. Document the reason for the difference and preserve student records.

The numbers 01–16 below identify files in the collection. They do not prescribe syllabus labels for the teaching text.

---

## Scope: educational interactive HTML only

This requirements file is **only** for educational interactive HTML resources in the Power Electronics course suite. It governs creation, revision, verification, printing, export, accessibility, translation, and packaging of those HTML resources.

Do **not** treat it as a general Power Electronics style guide or as default instructions for presentations/slides, PDFs, word-processing documents, spreadsheets, images, emails, reports, plain-text teaching notes, static figures, ordinary web pages, or software/code tasks that are not the creation or revision of an educational interactive HTML. The fact that another artifact concerns Power Electronics does not make this guide applicable to it.

Apply these requirements to another artifact type only when the user explicitly asks for that artifact to follow this guide. When a task mixes an educational interactive HTML with other deliverables, apply this guide to the HTML portion only unless the user explicitly extends its scope.

---

## 1. Suite consistency

Create each laboratory as part of the same interactive **Power Electronics** suite as the existing laboratories, including:

- Single-phase and three-phase half-wave and full-wave bridge rectifiers, both uncontrolled and controlled
- Fourier Harmonics
- Power Semiconductors
- Control and Protection of Power Semiconductor Devices
- Three-Phase Electrical System Review
- Mean and RMS Value Review
- Single-phase half-bridge inverter
- Single-phase full-bridge inverter
- Three-phase voltage-source inverter with balanced star/delta loads

Preserve their common visual, pedagogical, accessibility, and interaction language while choosing the layout that best suits the specific topic.

Keep familiar actions in the same relative order. Let the experiment determine the page layout. For example, a device chapter can use a model beside its explanation, while a converter needs its current path and probe together.

---

## 2. Standalone and offline operation

Declare `<meta charset="utf-8">` immediately after the opening `<head>` and before executable scripts. The entire declaration must be within the first 1024 bytes. Keep exactly one encoding declaration and save the file as UTF-8; do not rely on a web server to repair late encoding metadata. Verify the delivered bytes, including standalone delivery.

Deliver a **single self-contained HTML file** that works fully offline.

Do not depend on external runtime resources such as JavaScript libraries, CSS frameworks, web fonts, APIs, remote images, or online services.

External links may be included only as optional technical references. The laboratory itself must remain fully functional and understandable without an Internet connection.

Do not transmit user data.

Every laboratory must preserve its student-authored notes and self-assessment selections, reasoning and attempt/reveal records in laboratory-specific local browser storage when that storage is available. Save normal edits without an extra Save action and restore the same semantic records on reopening at the same supported origin. Explain the policy clearly, provide readable work exports, and provide a separate confirmed erase action. Parameter reset, language/level changes and printing must preserve work. If storage is blocked, full, inaccessible or fails to write, keep the current work in the open page, show a concise localized warning and protect at-risk work under Sections 7.2–7.3. Do not claim cross-browser, cross-origin or renamed-file migration without implementing and verifying it.

Persistent storage of the interface-language preference is **mandatory in every laboratory**. Its behavior is defined in Section 3 and its separate key survives confirmed erasure of student work. Student-work persistence is also mandatory when browser storage is available; the two kinds of stored data must remain distinguishable.

Describe the actual storage policy consistently in the footer, help, work-loss notices, and all three languages. A laboratory that stores its language preference must not claim that it uses no browser storage or stores nothing locally. Distinguish locally stored interface preferences, locally saved student work, and work kept only during the current visit. Omit data-transmission statements from learner-facing footers in all three languages. Retain the offline implementation requirements and accurate local-storage explanations. Do not promise persistence when a storage write failed, or transfer of saved work across different file origins without verification. Disclosure choices remembered only during the current visit are not permanent storage. Keep notices concise and appropriate to the features actually present.

Do not add learner-facing “(Internet connection needed)” or “No student data are transmitted” notices, or their Spanish/Galician equivalents, to screen text, accessible descriptions, printouts or human-readable export headings. Keep optional links identified as technical references and retain accurate local-storage explanations. Removing these notices does not change the offline/no-transmission implementation requirements or make external reference links available offline.

---

## 3. Three complete interface languages

Every laboratory must provide three language options:

**English | Español | Galego**

**Restore a valid saved laboratory preference first. Otherwise, honor an explicit language passed by the collection index. A direct first opening defaults to English.**

### Reading on small screens

Lead with what students should do or observe. Keep each paragraph focused on one idea. Split longer explanations at a natural step and retain the conditions for each equation. Check the first view and expanded explanations at phone width in all three languages.

### English

Use **formal U.S. English**. Prefer forms such as `behavior`, `center`, `modeled`, `analyze`, `catalog`, `normalized`, and `characterize`. Avoid unnecessary British-exclusive spellings.

### Spanish

Use **Spanish from Spain**, with technically appropriate university-level terminology.

### Galician

Use **standard, natural Galician appropriate for university-level engineering teaching**. Do not produce mechanical word-for-word translations from Spanish. Check terminology, grammar, articles and contractions, gender and number agreement, technical idiom, and natural phrasing for engineering students.

### Full translation coverage

Language switching must translate the complete application, including page title and headings, common header, navigation, buttons, controls, labels, help text, tooltips, `title` attributes, validation messages, dynamic status messages, `aria-label` text, accessible descriptions, live-region messages, plot and diagram labels, metrics, dynamically generated explanations, investigations, revealed explanations, quizzes, answer options, feedback, distractor explanations, journal placeholders, print/PDF content, human-readable exports, and relevant metadata.

Changing language must **not** modify numerical parameters, waveform state, selected options, open/closed disclosure state, quiz results, saved progress, or the student's own written text.

Student-entered text must remain literally unchanged when switching among languages.

### Persistent language preference

Every laboratory must save the user's **last explicitly selected interface language** locally and restore it automatically the next time that same laboratory is opened. Persist only one of the supported stable language codes (`en`, `es`, `gl`) for this preference. Use local browser storage such as `localStorage`, or an equivalent origin-local mechanism that remains available across normal page reloads and browser restarts. Do not transmit the preference.

The language-preference storage key must be **stable across revisions of the same laboratory** and must not contain a public version number, release identifier, build hash, timestamp, or other revision-specific token. A new HTML revision should therefore inherit the previously selected language when the browser treats it as the same storage origin. Namespace the key by stable laboratory identity so that unrelated laboratories do not overwrite one another's language choice.

Treat the saved language as an **interface preference**, not as student-authored work. Ordinary parameter reset, quiz reset, note/work erasure, or a destructive action intended only to remove student work must **not** silently clear the saved language preference. If an HTML provides an explicit action to restore all interface preferences, clearing the language may be part of that separately labeled action, after which the next opening follows the ordinary language precedence in this section.

Validate both stored preferences and index hints. Accept only en, es and gl. For blocked or invalid storage, honor a valid language hint from the index or default to English, keep language switching functional for the current session, do not expose an error trace to the learner, and do not modify numerical/model state. Do not infer a replacement language from browser locale unless the user explicitly requests that behavior.

Changing language must save the new preference without altering parameters, selected modes, disclosure state, quiz history, notes, or student-entered text. Persistence must also work after repeated changes such as EN → ES → GL → EN.

Keep a language hint local to the link that supplied it. Do not write into other labs’ preference keys when the index changes language. On return, preserve the intended language handoff and focus the originating card. Test direct entry, a saved preference that conflicts with the hint, a malformed hint, unavailable storage and repeat visits.

---

### 3.1 Localized number display and locale fallback

Use a decimal point in English and a decimal comma in Spanish and Galician consistently in learner-facing quantities: live cards, tables, axis/cursor labels, accessible value descriptions, static quiz options/stems/feedback, mathematical number tokens and printed solutions. Do not mix separators inside the same item. Preserve mathematical values, signs, precision, SI units and meaningful small quantities. Bibliographic identifiers, URLs, software identifiers and native numeric-input attributes are not localized decimal prose.

Static mathematical number tokens and shared comparison-table quantities need the same language-dependent localization as live values. Preserve a canonical decimal-point token and its exact sign/precision; render points in EN and commas in ES/GL on initial load, every language change, reopen and print. Tag the intended quantity tokens explicitly or use an equivalent scoped semantic mechanism. Do not globally replace dots in source code, English prose, bibliographic identifiers, historical banks, native numeric inputs or machine-readable exports. Include MathML `<mn>` and shared table content in the rendered acceptance checks.

Select number-formatting locales deliberately. Verify Galician support with `Intl.NumberFormat.supportedLocalesOf`; when it is unavailable, use a Spanish numeric locale rather than the browser's unrelated default. Apply the same resolved choice to decimal/scientific formatting and grouping, including formatter caches and auxiliary readouts. A list such as `['gl-ES','es-ES']` can provide equivalent fallback, but a bare unsupported `gl`/`gl-ES` is insufficient. Do not change the persistent interface language to implement a numeric fallback.

Exercise the actual rendered laboratory with Galician locale support unavailable, including numbers below one, scientific notation, negative values and any enabled grouping. Test ES and GL decimal commas and EN decimal points. Use locale-independent numbers in JSON, native input values and CSV, except for the established Lab 04 CSV format. In Lab 04, separate fields with semicolons and use a decimal point in English or a decimal comma in Spanish and Galician. Keep the question language in human-readable work exports. Exclude archived question snapshots and student-authored text from automated localization replacements.

---

### 3.2 Localize dynamic feedback before insertion

When generating or correcting dynamic status or live-region feedback, compose or translate it in the selected interface language **before** inserting the visible text. Do not rely solely on a later mutation callback to replace a temporary source-language message. Retain its canonical source or equivalent language-independent data so later language changes can translate the existing message without recalculating a copied snapshot, resetting a selected answer, or changing student work. Keep numerical formatting consistent with Section 3.1. Translation patterns and producers must agree; test complete sentences with several numerical values and repeated EN → ES → GL → EN changes.

Test both the text present synchronously after the action and the text after subsequent rendering/translation callbacks. A correct DOM result does not establish what a screen reader actually announces; label assistive-technology behavior as untested unless a named browser/screen-reader combination was exercised. For a copied-loss message, verify that both the rounded imported power and its explanation remain a snapshot after the electrical-model parameters change.

---

## 4. Institutional naming

Use exactly:

- **English:** `University of Vigo`
- **Español:** `Universidade de Vigo`
- **Galego:** `Universidade de Vigo`

Do not use `UVigo` in the normal visible course identity unless specifically requested.

Do not mention a particular degree program unless explicitly requested.

---

## 5. Common course identity and header

Use the common suite header logic:

- compact `EP` mark;
- `POWER ELECTRONICS / INTERACTIVE LAB` in English;
- `ELECTRÓNICA DE POTENCIA / LABORATORIO INTERACTIVO` in Spanish;
- the corresponding natural Galician wording in Galego;
- institution name below;
- global actions on the right where relevant;
- language selector clearly visible and styled consistently, first among the global actions where the actions share a flex row;
- a neutral, consistently sized Print / PDF action. Only the chosen language has a selected language state. Detect actual language buttons, not arbitrary elements carrying a language-state attribute. Preserve native action identities and behavior.

Below the common header, include a topic-specific hero area with a short eyebrow/category label, a concise title, and a short explanatory subtitle.

For generality, do not bind the **learner-facing content** of the laboratory to syllabus numbering. Unless explicitly requested, omit course-topic, unit, chapter, laboratory, slide, and source-page numbering from the browser title, visible title and hero, navigation labels, badges, visible metadata, dynamic learner-facing messages, accessible descriptions, print/PDF content, and human-readable export headings. The physical HTML filename may include a syllabus or ordering prefix. Local chapter ordinals, card numbers, question numbers and step numbers can help navigation within the resource. Such filename numbering must not be copied into learner-facing content merely because it appears in the filename.

### 5.1 Navigation and action order

Use the following reading and keyboard order in 01–16. Preserve the order when the controls wrap.

1. **Language**. Show English, Español and Galego by name. Expose one selected language.
2. **Laboratory index**. Use the actual relative link and return destination. Protect unsaved work under Sections 7.2–7.3.
3. **Export**. Group the existing actions by purpose. Show numerical CSV choices first where available, then a clearly named TXT choice for the work it contains. Keep local actions such as the individual model exports in 02. See Section 25.1.
4. **Print / PDF**. Leave printing independently available where valid. Give a clear reason if a pending or failed calculation prevents it.

Keep the topic title, tab title, index entry and accessible link name consistent after every language change. Preserve meaningful topology, phase count and control type. A short subtitle may pose a prediction. Avoid repeating the heading. Keep the skip link usable before the header controls.

Use the localized **Go to section** prompt in every laboratory. Label the existing route into the content. Do not add a second menu just to repeat the prompt.

| Labs | Navigation to retain |
|---|---|
| 01–02 | Chapter list on wide layouts and compact chapter selector on narrow ones. Show the current chapter and keep it reachable. |
| 03–05 | Direct section links. Keep horizontal lists locally scrollable if necessary. Bring the focused link into view without moving the entire page sideways. |
| 06–13 | Level-aware section menu. Include the experiment, results, waveform groups, applicable explanations, guided work and assessment. |
| 14–16 | Level-aware section menu with separate entries for the observation, model, eligible activities, quiz, journal and technical references. |

Build the menu from available content. A folded but available destination stays selectable. Omit inaccessible higher-level targets. Use distinct names, stable targets and a meaningful prompt that can be used again after a jump. Rebuild the choices after a language or level change.

On activation, open the destination and only the ancestors needed to reveal it. Focus a meaningful target and keep it visible below fixed controls. Repeating the same destination must work after the student folds it. Preserve the current operating point unless the action explicitly prepares a case. Navigation alone must never grade, reveal or reset anything.

Keep an end-of-page route back to the chapter in 01–02 or the experiment in 03–16. Distinguish it from the index link and the return from a quiz review.

Test Export by keyboard and touch. Give the button an accessible name and expose its expanded state. On opening, focus the first enabled action. Escape closes the list and returns focus to the button. Close on an outside click, when focus leaves the group and before printing. Let Tab and Shift+Tab move out without pulling focus back. Keep every choice in view.

### 5.2 Shared terminology

Prefer these short labels for equivalent functions. Preserve a more specific name when it distinguishes a physical quantity or scope. Keep accessible names and programmatic descriptions in the same language.

| English | Español | Galego |
|---|---|---|
| Laboratory index | Índice de laboratorios | Índice de laboratorios |
| Go to section | Ir a la sección | Ir á sección |
| Learning level | Nivel de aprendizaje | Nivel de aprendizaxe |
| Essentials · Intermediate · Extended · Advanced | Esencial · Intermedio · Ampliado · Avanzado | Esencial · Intermedio · Ampliado · Avanzado |
| Circuit parameters | Parámetros del circuito | Parámetros do circuíto |
| Load type | Tipo de carga | Tipo de carga |
| Load connection | Conexión de la carga | Conexión da carga |
| Electrical angle θ | Ángulo eléctrico θ | Ángulo eléctrico θ |
| Firing angle α | Ángulo de disparo α | Ángulo de disparo α |
| Animate · Pause | Animar · Pausar | Animar · Pausar |
| Main results | Resultados principales | Resultados principais |
| Waveforms | Formas de onda | Formas de onda |
| What to notice now | Qué observar ahora | Que observar agora |
| Model and assumptions | Modelo e hipótesis | Modelo e hipóteses |
| Equations and calculation details | Ecuaciones y detalles del cálculo | Ecuacións e detalles do cálculo |
| Exploration limits | Límites de exploración | Límites de exploración |
| Technical references | Referencias técnicas | Referencias técnicas |
| Examples | Ejemplos | Exemplos |
| Self-assessment | Autoevaluación | Autoavaliación |
| Check answer | Comprobar respuesta | Comprobar resposta |
| Reveal solution | Mostrar solución | Mostrar solución |
| Review the concept | Repasar el concepto | Repasar o concepto |
| Return to question | Volver a la pregunta | Volver á pregunta |
| Export | Exportar | Exportar |
| Export my work | Exportar mi trabajo | Exportar o meu traballo |
| Export self-assessment | Exportar autoevaluación | Exportar autoavaliación |
| Print / PDF | Imprimir / PDF | Imprimir / PDF |

Retain established wording where it clarifies the destination. In 01–02, **Review the topic** / **Repasar el tema** / **Repasar o tema** refers to the corresponding chapter. **Back to question** and **Comprobar a resposta** are also valid labels. Test the actual action and accessible name in each language.

---

## 6. Common visual design system

Preserve the visual identity of the existing suite:

- `system-ui`-based typography;
- restrained navy/neutral surfaces;
- teal interface accent;
- subtle borders;
- restrained shadows;
- rounded cards and controls;
- clear selected states;
- strong keyboard focus indicators;
- compact but readable control typography.

Approximate shared hierarchy:

- page title: ~32 px
- section title: ~18 px
- block title: ~16 px
- card title: ~15 px
- detail heading: ~13 px
- instructional text around 14–16 px with comfortable line spacing. Keep smaller text for compact identifiers or secondary captions
- card corner radius: ~13 px
- control corner radius: ~8 px
- compact control height around 34–36 px where appropriate for precise pointer input. Follow Section 9.2 for touch targets

These are guidelines for consistency, not rigid constraints that override readability.

### 6.1 Shared rectifier appearance and interaction contract

For all physical rectifier laboratories, uncontrolled and controlled, treat the following as shared components. Compare the actual rendered files, rather than assuming that copying a template preserves their appearance:

- Match the shared EP header, language names, palette, card borders, typography, focus treatment and themes. In the compact rectifier panel, use the reference hierarchy of about 16 px at weight 750 for the parameter title and 14 px for level names and descriptions. Reserve small uppercase labels for short categories. Preserve distinct captions and actions where the model calls for them. Keep global export and print available across levels subject to data validity.
- Present the four primary metric cards in the order **mean output voltage, RMS output voltage, mean load/resistor current, RMS load/resistor current**. Match label, value, unit and explanatory-text hierarchy. Preserve the physical branch distinction in Section 17: with R‖C the main current cards concern the resistor, and the complete rectifier current has a separate readout. Never reorder card contents or numerical assignments independently of their labels.
- Use the same level-selector treatment and the same introduction-level colours: Essentials teal, Intermediate blue, Extended ochre and Advanced purple. Keep topic-specific level descriptions. Core circuit, four main cards and basic voltage/current plots remain visible at every level. Apply the opening rules separately to lessons, analysis, Examples and self-assessment. Use the same scrolling behaviour: the level selector stays in normal document flow, while a long parameter sidebar scrolls locally and remains accessible on wide screens; on narrow screens it returns to normal flow. The disclosure rules and per-visit memory in Sections 11.1–11.3 remain mandatory.
- Use the same clearly recognizable arrow treatment for the main collapsible teaching groups and the quiz. Nested explanations use a smaller arrow. A disclosure has one indicator, changes direction when opened, and retains native pointer, Enter and Space activation. It must remain readable in both themes and all languages. Do not add an arrow to a static core heading.
- Give parameter controls a common label/number/unit hierarchy, grouping and spacing. Where a numeric parameter also has a slider, synchronize the two, provide an accessible slider name and physical-value description, and preserve valid values entered numerically. A convenience slider interval must not silently narrow the model's documented domain, round unrelated parameters, or impose an arbitrary physical minimum. Slider intervals must respect the numeric field's validated minima and maxima, including topology-specific gate-window limits and a nonnegative opposing source where required. Disable an invalid numeric value's slider without silently altering the entered value; retain usable numeric correction. Validation and model-failure handling must remain visible and usable.
- Keep the same colour and line identity for a physical quantity across laboratories, plots, legends and printing: phase U/source current blue, phase V orange, phase W purple, output current teal, resistor current i_R purple/dashed, and capacitor current i_C brown/solid. Use line patterns as well as colour where curves share a plot. Curves, legend samples and cursor labels must derive from the same identities; source and output may coincide physically and should be explained locally. Gate-state and conducting-path highlights retain their own physical meaning and need not imitate a waveform colour.
- Preserve diagram readability and correct wiring for each topology. Different device counts, neutral conductors, gate returns, loads and probe panels justify different schematic geometry. Use local scrolling or a clearly labelled fit control for a wide circuit; do not squeeze text merely to make every diagram occupy the same rectangle.
- Render plot axes and labels at readable screen sizes using the actual displayed width. Keep pointer-to-phase mapping consistent with the SVG/canvas coordinate system after resizing, folding or language changes. A fixed wide viewBox scaled down to a phone must not shrink tick labels to illegibility. Match chart-heading and legend hierarchy without forcing equal voltage/current scales or hiding relevant curves.
- Apply the shared angle, stability and trace-placement requirements in Sections 6.4 and 19.6. Keep the controlled firing settings in Section 6.2 distinct from the inspection probe.
- Keep common quiz presentation and print conventions, while preserving each laboratory's topic-specific bank, stable question/option identities, history and literal student notes. Keep the shared appearance self-contained inside each HTML; do not introduce an external stylesheet or runtime dependency.

A shared style layer must use a unique custom-property namespace or deliberately reconcile existing theme variables. Check the computed styles after finite transitions finish, including when the system preference changes while the page is open. Earlier high-specificity or `!important` rules must not leave one laboratory's buttons, labels or arrows unreadable or visibly different. Measure contrast rather than judging it from colour names: small level captions and their arrow indicators must have at least 4.5:1 against their actual backgrounds in both themes. If a level highlight needs adjustment, change its shared level token across all laboratories without changing unrelated physical waveform identities. Do not solve a visual conflict by changing numerical kernels, saved-work keys or assessment semantics.

For a rectifier appearance revision, verify all available rectifier laboratories (currently eight) in EN/ES/GL, all four levels, both screen themes, and the responsive widths in Section 9. Inspect the circuit, metric cards, actual plotted traces/legends, main disclosures and quiz; checking only the top viewport is insufficient. Check keyboard activation, language changes, numeric/slider synchronization, re-entered levels, notes/history retention and A4 print output. Confirm a light print palette even from a dark screen, legible unclipped plots, intact notes, one final document-level credit, and restoration of the exact screen disclosure/state after printing. Compare representative numerical results with the source revision and prove that a presentation-only change leaves the physical kernel unchanged; independently validate any deliberate numerical change under Sections 22 and 33.

### 6.2 Controlled rectifiers: vary α while viewing voltage and current

Every controlled rectifier laboratory must let the learner vary the firing delay α while viewing both its voltage and current waveforms together, at every learning level. Place a clearly labelled slider and precise numeric entry beside the paired plots, in addition to any parameter-panel control. On narrow or short screens, provide an accessible expanded waveform view that keeps the α control and both plots visible together at readable sizes. Keep all relevant traces available, with their legends, units and phase references. Do not fake simultaneity by showing a screenshot or automatically hiding a current branch; explicit learner-selected trace visibility under Section 19.5 is allowed.

All α controls must use one canonical operating-point parameter and the same validated physical model. Synchronize changes in both directions, including presets, reset, load changes, language changes and the model's programmatic interface. A range drag may coalesce input events within a render frame, but the plots and metrics must update during the drag; flush the final value on release, keyboard/change/blur events, export and print. Flush before any print handler captures the operating point. This includes native print/media callbacks and direct print-preparation APIs invoked without a button click. Print α with enough precision that a valid value just below 180° cannot appear as the excluded 180°. Never change a valid precise numeric entry merely to fit the slider's step grid. Distinguish the model domain 0 ≤ α < 180° from the numeric input range 0° through 179.999999° in 10–13. Test zero, the largest accepted value, 180°, blank and out-of-range entries and recovery without silent clamping.

α is the firing delay from the topology's natural reference; θ is the waveform/probe angle. Keep them separate. State the natural reference and gate repetition interval in the expanded view. Use the same visible label for α in the parameter panel and paired-waveform/expanded view: “Firing angle α” (EN) and “Ángulo de disparo α” (ES/GL). Reuse the canonical translated parameter-label markup instead of maintaining a second definition in the waveform controls; preserve the italic α and degree units. Accessible range/number names must use that same definition, with a localized degree-unit description where useful. The firing angle remains the angular delay from the stated natural reference; changing its label must not change the reference, firing timing, numerical model or bidirectional synchronization. Changing α must preserve the chosen probe θ, animation, load, other parameters, learning level, disclosures, quiz attempts and literal notes. Retain the SCR distinction between gate command and actual conduction; do not present an assumed continuous-current cosine formula as the arbitrary-load waveform.

Below the gate-window-width control (including pair-gate windows), put the detailed firing reference, gate-command/latching explanation and applicable pair-retriggering explanation in one native `details` / `summary` disclosure. Use the same concise EN/ES/GL heading ("SCR triggering explained" and its equivalents), smaller nested-disclosure arrow, spacing, full-heading hit area and keyboard focus treatment in all controlled rectifier laboratories. Omit the `open` attribute so the explanation starts **collapsed on every fresh visit**, at every learning level. Keep the numerical firing controls outside it. Preserve the learner's open/closed choice throughout the current visit, including language, level, parameter/load, preset/reset, probe, theme and layout changes; do not add permanent storage or force it open when entering a higher level. Keep the brief natural-reference/repetition description visible beside the expanded waveforms under the preceding rule. Print preparation/restoration must preserve the screen disclosure choice and the laboratory's existing handout scope. Verify the complete unchanged explanation when expanded, native pointer/Enter/Space operation, both arrow states, responsive layouts and print restoration.

The expanded view must reuse the actual plots and their live model, have a labelled close control and native keyboard access (including Escape and focus return), and retain readable axes after resizing or changing language. Recalculate plotting coordinates from the actual displayed width **and height** when the view changes; preserve linked probe positioning and pointer-to-phase mapping. Normal layout and the expanded view must share trace identities, light/dark tokens and EN/ES/GL text. No external dependency, duplicate solver, new saved-work schema or browser fullscreen permission is needed.

Validation/model failures must clear stale traces and expose the localized error in both layouts. Keep a usable numeric field for correcting an invalid α; exports, animation and printing retain the existing failure rules. Printing from an expanded view must temporarily return the same plots to the ordinary laboratory, hide interactive waveform controls and print the complete selected-level laboratory with the correct α. Afterwards, restore the open/closed view, focus, scroll, waveform dimensions, exact operating point, probe, animation, disclosures and quiz work. Closing the view normally must restore the original page position and focus.

Verify the four controlled topologies with actual pointer dragging and keyboard edits, both directions of synchronization, presets/reset, all levels, EN/ES/GL, both themes, portrait/landscape layouts and the widths in Section 9. Include R, RL, RE/RLE and R‖C, precise boundary values, invalid-state recovery, an export/print immediately after an unrendered slider event, and print restoration from an open view. Check actual plotted paths and exported parameters against the model rather than just comparing input values. Prove numerical equivalence to the immediate source revision and retain every existing assessment/storage/export convention.

---

### 6.3 Rectifier identity, headings and nominal pulse notation

Use a formal circuit name for each rectifier's main heading and its matching index entry, identifying phase count, topology and control type. Keep useful slogans in the lead instead of substituting them for the circuit name. Maintain natural, consistent naming order in each language; for example, `Rectificador trifásico de media onda controlado` and its uncontrolled counterpart.

Use one short identity scheme across all eight rectifiers: `DIODES` / `DIODOS` / `DÍODOS` or `SCR`, followed by `1~` or `3~`, and the nominal `1P`, `2P`, `3P` or `6P` topology. Supply a translated accessible expansion and tooltip defining phase count and **nominal** pulse count. Actual missed firings, blocked states and longer charging patterns need not produce that many pulses each supply cycle; do not promise an observed pulse frequency through the identity label. Keep physical operating-state descriptions separate.

Translate dynamic count phrases grammatically in EN/ES/GL. Choose singular or plural from the actual count for supply cycles and firing slots; avoid `cycle(s)`, `ciclo(s)` and similar placeholders on screen or in print. Preserve the actual count and timing data.

### 6.4 Circuit, probe and live readings in 06–16

Keep the circuit in the first experiment block. Start fitted to the available width. Leave the electrical angle slider, exact entry and Animate/Pause control immediately below the circuit, outside its local scrolling area. Keep them close enough to follow the highlighted path during a drag. A zoomed circuit may scroll locally. Its controls must remain reachable.

Use a single inspection angle θ across the diagram, instantaneous values and all linked time or angle plots. A plot tap or drag, keyboard edit, exact entry and animation must all move the same probe. Keep the unrounded state behind compact labels. Respect the defined angular origin, wrap and event side. Inspecting a point must preserve the physical parameters, entire solution and full-period statistics. In 10–13, changing firing delay α changes the solution. Changing θ only inspects it.

Keep diagram height, the angle row, plots and downstream controls steady while tracing a complete repeating pattern. Account for the longest translated state, changes of sign, SI prefixes, device lists, blocked and floating paths and line wraps. Reserve space or measure the alternatives at the actual width. Recalculate after a change of layout, language or font. Do not truncate a state, force a page jump or leave the reserved space in print.

Keep the reference directions and polarity marks fixed. Use both strong contrast and a heavier stroke for the conducting path. Distinguish conducting devices from the gate command and power direction. Follow Section 20. Use a short local caption for the physical observation. Leave the meaning of ordinary wire crossings to the drawing unless a real ambiguity requires clarification.

---

## 7. Preserve topic-specific layouts

Choose the structure that best serves the topic.

Examples: circuit-oriented topics may need a parameter sidebar and linked schematic; waveform topics may need a persistent results area; broad topics may need chapter navigation; focused topics may work best as a single continuous laboratory.

Do not redesign a useful topic-specific layout merely to make it superficially identical to another module.

### 7.1 A teaching resource must not depend on syllabus or source numbering

Organize the visible lesson by concepts, not by syllabus topic/unit/chapter numbering or by the page/slide numbering of a particular source. Avoid persistent labels or positional references tied to a specific topic identifier, source slide range, source page number, previous/next/last slide, or source-number-based quiz badge unless the user explicitly requests a paired reading or cross-reference exercise. A learner must be able to follow the resource without knowing the numbering or opening the original presentation. Replace positional references with self-contained explanations; do not merely remove a label while leaving its instructional dependency intact.

This numbering-independence rule applies to the browser title, visible headings, hero labels, navigation, badges, dynamic messages, accessible descriptions, print/PDF output, and human-readable export headings. **It does not prohibit syllabus/topic/unit numbering in the physical `.html` filename.** Internal stable identifiers used for release provenance, storage compatibility, question banks, or machine-readable schemas are not syllabus numbering and may remain where required.

Preserve traceability separately: identify an actual teaching reference in a discreet reference section when useful, and retain exact source filenames, source-location mappings, and hashes in the package manifest or revision documentation. Do not remove required attribution or pretend that derived teaching additions were present in the source. Source-specific notation may be retained with a local definition; instructional independence does not authorize silently changing the source's physical conventions.

---

### 7.2 Optional package navigation and student work

When a package includes an index, ordinary links from the index to a laboratory and back to the index must open in the **same tab by default**, unless the user explicitly requests otherwise. Do not create a new tab at each step of ordinary navigation. Preserve native modified-click and browser-menu actions for opening another tab when the learner wants to compare laboratories. Link wording, direction arrows, tooltips, and accessible names must accurately describe the chosen behavior; do not retain a new-tab arrow for a same-tab return link.

Before a same-tab return would discard session-only or locally unsaved student notes or answers, give a localized opportunity to cancel and export. Use the explicitly authorized student-work persistence in Section 2, never delete work as a side effect of navigation, and do not claim that a filename/origin change preserves it. Browser storage failure must be handled conservatively. A clean laboratory with no at-risk work should not trigger an unnecessary warning. Keep each laboratory self-contained: only optional package navigation depends on neighboring files.

---

### 7.3 Closing, reloading, and browser-controlled navigation

When student notes or answers are session-only or have not been saved successfully to the laboratory's local work record, request a native `beforeunload` confirmation on close, reload, or cross-document navigation where the browser supports it. Attach this warning handler only while such work is at risk; remove it when the work is absent, deliberately erased, or safely stored. Changing parameters or language alone must not cause a work-loss warning. Check both notes and unsubmitted selections, as well as recorded answers, and recheck after asynchronous saves and page restoration. The authorized local persistence in Section 2 may remove the warning only after the actual work has been saved successfully.

The confirmation is **best-effort**, not a saving mechanism or a guarantee: the browser controls whether a dialog is shown, requires prior user interaction in modern implementations, and supplies its own generic message in its own interface language. The HTML cannot require a custom localized native dialog. Forced termination and some mobile exits may give no event. Keep an explicit localized export reminder; do not promise that the Back button or the back/forward cache always preserves session work. Do not use an unconditional `unload` handler. Existing local saving may additionally flush pending work on suitable lifecycle events without altering the laboratory's documented persistence policy.

Coordinate this handler with the localized same-tab index confirmation so one confirmed departure does not generate two prompts. Permission to leave applies to that departure only; a canceled or blocked navigation, return to the page, or later editing must not disable future protection. Preserve native modified-click behavior, internal section navigation, downloads and printing. Triggering a download is not proof that the user saved it to disk: do not claim work is durably saved, or permanently suppress protection, merely because a download link was clicked. Test clean work, notes, checked/unsubmitted answers, erased work, failed storage, canceled and accepted departure, reload and close, export/print, and recovery. Distinguish actual native dialogs from synthetic event tests, and state browser/environment limitations.

---

### 7.4 Suite index and common rectifier comparison cases

Rectifier index-card titles must explicitly distinguish uncontrolled diode rectifiers from controlled SCR rectifiers in EN/ES/GL, and identify the phase count and half-wave/full-wave or bridge topology. Apply the same titles to accessible link names and any authored non-script fallback; generic rectifier titles must not leave the control type ambiguous.

When adding a laboratory to an existing indexed package, update the actual index in EN/ES/GL, its descriptive text and counts, and any non-script fallback. Verify each relative link against the delivered filename and verify the laboratory's localized same-tab return link. Do not list a future or unfinished laboratory as available. The index is optional; its absence must not break the standalone laboratory.

The common **R** and **RL** comparisons in 06–13 use a source peak of 100 V, 50 Hz and 10 Ω. The RL case uses 100 mH. Disconnect E, the capacitor branch and the freewheeling diode. Switch off all semiconductor drops. In 10–13 set α to 0° and use the wide gate window for that topology. Keep these matched settings distinct from the ordinary reset, dedicated examples and capacitor experiments. See Sections 14.2 and 17.7.

State the source convention next to the comparison cases: in three phase, `V_m` is the phase-to-neutral peak; in single phase, it is the peak across the complete AC input. Equal listed parameters do not imply equal available source power. Verify the actual control values, selected load and optional-device states, computed results, and exported parameters after pressing each common-case button in all three languages. Do not copy a quiz or an unsupported load solely to match another laboratory.

### 7.5 Index, guide and return paths

Organize the present index into Fundamentals (01–05), Rectifiers (06–13) and Inverters (14–16). Give each family a real heading and a direct shortcut to its first card. Keep Quick guide beside the family shortcuts and use two rows of two shortcuts where space is limited. Follow the actual localized family titles.

Use one focusable link per card. Pair the technical title with a short comparison or action. On return from a lab, bring its own card into view and focus it, including after a language change. Keep the card fragments `#lab-01` through `#lab-16` stable. Ordinary link activation, opening another lab in a new tab and browser Back must preserve the intended route and the protections in Sections 7.2–7.3.

Update the index, browser guide and relevant readme, user guide and change log together when coverage changes. Keep matched series-load settings separate from capacitor resistance comparisons. Label stacked guide-table cells on small screens so that their row and column meaning survives. Check relative links, filenames, local fallbacks, headings, card counts and keyboard focus from the extracted package.

---

## 8. Automatic light/dark appearance

Follow browser/system preferences automatically using `prefers-color-scheme`.

Do **not** add a manual light/dark selector unless specifically requested.

Theme adaptation must include page surfaces, cards, controls, SVG diagrams, canvas plots, axes, grids, legends, highlighted circuit paths, mathematical content, selected states, warnings, and error states.

If the browser/system preference changes while the page is open, dynamically rendered graphics should update correctly where practical.

Printing must use a controlled, legible **light print theme**, independently of the screen theme.

---

## 9. Responsive design

The laboratory must be genuinely usable at narrow and wide widths.

Verify at least:

- 320 px
- 375/390 px
- 768 px
- 1440 px

Avoid page-level horizontal overflow.

Exceptionally wide tables or plots may use **local horizontal scrolling**, but must not force the entire page to scroll sideways.

Long translated labels and numerical values must remain readable. The three-language selector must remain usable on narrow screens. Controls should remain practical for touch interaction.

### 9.1 Rectifier parameter panel in portrait and landscape

For every physical rectifier laboratory, base the placement of **Circuit parameters** on available CSS viewport width, not screen orientation. Retain a separate left parameter panel on both portrait and landscape screens when the panel and main content remain readable. In the current suite, use two columns from **768 CSS pixels**: a compact 248 px panel with a flexible main column and 18 px gap from 768–1100 px, and the existing 280 px panel/22 px gap above 1100 px. At 768–1100 px, use 16 px outer gutters, a single vertical parameter column, two columns for the four primary cards, and vertically stacked voltage/current charts in the ordinary main column. Keep the normal wide-screen appearance above that range. These sizes document the verified suite layout; change them only after testing actual content in every relevant topology and language.

Below 768 px, return the parameter panel to document flow above the main content, with the existing narrow-screen grouping. Do not force a left sidebar on phones merely because they are in landscape. Browser zoom and a resized window must naturally use the same width rule. Do not hide parameters or reset the operating point when crossing the breakpoint.

In the two-column layout, make the parameter panel sticky within its layout, with its own vertical scrolling and a height bounded by the actual available viewport (use dynamic viewport units with a fallback). Keep every field, prepared case and keyboard focus reachable, including on short windows. Avoid a second horizontal scrollbar inside the parameter panel. Make the pane boundary clear, and use the same rule in all eight uncontrolled/controlled laboratories. Parameter labels, numbers, units and translated headings must fit without overlap or truncation.

Adapt figures to the actual width remaining beside the panel. Stack ordinary voltage/current charts at intermediate widths rather than shrinking two charts into illegible half-columns; redraw with their visible width and retain correct linked probe mapping. Preserve readable circuit labels through local diagram scrolling and the existing deliberate fit/scale controls. Give a new diagram-scroll region a concise localized scroll hint, native keyboard focus/scroll access and a visible focus indicator; hide that hint and focus outline from print. The controlled expanded waveform dialog keeps its own responsive layout, simultaneous plots and firing controls; sidebar rules must not override its grid.

Test 767/768/769 px and 1100/1101 px boundaries, 320/390 px phones, portrait 768×1024, 820×1180 and 1024×1366, ordinary 1440 px desktop, and representative short landscape windows. In EN/ES/GL, all levels and both themes, check pane placement, no page-wide overflow, complete control access by scrolling/keyboard, responsive cards, circuit/plot legibility, α updates, disclosure/quiz/notes state and resize/orientation transitions. Printing retains the existing handout layout, omits interactive parameter controls and restores the exact screen state, including independent panel scrolling. Refresh cached screen position after layout changes even when no scroll event is emitted, and verify repeated printing across language changes. Let the print layout finish its responsive redraw before comparing captured handouts. Preserve numerical kernels, source-current conventions, saved-work identities and exports.

### 9.2 Small screens and temporary results

- Let titles and translations wrap. Keep each label, value, sign, prefix and unit recognizably paired. Allow a full row for a slider, explanatory caption or formula where a second column would make it hard to use. Keep the probe controls together. Preserve critical values beside the quantities they describe.
- Aim for at least 44 × 44 CSS px for primary touch targets, including the clickable label or padding. Check actual spacing with adjacent options, the full width of a disclosure summary, sticky content, a visible soft keyboard, rotation and browser zoom. Keep focused links visible within horizontal navigation.
- In 06–16, show a temporary reading during a parameter-slider change on a phone when the relevant primary results are outside the viewport. Copy the actual labels, formatted values and units from the committed results. Distinguish branch from line quantities and mean from RMS. Avoid duplicate readings if the results are already visible.
- Clear stale feedback on a new edit. Wait for a pending solver or invalidation to finish. A late response from an earlier edit must never replace newer readings. Keep the preview away from the thumb and controls. Dismiss it promptly after the interaction and on navigation, scrolling, resizing or printing. It must not move the page, alter the plot probe, announce every frame or become the only accessible source of a result.
- Verify common widths from 320 to 1,920 CSS px. Include short landscape screens and widths just below, at and above each change of layout. The 01–02 compact chapter switch currently applies at 980 px or below. The initial setting for secondary controls in 02 and 04 changes at 760 px. Retain the student's choice after a resize.

---

## 10. Accessibility

Use semantic HTML and keyboard-accessible interaction.

Include where appropriate properly associated `label` elements, `fieldset` and `legend`, `aria-pressed`, `aria-expanded`, `aria-live`, `role="status"`, descriptive `aria-label` text, accessible diagram and plot descriptions, a skip-to-content link, visible keyboard focus, keyboard-operable disclosures, and `prefers-reduced-motion`.

Accessibility text must also be translated into all three languages.

Use `aria-pressed` only for a toggle with a stable accessible label and a pressed state that describes the active mode. For example, keep “Fit diagram” as the label while `aria-pressed=true` means the diagram is fitted. If an action label changes from “Animate” to “Pause”, or from “Close switch” to “Open switch”, use an ordinary button without `aria-pressed`; the label states the next action. Preserve any visual running/active indication through a separate class or data attribute. Translate the whole label, and verify both states by pointer and keyboard in EN/ES/GL, including language changes, print restoration, and failure/recovery.

---

## 11. Progressive teaching structure

Organize content to reduce unnecessary cognitive load.

A useful default teaching progression is:

**concept → prediction → parameter change → observation → physical explanation**

Use progressive disclosure (`details` / `summary`) where it improves clarity.

Disclosure styling should be consistent across the suite: right-pointing indicator when closed and downward indicator when open.

Do not permanently expose all advanced material if doing so makes the fundamental interaction harder to understand.

### 11.1 Shared disclosure controls and difficulty levels

When a laboratory uses collapsible teaching blocks, apply the same behavior to major groups and nested explanations in every available level and language:

- Use native `details` / `summary` for rectifier teaching blocks, and prefer them for comparable blocks in other laboratories. The whole summary heading is the activation target, with native pointer, Enter and Space operation and a visible keyboard focus indicator. Any justified custom disclosure in another topic must provide equivalent semantic, keyboard, and state behavior. Avoid duplicate native/custom markers, nested competing buttons, and redundant ARIA that contradicts the native state.
- Show exactly one **right-pointing ▸ indicator when closed** and **downward ▾ indicator when open**, derived from that particular disclosure's actual `open` state. A nested block's marker must not inherit the parent block's state. An ordinary non-collapsible heading must not show a disclosure arrow.
- Use consistent heading spacing, hit areas, focus treatment, and level accents. In the rectifier family, Essentials is teal, Intermediate blue, Extended ochre, and Advanced purple. Retain the level names and their natural EN/ES/GL equivalents. Preserve documented mappings to legacy internal mode names; do not rename stable control or saved-state identifiers to implement display names.
- Comparable teaching groups must be foldable at Essentials as well as at later levels. Preserve topic-specific group boundaries and content; equal arrow behavior does not require equal numbers of blocks. In rectifier laboratories, keep the core circuit, four main voltage/current cards, and basic voltage/current waveforms available without requiring a teaching-group disclosure to be opened.

Keep a short active-level description near the selector. On compact layouts give priority to the selected level. Put additional guidance where the learner needs it. A repeated paragraph explaining familiar arrows adds unnecessary reading.

### 11.2 Opening states

A **folded** panel shows a heading that the learner can open. A panel **inside a folded parent** is still available by opening that parent. An **unavailable** panel has no active controls or destinations at the current level or setting. Distinguish all three states in the implementation and in tests.

In 01–05, the reference, conventions or model-scope material starts folded. These labs use chapters, views or exercises without the four converter levels.

| Labs | Fresh entry | Deliberate exceptions |
|---|---|---|
| 01–02 | Self-assessment has its own chapter with topic filters. | Keep direct routes to investigations and the quiz. Secondary gate controls in 02 start folded on small screens and open on wider ones. |
| 03–04 | The self-assessment heading is visible and the questions start folded. | Keep inline calculation feedback in 03. Secondary Fourier settings in 04 follow the same width rule as 02. |
| 05 | Self-assessment starts folded. All four measurement views remain accessible. | Honor an existing saved panel choice. Direct entry to `#assessment` takes precedence and puts the open heading in view with focus. |

In 06–16, start at Essentials on a fresh opening. The table gives the initial state for an unvisited level, independent of the order in which levels are visited. The nested rows give the state **once the parent is opened**. The higher-level defaults apply separately to Intermediate, Extended and Advanced. Shared controls retain changes as described in Section 11.3.

| Section | Labs | Essentials | Higher levels |
|---|---|---|---|
| Circuit, angle, primary results and basic plots | 06–16 | Visible | Visible |
| What to notice now | 06–16 | Open | Folded |
| Model and assumptions | 06–16 | Open | Folded |
| Introductory lesson or investigation | 06–16 | Open | Folded |
| Self-assessment | 06–16 | Folded | Folded |
| Examples on a fresh page | 06–16 | Folded | Folded |
| Diagram key | 06–13 | Folded | Folded |
| SCR triggering details | 10–13 | Folded | Folded |
| Technical references | 14–16 | Open | Folded |
| Equations and calculation details inside the model | 14–16 | Folded | Folded |
| Exploration limits inside the model | 14–16 | Folded | Folded |
| Dead-time help with the default delay | 14–16 | Unavailable | Folded |

For the other level-specific teaching groups, open those introduced at the selected level on its first visit. Earlier groups start folded. Later groups remain unavailable. Jumping directly to Advanced leaves earlier teaching groups folded on that first visit. Utility panels, settings, quiz and nested explanations follow their own rules above. Never hide an active nonideal setting that affects the calculation. See Sections 14.2–14.4.

### 11.3 Changes during a visit

- **Per-level choices in 06–16.** Save the current level's teaching groups, observation, model and quiz before leaving it. In 14–16 include technical references, calculation details and exploration limits. In 14–15 also track the nested instructions for reproducing results. On return restore the choices recorded for that level. Treat a recorded closed state as an explicit choice. Do not copy the outgoing quiz state into a new level.
- **Shared controls.** Examples in 06–16, the diagram key in 06–13 and SCR help in 10–13 start folded on a fresh page. Each retains its own manual state across level changes. Filter the available examples separately. Opening a parent must not force its children open.
- **Stable interaction.** Selecting the same level twice is idempotent. A change of language, load, cursor, parameter, size or theme preserves applicable choices. Reopening a hidden plot must redraw it at its actual visible dimensions. Preserve the chosen diagram scale. Move focus to the selected level button if the old focus becomes unavailable. Keep the page stable.
- **Quiz and review.** Restoring the panel and restoring the question are separate actions. Follow Section 23.6 for questions temporarily unavailable at the new level and for a deliberate return from a review.
- **Lifetime.** Per-level panel memory belongs to this visit. Keep it separate from persistent answers, notes and the language preference. Honor existing documented persistence, including Lab 05. Temporary print expansion must not be recorded as a choice. See Section 26.

Test sequential and direct changes in both directions. Include entry to Intermediate for the first time from Advanced. Check the real arrows, heading hit areas, Enter, Space, touch, focus, redraw and print restoration in every language and both themes. Section 32.4 gives repeatable scenarios.

---

## 12. Guided investigations

Where appropriate, include guided investigations based on:

**Predict → change → observe → explain**

Each investigation should test a specific physical concept.

Avoid activities that merely instruct the student to move sliders without interpretation.

Ask for a prediction before changing a parameter when pedagogically useful.

Revealed explanations should explain the **physical reason**, not merely restate what the graph shows.

Do not accidentally reveal the answer immediately before a diagnostic question.

### 12.1 Keep the experiment easy to follow

Lead with one short prediction. Identify the control to change and the quantity to inspect. Follow with the physical reason after the learner has had a chance to observe the result. For a guided case, state which settings will change. Preparing the case must make the right control visible and provide an obvious route back. Retain the learner's notes, answers and current language.

Use **What to notice now** for a short observation about the present operating point. Recompute it with the result, even if the panel is folded. Keep any essential validity warning outside a folded explanation. Separate the live observation from fixed quiz conditions.

Keep one idea per paragraph. Prefer a short instruction beside its control to repeated introductory text. Remove sentences that only repeat a heading, read out an already labeled value or explain an ordinary symbol with no ambiguity. Keep sign, units, measurement reference, assumptions and domain limits wherever they determine the interpretation. Move longer derivations and exceptional cases into named disclosures.

Review the first screen and each expanded explanation in English, Spanish and Galician. A student should be able to identify what to change, where to look, what changed and why. Use an existing investigation or caption where it already teaches the point.

---

## 13. Mandatory quizzes and optional pedagogical features

A working, topic-specific self-assessment quiz is **mandatory in every laboratory**, including short refresher laboratories. Apply Section 23; do not substitute a placeholder, an external quiz link, or questions copied from an unrelated topic. A navigation-only index is not a laboratory and does not need its own quiz.

For a new topic, learning levels, chapter navigation, journals, numerical exports and linked cursors depend on the teaching objective. Preserve the established features of the present laboratories, including all four levels in 06–16. Use these optional features only when they improve the teaching objective; do not force them into every HTML for superficial uniformity. Quiz presence does not require identical banks, bank lengths, navigation, or numerical models across the suite.

These general optional-feature allowances do not waive a requirement explicitly scoped to a particular laboratory family elsewhere in this guide. For rectifiers, apply the relevant contracts and acceptance checks in Section 32.1. Do not add SCR firing controls to a diode laboratory, invent a neutral return in a three-wire bridge, or copy a three-phase-only display into an unrelated model merely to achieve uniformity.

---

## 14. Explicit physical models and assumptions

State clearly what model is used, what is idealized, what is neglected, whether the result is steady-state, transient, averaged, piecewise, etc., when each formula is valid, and what the calculation should **not** be interpreted as.

Clearly separate reduced teaching models from commercial-device predictions.

If additional parameters are introduced because the source material does not fully specify a numerical model, label them explicitly as **didactic assumptions**.

In 06–16 place **What to notice now** after the waveform group and before **Model and assumptions**. Keep the observation tied to the present result. Use the model for scope, sign conventions, validity and idealizations. Give both a quiet heading with a single disclosure marker. Preserve the visibility rules in Section 11.2.

In 14–16 the open model begins with one or two short sentences naming the topology, passive load and steady-state or branch interpretation. Use a neutral surface, subtle accent edge, readable body text and full-width summary targets. The reference design uses 15 px headings and 14 px body text. Fold these two subsections independently.

- **Equations and calculation details** contains the physical reference directions, device and source assumptions, equations, method, numerical qualifications and omissions. Update the active equations and wording even while the parent is folded.
- **Exploration limits** gives supported inputs, units and resolution limits. Explain that these are teaching ranges. Keep an invalid input or failed result visible at the point of use.

Keep technical references separately accessible near the end. In 14–15 the additional reproduction instructions start folded. Print the relevant technical content even if the student never expanded it. Avoid shrinking text or clipping material to achieve a shorter first view.

---

### 14.1 Illustrative diode reverse-recovery models

For the illustrative triangular PN recovery view, place a concise, fully translated scope notice beside the controls. State that its independently adjustable parameters do not validate stored charge, device ratings or the commutation circuit, and that the displayed combination is not a validated operating point of a real diode. Preserve the existing equations, slider ranges, waveform and fixed preceding forward current unless an explicitly requested model revision is independently validated. Do not impose a universal inverse-peak cap at the preceding forward current: the peak also depends on the turn-off slope and circuit conditions. Keep the Schottky view's separate minority-storage/capacitive-current assumptions explicit; a notice specifically about the PN triangle should disappear when that model is not selected.

Display charge in suitable nC, µC, mC or C units, preserving signs, SI values and localized decimals. Include prefix thresholds and both signs in verification; do not display a 0.1 C example as an unnecessarily large µC count. This is a display conversion, not a change to the charge calculation.

Compare the modeled recovery duration with the selected period. Only for the PN view, show a conditional repetitive-operation note when **t_rr ≥ T**, using wording that recovery would end **at or after** the next event if it repeated once per selected period. At equality, do not say that recovery extends beyond the next event. Describe the limitation of an isolated-event model; do not infer a universal maximum admissible switching frequency or validate repetitive operation merely because t_rr < T. Evaluate the condition from unrounded model values in consistent units. Test below, exactly at and above the boundary, several selectable periods, PN/Schottky transitions, presets, all languages and print/restoration. Independently compare representative charges, times and peaks and verify that plotted paths and underlying model values are unchanged by these explanatory/display revisions.

---

### 14.2 Rectifier loads, freewheeling and forward drops

In 06–13 use one labelled native load selector. Essentials offers R and RL. The other levels offer R, RL, RE, RLE and R‖C in that order. Show E only for RE and RLE. Accept zero E. Keep the chosen components in the diagram and explain the effective circuit locally. With L = 0, RL reduces to R and RLE to RE. With E = 0, RE reduces to R and RLE to RL. When both are zero, RLE behaves like R. In 14–16, zero inductance instead selects the explicit R load under Section 14.3.

On entering Essentials, map RE and R‖C to R and RLE to RL, explain the change beside the selector, preserve the entered values and recompute. When returning to a higher level, offer the full menu again and leave the mapped load connected until the student makes a new selection. Offer only presets and guided tasks that match the selected level. In 11–13, the preset for power return to the AC supply belongs to Advanced. For imported or programmatically selected exercises, select a compatible level first. If a level change leaves RL with zero inductance, explain both the change and its equivalent circuit. With R‖C, clear and disable freewheeling and remember the manual series selection. Keep the capacitor-branch models separate as described in Section 17.7.

Offer the optional freewheeling diode across every series load at every level in 06–13. Connect its anode to the negative output and its cathode to the positive output. Use a separate switch for forward drops from Intermediate. Keep active drops visible and adjustable on returning to Essentials. When switched off, retain the configured value and disable its input and slider. Keep the two switches independent.

Show the selected freewheeling branch, its polarity, actual conduction state and current consistently in the circuit, device plots, linked readings and exports. During freewheeling, source-path currents are zero and the diode carries the load current. The output voltage is minus the forward drop of that diode, or zero for an ideal diode. Include the drop in the inductor equation and losses.

Each diode in a given diode rectifier has the same configured drop `V_F`. A conducting bridge path drops `2 V_F`, while the freewheeling path drops `V_F`. For a balanced sinusoidal three-phase supply of phase peak `V_m`, check both circuits.

- In 08 the highest phase voltage is at least `V_m/2`. With equal diode drops and a positive source amplitude, the freewheeling branch stays blocked.
- In 09 the difference between the highest and lowest phase voltages is at least `1.5 V_m`. The optional diode stays blocked with ideal diodes or when `1.5 V_m ≥ V_F`. A conduction interval requires positive load current and a phase spread below `V_F`. Test both sides of this limit, equality and a load with a suitable negative E. See Section 33.3.

If a load mode excludes the branch, explain the disabled control in the selected language. Restore the requested selection on returning to an applicable load. The source E belongs to the series load. Keep the parallel capacitor model separate. Restrict E to the validated range under **Load options**. Apply the same load and level rules to questions, feedback, review links and worksheets under Sections 23.4–23.6. Preserve existing records when clarifying or replacing a question.

For controlled circuits, distinguish a gate command from latched SCR conduction. A commutation to the freewheeling path turns off the displaced SCR path; returning to the source requires the appropriate gate conditions. Check signed E, current extinction, restart from rest, preserved established-current states where offered, and periodic closure. Preserve source/device numbering and the existing CSV fields; append and document new branch-current and configuration fields rather than changing an existing column's physical meaning.

For the original disconnected-branch regression, the historical fixture has SHA-256 `37f2b96ea411720e3d5c57fbabc5a1d28728a192828f37bc32970124e96ffb03`. Identify and verify that exact fixture before claiming the historical comparison. Record any missing fixture separately and also compare the current revision with its immediate source.

#### Rectifier settings to preserve

A **general reset** restores the following settings. A stored parameter can be inactive. All eight labs start with R selected, 50 Hz, 10 Ω, 100 mH, E = 40 V and C = 2,200 µF. The freewheeling branch and device drops both start off. Keep separate values for task-specific presets. In 10–13 the initial α is 30°. The reset gate window is also the maximum for that topology.

**Source and device settings**

| Lab and source path | Peak (V) | Drop per device (V) | Gate width |
|---|---:|---:|---|
| 06 · single-phase diode half-wave | 100 | 0.7 | — |
| 07 · single-phase diode bridge | 325 | 0.8 | — |
| 08 · three-phase diode half-wave | 325 | 0.8 | — |
| 09 · three-phase diode bridge | 100 | 0.7 | — |
| 10 · single-phase SCR half-wave | 100 | 0.7 | 180° |
| 11 · single-phase SCR bridge | 100 | 0.7 | 180° |
| 12 · three-phase SCR half-wave | 100 | 0.7 | 120° |
| 13 · three-phase SCR bridge | 100 | 0.7 | 60° per pair |

**Load options**

| Lab | Allowed E (V) | Capacitor branch |
|---|---|---|
| 06 | 0 to 1,000 | Ideal |
| 07 | 0 to 400 | Ideal |
| 08 | 0 to 600 | Ideal |
| 09 | −10,000 to 10,000 | Ideal or finite resistance |
| 10 | 0 to 10,000 | Positive resistance |
| 11 | −10,000 to 10,000 | Positive resistance |
| 12 | −10,000 to 10,000 | Positive resistance |
| 13 | −10,000 to 10,000 | Positive resistance |

- Interpret the peak as in Section 7.4. The 325 V settings in 07–08 are intentional. The common R and RL cases use 100 V in every topology.
- Use the forward-drop setting for diodes in 06–09 and the applicable SCR and freewheeling diode paths in 10–13. The per-device entry spans 0–5 V in 06–08 and 0–100 V in 09–13. Count one drop in a conducting half-wave path, two in a bridge source path and one in the freewheeling branch.
- For a parallel capacitor with series resistance, the stored finite resistance starts at 0.1 Ω. In 09 the default capacitor model is ideal, while the named capacitor example selects finite resistance. Distinguish the resistance in that branch from R and source resistance. See Section 17.7.
- Show the sign and direction of E. With the series load blocked and current zero, the terminal voltage equals E. Check the sign of mean AC input power before describing regeneration. A negative E is insufficient on its own. The signed field can be available before a dedicated Advanced example.
- Explain the actual effect of the freewheeling option for the current model. In 07 a positive load current can transfer near source zero crossings with forward drops enabled. In 08 the branch stays blocked under the stated assumptions. In 09 the standard cases keep it blocked, with the low-voltage exception above. Update the diagram key, hints, device readings and CSV together.

### 14.3 Inverter controls and physical models

All switching methods below remain selectable at every level. The lesson that derives a result may appear later. Use the same native **Load type** selector in 14–16, in the order R, RL. These loads are passive. Do not copy rectifier-only loads, a source E, a capacitor filter or an optional external freewheeling diode into these inverter models.

| Lab | Circuit and output reference | Methods | Startup and general reset |
|---|---|---|---|
| 14 | Half bridge, output A to split midpoint O | Square wave and sinusoidal PWM | 200 V total DC link, square wave |
| 15 | Full bridge, differential output A to B | Square wave, phase-shifted square, multiple equal-width pulses, bipolar and unipolar sinusoidal PWM | 200 V DC link, square wave |
| 16 | Three legs U, V, W with equal physical load branches | Six-step 180° or 120°, sinusoidal PWM, third-harmonic injection and carrier-based space-vector PWM | 400 V DC link, 180° six-step, floating star (Y) |

Start with **RL**, R = 20 Ω, L = 40 mH, fundamental frequency 50 Hz and zero added turn-on delay. The initial modulation indices where applicable are `m_a = 0.8` and `m_f = 15`. In 15 retain 120° phase shift, five pulses per half-cycle and duty ratio 0.6 as method-specific initial values. A prepared case sets its stated parameters.

**Load selection**

1. Use one electrical value of L. Choosing R sets L to zero, leaves R editable and replaces the coil with a wire. Hide and disable the inactive inductance controls after the edit is complete and give a short cue for restoring RL.
2. Choosing RL restores the most recently committed valid positive inductance, initially 40 mH. Preserve fractional entries, including values below one slider step. A committed zero selects R. A positive entry selects RL. Keep inputs accessible during a drag, an incomplete decimal, zero entry or correction. Tab and Shift+Tab must lead to visible controls.
3. Synchronize selector, number, slider, diagram, model, waveforms, examples, journal cases, printed settings and exported `L_mH`. Verify that R has no residual coil or inductance label in the fitted, enlarged or printed diagram. In 16 inspect all three branches in the full and printed diagrams of both connections. Check the representative branch in the compact phone view.
4. In 16 keep **Load connection** independent of **Load type**. A deliberate switch between floating star and delta preserves R and L per physical branch and computes a new periodic operating point. Preserve a deliberate delta selection during language and level changes. The model excludes a reconnection transient and independent circulating delta current.

**Reading the circuit**

- In 14 each of the two equal sources can absorb energy. Distinguish total DC-link voltage from the ±half-link pole levels. If both gates are off and the current has died away, the load voltage relative to O is zero. In 15 distinguish pole voltage from the differential load voltage. Explain which path carries each current direction during a zero state or dead time.
- In 16 the star point n is floating. In delta a corresponding n is a virtual reference. Use U–n and line current in the star branch equation. In delta use directed branches UV, VW, WU and the actual branch current. For these directions, `i_U = i_UV − i_WU`, with cyclic counterparts. Update equations, labels and readings with the connection.
- In 15–16, with all legs floating at zero current and a nonzero DC link, absolute pole and common-mode voltages can be undefined while differential quantities remain defined. Preserve that distinction on screen and in the CSV. If the ideal rails coincide at zero DC-link voltage, apply the defined zero-rail convention.

**Exploration domain**

Retain 0–1,000 V for the DC link, 1–400 Hz for the fundamental, 0.1–1,000 Ω for R and 0–2,000 mH for L. For 14–15 use the supported PWM amplitude index from 0 to 1 and odd frequency ratios from 3 to 61. In 15 retain phase shift 0–180°, integer pulse count 1–15 per half-cycle and duty ratio 0–1. In 16 use `m_f = 3 + 6k`, with integer k from 0 to 33. The permitted amplitude index ranges from zero to 1 for sinusoidal PWM or `2/√3` for third-harmonic injection and carrier-based space-vector PWM. Keep numerical resolution warnings separate from these physical input bounds.

### 14.4 Inverter dead time

Use the same model of imposed turn-on delay in 14–16. Delay each requested rising edge. Keep turn-off at its commanded instant. Suppress a pulse if the delayed rise reaches or passes the requested fall. Respect merged commands, continuously asserted gates and period boundaries. In 120° operation distinguish deliberate off intervals from added delay. Track actual IGBT and antiparallel-diode conduction, extinction and floating states. Sections 32.3 and 33.6 specify validation.

At Essentials the unused zero-delay control and its help start hidden. Introduce dead time and the 20 µs example at Intermediate. When descending to Essentials keep any active delay or unfinished edit reachable and correctable. The preset still follows its own level. Preserve the full numeric domain of 0–1,000 µs.

For fine adjustment, take the following rate in Hz. Set the slider maximum to approximately `min(1000, 50000 / rate)` µs, allowing for the intended display resolution. This covers about 5% of the relevant period, subject to the 1,000 µs ceiling.

| Operating method | Rate for the slider |
|---|---|
| Square wave, phase shift or either six-step pattern | Fundamental frequency f |
| Carrier-based PWM, including injection methods | Carrier frequency `m_f × f` |
| Lab 15 equal pulses, 0 < D < 1 | `2 × N_p × f`, where N_p counts pulses per half-cycle |
| Lab 15 equal pulses, D = 0 or D = 1 | f for the limiting command pattern |

Recalculate the scale when frequency, method, frequency ratio, pulse count or duty boundary changes. Scale changes must never clamp a valid numeric delay. If the value exceeds the fine range, keep the full value in the input, solver, summary, accessible description, printout and export. Explain the limited slider range. Deliberate slider movement may select a new in-range value. The scaling rate is a user-interface aid and does not measure actual device transitions.

---

## 15. Avoid unjustified universal statements

Engineering statements must include necessary conditions.

Prefer wording such as `for this model`, `under these assumptions`, `typically`, `in comparable operating conditions`, `may`, and `can` whenever the statement is not universal.

Do not convert a technology trend into an unconditional rule.

---

## 16. Mathematical notation

Keep mathematics semantically and visually correct.

Prefer reliable native MathML where appropriate. Align adjacent equations on a common baseline, wrapping between complete equalities on narrow displays. Use combined subscript and superscript markup for an indexed quantity raised to a power. Fit square roots to their contents, including fractions.

Inspect a fraction within a radical, a radical in a denominator, an RMS quantity with both a descriptor and a power, and a differential equation followed by a constraint. Keep the overbar and radical sized to the radicand, prevent a stray low radical tail, and separate complete equalities cleanly. In 16 let the branch equation and the three-wire current constraint wrap onto separate lines when needed. In 14–15 give the derivative enough space for its numerator and denominator. For ratios built from RMS readings check that a square applies to the whole quantity and that required parentheses, subscripts and exponents remain attached. Verify visual grouping and mathematical equivalence in the actual screen and printed layouts.

Verify the actual browser rendering.

In particular, use correct italic/upright conventions, preserve subscripts and superscripts, keep units upright, avoid excessively stretched parentheses, ensure square-root bars visibly span the complete radicand, avoid ambiguous fraction grouping, and ensure equations remain legible in print and on mobile.

Mathematical correctness must be checked both **symbolically and visually**.

### 16.1 Quantity symbols, not entire mathematical-looking strings

Apply the italic/upright convention throughout **all laboratories in the suite**, not only the principal equations. It covers static and dynamically generated prose, headings, control labels, circuit labels, plot axes and legends, linked-cursor readouts, metrics, tables, guided investigations, revealed explanations (including “Check your explanation”), quiz questions, options, feedback, and print/PDF output in English, Spanish, and Galician.

Use **italic** for symbols of physical or mathematical quantities, even when their numerical values are fixed in the model: for example `v`, `i`, `V`, `I`, `R`, `L`, `C`, `P`, `E`, `f`, `t`, `α`, and `ω`. Apply this to the base of a subscripted quantity too: in `V_GS`, `I_L`, `R_on`, and `T_j`, the base letter is italic.

Use **upright/roman** for numbers, unit symbols and their prefixes, ordinary words, abbreviations/acronyms, named functions and operators (`sin`, `cos`, `ln`, `exp`, `min`, `max`), and the differential operator `d`. Retain the suite's upright convention for fixed mathematical constants such as π and Euler's e when used as constants, not as quantity symbols. A physical quantity does not become upright merely because it is a constant parameter in the current example.

Custom mathematical function identifiers such as `g` and `F` are italic in both equations and explanatory prose, with or without an argument: `g(θ)`, “the zero of g”, and `F(a)` must retain the same function-identifier style. This does not change the upright treatment of named operators such as `sin`, `cos`, `exp`, and `ln`. Mark the intended identifier explicitly; do not add a blanket rule that would also italicize a unit such as `g` for gram.

In a mixed label such as `v_GS = 12 V`, italicize only the quantity base `v`; keep `GS`, `12`, and the unit `V` upright. In `i (A)`, italicize `i` but not `(A)`. A single CSS rule italicizing an entire label or equation is not acceptable.

Quantity markup must not split ordinary words. Review short `<var>` tokens attached to letters on either side, including accented and decomposed Unicode characters; a frequency symbol `f` must not turn Galician `fíos` or `fóra` into partially italic words. Do not use ASCII word boundaries as a substitute for semantic variable contexts. Prefer explicit authored contexts; an automated boundary check must recognize Unicode letters, combining marks, digits and underscores. Report **letter/combining-mark/underscore adjacency** separately from **numeric-only adjacency**. The former supplies the primary word-fragment review list; the latter supplies informational coefficient notices retained in the complete machine-readable report, with counts in the normal summary and optional verbose display. For mixed boundaries, give word-fragment review priority whenever either side contains a letter, combining mark or underscore, even if the other side is numeric. Preserve complete accounting: the two categories must partition the original adjacency matches without dropping or double-counting occurrences. Include regressions for both boundaries, accented/decomposed text, Unicode numbers, mixed word/numeric cases, ordinary mathematical coefficients, previously repaired Galician words and active/history order independence. Treat every review flag contextually because nearby mathematical symbols can be legitimate; numeric-only classification alone does not certify that a coefficient is correct. Apply a typography-only repair to active content while retaining question identities, authored ordering, grading and literal archived snapshots.

### 16.2 Subscripts and superscripts have semantic roles

Keep **descriptive** subscripts upright, including terminal abbreviations and qualifiers such as `GS`, `GE`, `GK`, `dc`, `rms`, `max`, `on`, `off`, `ref`, and the descriptive thermal notation `θjc`, `θch`, `θha`. A one-letter descriptor is still a descriptor: for example `j` in junction temperature `T_j`, or `s` in stray inductance `L_s`.

Italicize a subscript or superscript when it is genuinely a **variable/index**, for example the harmonic index `n` in `A_n`, `a_n`, `b_n`, and `φ_n`. Keep numerical indices such as `1` and `2` upright. Classify each occurrence by its meaning in that laboratory; do not enforce either “all subscripts upright” or “all subscripts italic”.

Verify native MathML carefully: a one-character `<mi>` may default to italic even when it denotes a descriptor. Mark descriptive symbols explicitly with `mathvariant="normal"` or an equivalent appropriate representation. Preserve actual subscript/superscript positioning in HTML and SVG; do not leave presentation strings such as `Eon`, `iC`, or `V_GS` untypeset where rich mathematical text is supported.

### 16.3 Component identifiers and quantity symbols are different

Keep **component reference designators and terminal names upright**: for example `D_1`, `D_F`, `Q_1`, `F_1`, or terminal labels `A`, `K`, `G`, `S`, `E`, `B`, and `C`.

Classify every occurrence by **what it denotes**, not by its position in a diagram, by whether it is a single letter, or by whether `=`, `≈`, a unit, or a numerical value follows it. **An isolated label can be a quantity.** A fixed model parameter is still a quantity. Never implement “label with value = quantity; bare label = component reference”.

For `R`, `L`, `C`, or a related subscripted label, distinguish an explicitly assigned component identifier from its resistance, inductance, or capacitance. A reference identifier naming a particular physical component remains upright; the corresponding quantity symbol is italic. For example, “connect C_1” may name the component, whereas `C_1 = 2 nF`, a formula containing that capacitance, “increase C_1”, or “excessive R” refers to a quantity. A bare `R` beside an equivalent resistance is not automatically a reference designator; resolve it from the model and maintain its role across the corresponding controls, formulas, diagrams, and explanations.

Apply these explicit examples consistently:

- Transformer turn counts `N_1`, `N_2`, and `N_3` have italic `N` and upright numerical indices when they denote numbers of turns. `N_1 = 20` and `N_2` must not differ solely because only one value is displayed. If an actual winding identifier is needed instead, identify that role explicitly rather than silently conflating it with turn-count notation.
- Thermal-equivalent resistances `R_θjc`, `R_θch`, and `R_θha` are quantities: use italic `R` and upright descriptive subscripts in the schematic as well as in controls and equations, including labels that contain no value.
- Equivalent gate capacitance, source resistance, and stray inductance are quantities when their labels represent model parameters rather than separately assigned component identifiers. Preserve that meaning when values are shown or omitted.
- “R dissipates energy” can use a component reference if it names the resistor, while “excessive R”, “reduce R”, or `R di/dt` denotes its resistance and uses an italic base. Keep the semantic roles of individual occurrences distinct within a sentence.
- In the reduced snubber equivalent circuit, `L_s`, `R`, and `C` denote the model parameters: all three bases are italic in the schematic and the associated controls and equations. This does not turn a prose reference such as “the resistor R dissipates energy” into a quantity.
- A sentence that supplies, connects, charges, or identifies a particular resistor or capacitor should identify the physical component explicitly when ambiguity is possible. For example, “supplies resistor R and capacitor C” uses upright component references, whereas “a capacitive filter with capacitance C” uses italic `C`. Enumerate a voltage source as “the DC source of voltage E”, retaining italic `E`, rather than silently changing voltage `E` into a component identifier. A freewheeling diode is part of the loop, not part of the defined output load.
- A component reference must keep its role when reused in a quiz option, the repeated correct answer, feedback, an investigation, or printed solutions. In the optocoupler question, `R_3` in “R_3 pulls the gate high” names the resistor and remains upright in every occurrence and language.

Do not solve inconsistencies by italicizing every circuit label. Component references such as `D_1`, `Q_1`, and `F_1`, terminal names, unit symbols, and ordinary text still remain upright. Resolve ambiguous cases from the actual model and sentence meaning; retain explicit presentation roles and document any deliberate distinction.

### 16.4 Implementation and regression checks

Prefer explicit semantic markup and targeted formatting at the point where content is generated. Diagram helpers that can receive either quantity symbols or reference identifiers must accept an explicit role, for example `quantityLabel(...)` versus `referenceLabel(...)`; new ambiguous calls must not silently inherit a punctuation-based default. In HTML/SVG, explicit role attributes may be used to retain the meaning through rendering and translation. Avoid global text replacements that split ordinary words or italicize letters in words such as “La”, “Los”, “Si”, or “If”. Do not format prose articles, pronouns, conjunctions, or prepositions as variables merely because they consist of one letter.

Inspect the selected text of native dropdowns in the actual printed pages: page text extraction and element-bound checks can pass even when the selected option is clipped inside its control. Allocate adequate print width (a form containing one selector must not be forced into one third of a parameter grid), or provide a complete wrapping print-only value without changing the selected state.

In a flex/grid plot legend or linked readout, keep each mathematical symbol and all of its subscripts/superscripts inside one inline math wrapper. Apply spacing between the swatch, the complete symbol, and the numerical value; never make the base letter and its subscript separate flex/grid children. Keep the symbol unbroken and its subscript attached below the base baseline. Allow whole legend entries to wrap between entries on narrow screens; keep short numerical value/unit groups together. Verify the actual baseline and spacing of v_U, i_R, p_R,C and W_C (and their applicable counterparts), including ordinary and expanded waveform views, parameter/probe/language changes, both themes and A4 print/PDF. Preserve quantity bases in italic, descriptive subscripts and units upright, trace identities, plotted data and stored work. Do not rewrap an already marked quantity in nested var elements, or put a quantity-styled var around a descriptive R/C subscript in rectifier branch quantities such as i_R, i_C, v_C and R_C. Check these roles in explanations and quiz feedback as well as legends; genuine variable indices must retain their own italic role. Correct markup alone is insufficient when layout rules displace the subscript.

SVG/canvas text needs its own verified mixed-style rendering. HTML `<var>` styling does not automatically apply to SVG `<text>`, canvas labels, or later-generated strings. For SVG, use separate styled `<tspan>` elements where appropriate; for canvas, measure and draw the variable, subscript, and unit segments with their respective styles.

Equivalent EN/ES/GL sentences must use the same authored semantic roles, regardless of word order. Do not infer a different role merely because “capacitor” immediately precedes `C` in English but “condensador de filtro” precedes it in Spanish. Use explicit local markup/role records for such cases, including dynamic help and notification paths.

Formatting must survive parameter changes, mode changes, repeated language changes, opening explanations, answering/retrying/revealing quiz questions, resizing, theme changes, and printing/restoration. Do not insert HTML tags into plain-text exports, CSV fields, accessible names, native option text, or the student's own notes. When a native control cannot display mixed typography reliably, use an understandable textual label and provide the typeset symbol beside it rather than relying on unsupported markup.

For a typography-only revision, preserve numerical algorithms, source data, reference polarities, component geometry, parameter identifiers, saved work, and export schemas. When export provenance is also explicitly in scope, add clearly documented metadata without changing existing numerical fields, units, sampling, or student text; validate those data separately from the deliberate metadata changes. Compare representative numerical results and exported values before and after. Inspect the rendered typography in the three languages and both screen themes, at mobile and desktop widths, and in printed/PDF pages. Check specifically that descriptors and units are not accidentally italic and that quantity symbols have not remained upright in dynamic content. Include semantic regression pairs: the same quantity with and without a displayed value; the same thermal resistance in its control and schematic; both transformer turn counts; a true component reference beside a quantity; and “excessive R” in all three languages. Test the final computed styles, not merely the existence of formatting functions or CSS classes.

Include the rectifier's capacitor-filter expressions explicitly in this review: `RC`, `ωRC`, `ωCV_m`, `CV²`, and `fRC` are products of quantity symbols, not topology names. Keep topology labels such as `R‖C` and `R/RL` distinct. Preserve whole acronym tokens before subscripts: `RF_v`, `RF_i`, `FF_v`, and `PF` must not be split into unrelated italic letters. In `dt`, the differential `d` is upright and the time `t` is italic; do not mistakenly treat ordinary words or contractions such as Galician `da` or `do`, or technical field names such as `df`/`dpf`, as differentials. Test immediate validation messages and notifications as well as model-recalculation paths. Formatting must not alter the underlying text, including signs, inequalities, markup-like literals, or translated wording.

### 16.5 Prose emphasis is not mathematical notation

Use selective bold emphasis or ordinary upright prose for instructional emphasis in these laboratories. Do not use italic prose emphasis adjacent to mathematical symbols in a way that visually merges the phrase with the variable. For example, emphasize **waveform** separately from the italic `v` in `v_o − E`; keep the normal word space. Replace existing instructional `<em>` uses with suitable `<strong>` or ordinary text, without changing genuine mathematical italics or the student’s own writing.

### 16.6 Mathematical minus and numeric syntax

Use the mathematical minus sign `−` (U+2212), not the hyphen-minus `-` (U+002D), in application-generated, student-facing mathematical quantities: equations, negative readouts, angle labels, HTML tables, SVG/canvas labels, feedback, and print/PDF. This includes negative exponents when scientific notation is displayed. A superscript exponent uses the appropriate superscript minus `⁻` or a properly typeset minus in the exponent.

For dynamic localized numbers, transform only numeric sign tokens (for example, `minusSign` and `exponentMinusSign` from `Intl.NumberFormat.formatToParts`), or construct a sign-aware representation. Do not globally replace hyphens in the document, translated prose, code, URLs, filenames, identifiers, ranges, or student-authored text. Do not insert a Unicode minus into native `input[type=number]` values or other parsers that require canonical numeric syntax. Those editable controls are an explicit exception; provide a separate readable quantity when scientific input notation would otherwise be the only accessible presentation.

Keep ASCII `-`, decimal-point numbers, and ordinary `e`/`E` exponents where needed by CSV/JSON, executable code, or stable machine-readable fields. A presentation revision must not change their numeric values, units, sampling, or field names. Human-readable TXT may retain an established technical numeric syntax when compatibility matters; document this exception. Normalize an actual numeric negative zero to zero, but never round a valid small nonzero value to zero merely to improve its appearance.

### 16.7 Function application, products, and fenced arguments in MathML

Encode function application explicitly when authoring new or corrected MathML. A named function such as `sin`, `cos`, `ln`, `exp`, `max`, or `min` is upright. A quantity used as a function, such as `x(t)` or `g(θ)`, retains an italic identifier. Put U+2061 FUNCTION APPLICATION in an `<mo>` between the function and its grouped argument. Group an entire parenthesized argument in an `<mrow>`; assign opening and closing fences their correct `prefix`/`postfix` forms so they are not treated as infix operators with unintended spacing. Match nested parentheses and square brackets, and let grouping bound any necessary fence stretching. Classify unary signs separately from binary operators: the minus in `v_UW = −v_WU` is a prefix operator and should not acquire the two-sided spacing of subtraction. Preserve appropriate spacing around genuine binary operators.

**U+2061 FUNCTION APPLICATION is not a visible space. U+2062 INVISIBLE TIMES does not, by itself, guarantee a visible thin space.** Their semantic meaning and their visible spacing are separate concerns. In a product such as `V_m sin(θ)`, place an explicit multiplication operator between the coefficient and the function, not between `sin` and its argument. Where no multiplication glyph is intended, U+2062 is appropriate; when a visible thin separation is needed before the upright function name, set that operator's supported MathML `lspace`/`rspace` deliberately (for example, `lspace="0.1667em" rspace="0em"`), then verify the rendering. Keep the function and its opening parenthesis close, with no artificial gaps inside `x(t)` or `sin(θ)`.

Do not fix all operators with blanket CSS margins, nonbreaking spaces, or a document-wide spacing override. An explicit, justified MathML spacing attribute or `<mspace>` is not intrinsically wrong; the requirement is meaningful structure and verified typography, not a categorical ban on spacing controls. Check fractions inside functions, adjacent functions, coefficient–function products, custom function identifiers, and parenthesized differences in EN/ES/GL, at mobile/desktop widths, and in print. Merely inserting an invisible character is not evidence that the visual defect is resolved.

### 16.8 Mathematical expressions versus software field names

Explain physical and mathematical relationships with defined quantity symbols, not with raw implementation fields embedded in pseudo-formulas. For a weighted mean of samples, for example, use a properly typeset expression with `x_k`, `Δt_k`, and `T`, and state whether it is a numerical approximation or exact for the chosen piecewise-constant model. Do not present `Σ(x × interval_s)/T` as ordinary mathematical prose without defining and distinguishing the CSV identifier.

When exact technical names such as `interval_s`, `U_probe_V`, or `theta_deg` must be shown for export documentation, preserve them literally and render them as `<code>` (backticks in Markdown). Explain their meaning and units nearby. Do not remove their underscores, reinterpret them as variable subscripts, translate them, or change the exported keys for cosmetic consistency. Human-readable exports remain plain text, not HTML or Markdown markup leaked from the renderer.

---

### 16.9 Trigonometric powers

Use conventional sin²(argument) and cos²(argument) notation consistently. In native MathML, put the exponent on the upright function name and retain an explicit function-application operator before the argument; the exponent squares the function value, not the argument. Use a targeted trigonometric-power renderer rather than changing a generic power helper used by other quantities. Keep primitives, averaging intervals, formulas and numerical results unchanged when only notation is revised. Inspect both MathML structure and rendered EN/ES/GL/print formulas, including the sinusoidal, half-wave and full-wave RMS integration steps.

---

## 17. Define conventions

### 17.0 Mean/AC RMS decomposition

For a waveform with finite RMS, define its mean and zero-mean residual on the **same averaging interval**. The total mean square always equals the squared mean plus the mean square of that residual. Do not qualify this mean/residual identity as invalid for arbitrary waveforms; in a periodic laboratory the interval normally spans a complete period. By contrast, squared RMS values of arbitrary components add without a cross term only when their average product is zero (orthogonality) on that interval. Different harmonic orders are orthogonal over a complete fundamental period; statistical independence is not the general condition. Keep the existing source/output-current distinction and meter-coupling qualifications when correcting this explanation. A prose correction must preserve the waveform, calculated metrics and formulas.

Explicitly define important conventions where relevant, including voltage polarity, current reference direction, positive/negative power convention, peak versus RMS, frequency reference, angle reference, phase convention, sign of stored/delivered energy, and conventional versus extended metric definitions.

Avoid ambiguous reuse of a symbol for different physical quantities or component functions. Conventional notation may be reused in clearly independent examples with explicitly stated local definitions; it is not necessary to invent a globally unique letter for every resistor in every circuit. Within linked or directly compared sections, distinguish equivalent/intrinsic parameters from external added components, and series paths from shunt paths.

In Control and Protection, use `C_eq` for the equivalent insulated MOSFET/IGBT gate capacitance, `R_GS` for the MOSFET gate-to-source shunt resistance, `C_GK` and `R_GK` for the capacitance and resistance of the external SCR gate-to-cathode protection components, and `R_G,ser` for the series resistance in the pulse-transformer secondary gate path. When those labels identify physical components rather than their values, use the explicit upright-reference role. Keep `eq`, `GS`, `GK`, and `G,ser` descriptive and upright. Define external components as external, not as intrinsic gate capacitance.

A presentation-only notation change must not rename saved-state parameter keys, control IDs, question IDs, or machine-readable export columns. Update all affected authored descriptions, equations, diagrams, options, feedback, accessible descriptions, and printed/student-work text consistently. Record the mapping from the new display notation to the unchanged internal keys in the delivery notes.

Keep load/topology inventories and application descriptions synchronized with the supported models and their actual scope. For the rectifier, include `R‖C` in the load-type note and localized metadata, identify the parallel resistor/filter-capacitor arrangement, and keep series-only statements explicitly scoped to R/RL/RE/RLE. Do not imply that the optional opposing series source is supported by the capacitor-filter model.

### 17.1 Sine notation and voltage notation across the suite

For newly authored or revised mathematical expressions, use the upright function identifier **`sin` in English, Spanish, and Galician**. Translate its spoken/prose name naturally (sine/seno), not the operator. This is a course-presentation choice, not a claim that `sen` is mathematically incorrect. Quoted source material, original images, code, and student notes must not be rewritten by a global replacement. A revision must update the relevant formulas, prose, options, feedback, accessible text, and printed solutions consistently within its requested scope; it must not claim that unedited laboratories were already migrated.

Do **not** impose a global `U`↔`V` substitution. Either may be a voltage quantity symbol; the upright unit symbol `V` means volt and must remain distinct from italic quantity symbols. Choose and explicitly document the notation of each laboratory. For new unconstrained models, prefer lowercase `v(t)` for instantaneous voltage, `V_rms` for RMS, and `V_m` (or another explicitly defined symbol) for peak voltage. Preserve a supplied or established alternative when it serves the lesson, and explain it clearly. In the three-phase review and rectifier, display `v_U`, `v_V`, and `v_W` for instantaneous phase-to-neutral voltages and `v_UV`, `v_VW`, `v_WU` (or the explicitly reversed pair) for instantaneous line voltages. `V_m` is the common phase peak; uppercase `V` with an `rms` subscript identifies RMS voltage. The review retains its original `U_R_V`, `U_S_V`, and related CSV keys only as explicitly documented compatibility aliases for the same numerical quantities. Uppercase alone does not make a quantity an RMS value or phasor.

Document preserved source-specific exceptions rather than forcing superficial uniformity. Do not rename control IDs, storage keys, CSV columns, or numerical variables solely to implement a display-notation preference. Do not conflate voltage-polarity reversal, a different phase-angle reference, and negative-sequence excitation.

---

### 17.2 Mean-value and DC-component notation

Preserve a laboratory's well-defined notation rather than renaming every occurrence merely for superficial uniformity. When linked lessons use `av`, `dc`, or `DC` for a signed mean/DC component, state their equivalence for the **same quantity over the same complete averaging interval**. For a periodic current, `I_av = I_dc` may also be written `I_DC`. A qualifier such as `o` identifies the output quantity; `I_o,dc` is the mean of `i_o(t)` and is not automatically the mean source current. Do not confuse this equivalence with an RMS value, an absolute-value mean, or the RMS of the AC component. Keep descriptive subscripts upright and quantity bases italic, including on activity buttons. Do not change numerical algorithms, saved keys, or exported field names to harmonize display notation.

### 17.3 Phase names and rectifier load-current references

Use upright terminal names **U, V, W** for the course suite's three-phase source, preserving the positive sequence and physical phase mapping R→U, S→V, T→W from the original teaching material. Use italic voltage/current bases with upright terminal subscripts: `v_U`, `v_V`, `v_W`, `i_U`, `i_V`, `i_W`. Reserve italic `R` for resistance; use upright descriptive `R` in resistor-branch quantities such as `i_R`, `I_R,dc`, and `I_R,rms`. Units V and W and stored-energy quantities `W_L`, `W_C` retain their existing meanings.

Use the same four headline quantities throughout the rectifier family: mean output voltage, RMS output voltage, mean series-load current, and RMS series-load current for R/RL/RE/RLE. For R‖C, replace the two headline current quantities explicitly with mean **resistor-branch current** and RMS **resistor-branch current**, using `i_R`, `I_R,dc` (or defined mean notation), and `I_R,rms`. Use **R**, not `res`, for the learner-facing resistor-current subscript.

For R‖C, define `i_R = v_o/R` and complete rectifier output current `i_o = i_R + i_C`. The main mean/RMS current cards and resistor-current ripple factor refer to `i_R`; change their names and symbols explicitly when selecting the capacitor filter. Retain a separate readout labeled **“Rectifier output-current RMS, including capacitor current.”** For series R/RL/RE/RLE loads, the resistor and series-load currents coincide. In periodic steady state, the mean capacitor current is zero, so the two current means coincide; their RMS values generally differ. Apply the load-dependent wording to cursor values, legends, ripple explanations, accessible text, printouts, and human-readable exports as well as the cards. Keep separate quantities separately identified even when their values happen to coincide.

Update diagrams, legends, cursor readouts, explanatory equations, options, feedback, accessible descriptions, printing, and human-readable exports together in English, Spanish, and Galician. A phase/current-notation-only revision must preserve numerical kernels, polarities, reference directions, internal parameter names, control IDs, saved-state schemas, question IDs, and existing machine-readable numeric columns. Record the display mapping in export metadata and explain retained technical column names next to export controls. In 06–07, `load_current_A` records resistor current with R‖C and series-load current otherwise. In 08–13, including the single-phase SCR labs 10–11, `output_current_A` includes capacitor current while `resistor_current_A` excludes it. In 08 document legacy CSV phases R/S/T as U/V/W in that order. Never silently reinterpret an old field to match a new display label.

For a display-only revision, compare both branch and complete-load currents against the unchanged original model. Verify KCL `i_o = i_R + i_C`, preservation of positive phase order, and numerical/export equivalence after excluding only explicitly documented new metadata or result rows. A numerical bug fix must instead identify the corrected quantities and validate them independently under Sections 21–22 and 33; do not preserve a wrong result to achieve equivalence. A stored capacitor-current mean of zero does not justify substituting resistor RMS for complete-load RMS in source power, diode stresses, or power-factor calculations. Use targeted phase-name changes, not a global R/S/T replacement that could alter resistance, units, energy symbols, or compatibility keys.

### 17.4 Source-current distortion definitions

Use the labels **“Source-current THD — DC excluded”** and **“Source-current THD — DC included”**, with complete natural Spanish and Galician equivalents. Both definitions divide by **fundamental-current RMS**, not by total RMS. DC excluded is `sqrt(I_rms^2 - I_dc^2 - I_1,rms^2) / I_1,rms`; DC included is `sqrt(I_rms^2 - I_1,rms^2) / I_1,rms`. Display percentages as 100 times these dimensionless ratios. Identify the analyzed current and the complete averaging period explicitly.

For the single-phase rectifiers, analyze source current, including capacitor charging current. For the balanced three-phase rectifier, analyze one source phase (U); the balanced phases share these ratios. Never substitute resistor-branch current or complete DC-output current for source-phase current. If a model's source current is necessarily DC-free for every supported operating point, show a single readout labeled **“Source-current THD”** (or “THD”) without a DC qualifier. Its equation reduces to `sqrt(I_rms^2 - I_1,rms^2) / I_1,rms`. In a verified symmetric single-phase full-wave bridge state, half-period anti-periodicity makes source-current mean exactly zero for the stated loads; the redundant second readout and DC qualifier are omitted at the user's request. A temporarily zero mean or zero current in a model that can carry DC is not the same invariant.

A controlled bridge's name alone is not proof of zero source-current mean. Missed firings can break half-cycle antisymmetry; calculate DC over the complete verified pattern and show both qualified definitions when exact cancellation is not established. Conversely, a multi-slot pattern can still have exact zero DC (for example, alternating successful bridge paths over three source cycles). Do not equate every missed firing with DC. The older diode bridge laboratories model symmetric states; their single unqualified THD remains appropriate. For a pattern longer than the supply period, label spectrum frequencies in Hz using the actual pattern base frequency. Keep the requested supply-frequency fundamental in the readout denominator and explicitly explain that the residual then includes subharmonics/interharmonics: it is a generalized nonfundamental distortion measure, rather than only integer-harmonic THD. Do not hide that distinction or infer the numerator from the displayed bars.

Calculate distortion from the **complete modeled source-current waveform** and its fundamental projection, independently of the number of spectrum bars displayed. A numerically stable integration of the residual after subtracting the mean and fundamental is an equivalent way to evaluate the numerator, especially near a pure sine. Report zero exactly for an analytically pure sine and report an undefined ratio when the fundamental is zero. Do not hide physically meaningful small distortion by imposing an arbitrary zero threshold.

The Fourier synthesis laboratory constructs a generic editable current, including presets that represent rectified output current. For generic, custom, and output-current waveforms, use **“Current THD — DC excluded/included”**, retain both readouts, and do not assign an undefined source branch. A source-current preset may explicitly identify `i_s` or source phase `i_U`; for those presets use the source-current labels and DC-invariant rule above. The single-phase and three-phase bridge source presets show one unqualified **“Source-current THD”**, without a duplicate DC-included readout or DC-selector control. The half-wave source presets show both explicitly qualified definitions. Apply the same distinction in their human-readable CSV rows. Direct amplitude, phase, or component-activation edits make the waveform custom and restore the generic-current labels. The active finite Fourier series is the complete modeled waveform: changing the maximum order, allowed orders, or enabled components changes that waveform. Merely changing spectrum magnitude between peak and RMS does not change THD. The complete ideal dashed reference and its separately identified reference metrics do not enter the active-series calculation.

Keep existing machine-readable metric keys and numerical waveform columns unchanged for a notation/presentation revision; document older names such as `result_phase_current_nonfundamental_including_dc_ratio` as aliases for the displayed DC-included source-current THD. Add newly needed analysis results and definitions as explicit metadata/result rows without duplicating existing ones. Preserve student text, existing controls, saved-state schemas, question identities/correctness/option order, and reference directions. A notation/presentation-only revision must preserve the source waveform solvers and pre-existing numerical metrics; an independently validated numerical correction follows Sections 22 and 33 and must document its changed results.

Every new or revised laboratory must satisfy the mandatory language-preference requirement in Section 3. Reuse the suite's verified preference behavior with a stable laboratory identity; selecting a language must survive reopening without changing model parameters or numerical results. Record the exact guide revision and fingerprint used for a new or revised HTML as specified in Section 30.1; a later guide update does not rewrite an unchanged HTML's historical provenance.

Verify both definitions independently against waveform integration and analytical cases, including zero fundamental, pure sine, nonzero mean, capacitor charging pulses, discontinuous conduction, and small distortion. Check that changing the displayed spectrum does not change reported values and that balanced phase rotations preserve the three-phase ratios. Update labels, equations including MathML, explanations, translated descriptions, accessible text, print output, and relevant exports together.

### 17.5 Fourier source-current examples with purely resistive loads

Keep the four rectified **output-current** presets separate from four **source-current** presets: single-phase half-wave, single-phase full-wave bridge, three-phase half-wave with neutral return, and three-phase full-wave bridge with three source wires. Use ideal diodes, ideal sinusoidal sources with zero source impedance, and a pure output resistance without inductance, capacitor, or opposing DC source. Define the common scale as `V_m/R = 10 A`; for three phases, `V_m` is the phase-to-neutral peak. Define the U–V–W phase sequence, `v_U = V_m sin(theta)`, and positive source current entering the rectifier. Analyze one source phase U; do not substitute the full rectified output waveform.

Use parallel names and the same topology order for the four output and four source examples. Keep the same bridge/half-wave topology names in preset menus, investigation buttons, captions and explanations in every language; do not use “bridge” in one control and “full-wave” in its counterpart without a clear shared definition. For example: `1φ · half-wave · output` / `1φ · half-wave · source`; `1φ · bridge · output` / `1φ · bridge · source`; `3φ · half-wave · output` / `3φ · half-wave · source phase U`; and `3φ · bridge · output` / `3φ · bridge · source phase U`. Translate surrounding words naturally while keeping equivalent distinctions in EN/ES/GL, and define any abbreviated phase notation. If pulse counts or full-wave wording are used, apply them consistently to corresponding names. Put the common R-load and finite-series context in the group heading or nearby explanation, rather than giving only one group disproportionately long “truncated series” names. Preserve stable preset IDs and old numerical coefficients.

The single-phase half-wave source current equals the half-sine load current; the single-phase bridge source current is a pure sine with exact zero THD. The three-phase half-wave source-phase current follows `v_U/R` from 30 to 150 degrees and is zero otherwise, with a positive mean and both even and odd harmonics. In the three-phase bridge, phase U carries positive output current from 30 to 150 degrees, negative output current from 210 to 330 degrees, and zero otherwise. The R-load output current is the highest phase voltage minus the lowest, divided by R. Its source pulse tops are curved, with two peaks in each 120-degree conduction interval; do not reuse a flat-topped, constant-output-current semi-square approximation for this R-load case. Only harmonic orders `6k +/- 1` remain in the balanced three-wire source current. State that these intervals repeat every complete source period.

Load the source examples with Fourier coefficients through order 15 and a separately drawn complete ideal reference. Draw source-current switching jumps at their exact angles, without false sloping edges. Distinguish the reconstructed current and its finite-series RMS/THD from independently derived complete-waveform reference values; omitted harmonics lower the reconstructed RMS and THD. Preserve the existing Fourier kernel, old preset identities and numerical values, notes, language storage, and assessment data. Keep source/output identity, current reference, normalization, and ideal-reference metadata clear in legends, explanations, accessible descriptions, printouts, and CSV exports. Show upright phase identifiers and italic quantity bases. Independently verify the coefficients, RMS, mean, fundamental, source-phase rotations, bridge current sum, and instantaneous power balance against the ideal circuit equations and the local rectifier models where available.

---

### 17.5.1 Fourier presentation, DC coefficients and discontinuities

Keep the constant current and its Fourier coefficient distinct. Under the a₀/2 convention, the DC card must display the active signed mean I_DC and explicitly show a₀ = 2·I_DC, with its current numerical value and amperes. The DC RMS is |I_DC|, without a sine-wave factor of 1/√2. Disabled DC contributes zero to the active signal and must be reflected consistently in this readout, metrics, table and export; retain stored component settings.

Name the Gibbs phenomenon where the ideal reference has actual value jumps: square/semi-square waves and the three-phase R-load rectifier source-phase currents. With all required Fourier coefficients retained, increasing the truncation order narrows the ringing region but does not remove its limiting overshoot relative to the jump; at a jump the full series converges to the midpoint of its one-sided limits. Do not promise convergence to the original reference when a parity filter, altered coefficients or disabled components removes required terms. Continuous triangular and rectified R-load output currents have corners rather than value jumps; their truncation errors are not the persistent Gibbs overshoot associated with a current-value discontinuity. Reconstruction undershoot at a diode-current switching edge is not diode reverse recovery. Do not confuse legitimate negative bridge source current with reverse conduction through an ideal diode.

Keep this distinction localized beside the relevant waveform and in the truncation investigation. Switching examples, modifying components, changing language and printing must retain the correct explanation or hide a reference-specific message when the waveform becomes custom. Do not change coefficients, reference waveforms, phase conventions, numerical metrics, assessment history or stored notes for a presentation-only change.

---

### 17.6 Source power factor and its components

Keep output-current metrics distinct from source-current metrics. For a sinusoidal source voltage in a single-phase model, or a balanced sinusoidal three-phase model, define power factor as `PF = P/S`, fundamental displacement factor as `DPF = cos(phi_1)`, and current distortion factor as `DF = I_1,rms/I_source,rms`, using the same source-current reference and complete averaging period. Under those stated assumptions, `PF = DPF × DF`. For balanced three-phase models, apparent power uses all three phase-voltage/current RMS products; identify whether a readout refers to one phase or the complete source.

Use complete source-current RMS in DF. For a model that can carry DC in its source current, this includes that DC component. For a model whose source current is DC-free at every supported operating point, describe DF simply as fundamental-current RMS divided by source-current RMS; omit conditional DC-inclusion qualifiers in EN/ES/GL. Apply this distinction to the power-factor explanation, quiz feedback and related source-current descriptions. Preserve valid references to DC in output voltage and load current, which are different quantities. Calculate DF directly from the fundamental and complete-current RMS; do not substitute `1/sqrt(1 + THD_DC-excluded^2)` when source current can contain DC. Do not use resistor-branch RMS in place of source RMS for capacitor-filter power factor or diode stress. Define the displacement-angle sign and measurement references explicitly. Handle zero fundamental and zero apparent power according to each quantity's definition; an undefined ratio is not a failed model calculation or an automatic zero.

---

### 17.6.1 Unequal source phases

Do not calculate total apparent power as three times phase U when source currents are unequal. State the implemented convention `S = Σ V_k,rms I_k,rms`; calculate total active power from the actual sum `p_s = Σ v_k i_k`. For balanced sinusoidal phase voltages of equal RMS magnitude, define aggregate `DF = Σ I_1,k,rms / Σ I_k,rms` and aggregate `DPF = Σ(I_1,k,rms cos φ_1,k) / Σ I_1,k,rms`. These preserve `PF = DPF × DF` under the stated apparent-power convention; they reduce to the familiar one-phase factors for balanced currents. Identify aggregate factors explicitly, retain phase-U waveform/distortion readouts, and provide individual phase means, RMS, fundamental RMS and displacement factors. Omit a zero-fundamental phase from the weighted active-fundamental sum without inventing its displacement factor. Use the same period, factors and convention in the interface, equations, CSV, teacher explanations and independent checks. Do not claim this convention is the only possible generalized apparent-power definition.

---

### 17.6.2 Standards editions and optional apparent-power comparisons

Specify the edition and measurement purpose when citing a generalized power-factor definition. The official [IEEE 2025 record](https://standards.ieee.org/ieee/1459/7578/) identifies IEEE Std 1459-2025 as the revision superseding the 2010 edition, with **board approval on 12 February 2025** and **publication on 16 May 2025**. Its public description identifies Annex G as discussing omissions from the previous edition; the catalogue record establishes edition, status and dates, not the detailed content of individual clauses.

**Clause-level evidence status:** The earlier reading of a publicly hosted reproduction reported that Annex G.4 omits the previous effective apparent-power and effective power-factor definitions and that Tables 14/16 give arithmetic measurements for their stated wiring arrangements. Those detailed descriptions have **not yet been cross-checked against authoritative clause text from the official edition**. Keep them qualified as reported pending that cross-check; do not cite the catalogue abstract as proof of their content or claim full standards conformity from them. Verify the clauses and applicable errata against the official [IEEE standard publication](https://ieeexplore.ieee.org/document/11004570) before presenting them as publisher-verified in teaching material. Verification requires access to the relevant authoritative clause/table text for the identified edition and applicable errata, through the publisher or an authorized library/subscription copy. Personal ownership or possession of the complete PDF is not required; identifiable relevant pages or an authoritative online edition can suffice when they establish the exact text, scope and edition. A catalogue description, unsupported paraphrase or unattributed excerpt cannot close the clause-level check. Record the edition, clauses/pages and source used, including applicable errata, before changing the evidence status to verified. Until that evidence is available, retain the qualified wording; do not infer clause verification from the confirmed catalogue dates. Use official publication references in course material. Do not present the 2010 recommendation as unchanged current guidance. The suite's explicitly defined arithmetic convention remains a mathematical model convention; it is not a blanket conformity claim for every measurement arrangement.

The implemented arithmetic convention in Section 17.6.1 remains explicit. An optional loss-equivalence comparison may be useful, but must be labeled **IEEE Std 1459-2010 effective formulation**, including its assumptions, rather than silently replacing that convention. With equal balanced sinusoidal phase RMS voltage `V`, the older comparison uses `S_e = 3 V I_e` and `PF_e = P/S_e`. Three-wire `I_e² = (I_U² + I_V² + I_W²)/3`; four-wire `I_e² = (I_U² + I_V² + I_W² + rho I_N²)/3`. Here all currents are RMS, and `rho` is the assumed neutral-to-line resistance ratio, not load R or capacitor-branch R_C. This comparison does not add physical source resistance or commutation overlap to the model.

For equal phase RMS currents in a half-wave source without simultaneous phase conduction, `I_N² = I_U² + I_V² + I_W²`, giving `PF_e = PF_A/sqrt(1 + rho)`. The familiar `1/sqrt(2)` requires `rho = 1`; it is not a universal relation for unequal phase currents or source overlap. Distinguish source-neutral return from current circulating in a freewheeling load path. Neutral RMS itself can teach neutral loading without introducing another PF convention.

The existing aggregate DF/DPF product belongs to arithmetic `PF_A`. An optional effective readout instead satisfies `PF_e = PF_A S_A/S_e`; do not relabel PF while retaining an incompatible DF/DPF identity. Apply any deliberate comparison consistently to labels, accessible explanations, independent checks, CSV metadata and quizzes.

---

### 17.7 Controlled rectifiers and the small capacitor-branch resistance

The controlled family comprises separate single-phase half-wave (one SCR), single-phase fully controlled bridge (four SCRs), three-phase half-wave with neutral (three SCRs), and three-phase fully controlled bridge without neutral (six SCRs). A diode/SCR comparison must use corresponding, verified topologies; create and validate the six-diode bridge before deriving its six-SCR counterpart. Semi-controlled bridges are distinct topologies and must not be represented by relabeling a fully controlled bridge.

Define the balanced positive U–V–W sequence, every complete conducting path, device numbering, fixed current arrows, and the phase-to-neutral versus complete single-phase peak convention. Measure firing delay α from the natural diode commutation: 0° for the single-phase circuits and 30° for the first three-phase path when v_U = V_m sin(θ). Repeat scheduled paths every 360°, 180°, 120°, and 60°, respectively. Show all G–K driver connections and local cathode returns. Crossing phase wires without a junction must not become an electrical connection.

State gate-window width, eligibility, retriggering and actual commutation rules. For the six-SCR bridge, identify a pair-gate window explicitly: drive both members of each scheduled pair so a blocked/discontinuous converter can restart; explain the continued/repeated drive of the member shared with the adjacent pair. Do not call that 60° pair window a 60° maximum individual SCR pulse when individual gate unions can span adjacent windows. A gate command is not conduction: an SCR must be eligible to start and remains latched after its gate is removed until actual current extinction or successful commutation. Display gate traces separately from actual device conduction and conduction intervals. Clearly state ideal latching/holding currents and recovery assumptions (I_L = I_H = 0, t_q = 0 in the present ideal switching model); real device data require a separate model and cannot be inferred from a logical 0/1 gate trace.

At the user's request, retain the short filter name **R‖C** even when a small resistance **R_C** is in series with **C**. Show the added resistor, its actual value and location in the schematic, an explicit parameter and nearby translated explanation. The current default for new controlled laboratories is **R_C = 0.1 Ω**. The parallel load resistor R is a separate branch; R_C is neither series with the complete load nor a modeled source resistance. Existing ideal diode R‖C filters retain R_C = 0 unless deliberately revised; the new six-diode bridge offers both ideal and small-R_C choices. Comparisons must identify and match the branch model, rather than silently comparing ideal diode charging with finite-resistance SCR charging.

With positive i_C defined into the capacitor branch, use i_R = v_o/R, i_o = i_R + i_C, v_o = v_C + R_C i_C, and i_C = C dv_C/dt. The capacitor state v_C is continuous at firing; v_o and branch currents can jump with finite R_C. During converter blocking, i_o = 0, i_C = −i_R, v_o = v_C/(1 + R_C/R), and the capacitor discharges with time constant (R + R_C)C. During conduction, use the complete selected source path minus its constant device drops, and solve the finite charging transient. Include R_C⟨i_C²⟩ in losses and keep output power, resistor power, capacitor storage power and charging-resistor dissipation distinct. Determine charging/discharging from the sign of i_C, not the gate or device highlight. The headline current cards still refer to i_R under Section 17.3.

Do not allow R_C = 0 in an ideal-source controlled capacitor-filter model that can fire across a nonzero voltage gap: that would require an impulsive charging current. Do not conceal the issue with a numeric current clamp or an unreported approximation. A very small positive R_C gives a finite, potentially large current; resolve its short boundary layer without imposing an arbitrary minimum C. The value 0.1 Ω is an explicit teaching-model parameter, not a universal component recommendation or safe current rating.

Scope series-load cosine formulas to sustained continuous current, successful scheduled commutations, no capacitor and the stated ideal source. With constant device drops, account for their number in the conducting path. The half-wave inductive α–β formula is separate; state E = 0, ideal devices and the freewheeling condition where required. Do not infer inversion merely from α > 90°: verify a DC energy source, sustained unilateral current and negative mean input power. Permit a signed E only where the actual implemented topology/model supports it. Device current, source current, total DC-output current and resistor current must remain distinct.

Source-current THD follows Section 17.4: half-wave circuits can contain DC and need both explicitly qualified readouts; verified balanced symmetric full-bridge states have DC-free source currents and need one unqualified Source-current THD. For controlled capacitor states with missed firings, apply the complete-pattern and conditional-symmetry rules in Section 17.4. Keep the fundamental-RMS denominator, complete-waveform integration and spectrum-display independence. Define regenerative PF signs and zero-denominator results. At an analytically proven exactly zero mean, display undefined ripple rather than a huge ratio caused by roundoff; do not use a broad numeric deadband that erases a valid small mean.

Add topic-specific quizzes at every supported difficulty level. Questions must distinguish firing reference, gate versus actual conduction, freewheeling versus source current, pair retriggering, capacitor/output voltage, branch RMS, DC energy flow and formula conditions where relevant. Preserve the verified shared assessment engine and student-state rules while authoring new question identities for each new laboratory. Update the actual index, all three translations, counts, corresponding-laboratory links and non-script fallback; the present integrated package has sixteen laboratories, eight of them rectifier laboratories and three inverter laboratories, plus its index.

---

### 17.8 Teaching connections between the refresher and device laboratories

In Fourier, provide a concise, initially closed source-current PF explanation beside the source examples. Pair current with an explicitly sinusoidal, zero-mean voltage of the same frequency and time origin. Use PF = P/(V_rms I_rms) = DPF·DF, DPF = cos(phi_1), and DF = I_1,rms/I_rms with **total RMS including DC**. DC contributes no average power against that voltage but affects DF. State that DC-excluded THD alone cannot determine DF when DC is present; the reciprocal-square-root relation includes both the normalized DC square and the DC-excluded THD square, with THD as a ratio, not a percentage. Identify finite reconstruction versus complete ideal reference. Show this source-specific explanation only for the four source-current presets, hiding it after an output/custom/zero/no-fundamental example is selected; do not assign PF to an output current or an arbitrary current without a voltage. The general explanation must handle zero total current (PF/DF undefined) and zero fundamental with nonzero total current (DF/PF/average power zero for the stated sinusoidal voltage, DPF/THD undefined). For balanced three-phase examples identify phase U, its phase-to-neutral voltage and the suite's arithmetic apparent-power convention; do not silently import an edition-specific neutral-inclusive definition. Distorted voltage requires the other harmonic power terms. Guidance does not require a new numerical metric or CSV column. Keep a standalone phase identifier such as phase U upright, distinct from an italic voltage quantity U. In new explanatory text, assign that reference role explicitly and verify that translation and automatic typography preserve it.

In Power Semiconductors and Control/Protection, identify the shared **initial** steady thermal benchmark: 25 W, 25 °C, R_theta,jc/ch/ha = 0.4/0.2/1.5 K/W, giving T_h/c/j = 62.5/67.5/77.5 °C. Link the relevant sections in both directions. Keep each model standalone and its parameters independent; do not imply automatic transfer or live synchronization. Preserve the distinction between steady thermal resistance and transient impedance, and do not treat favorable temperatures as a safe-operating-area or pulse-rating check.

In the three-phase refresher, relate max(v_U,v_V,v_W) to a three-pulse half-wave output with neutral return, and max minus min to a six-pulse bridge output. State the conditions: balanced sinusoidal phases, zero source impedance, ideal uncontrolled diodes and a pure R load, with i_o = v_o/R. Link the matching diode laboratories and tell the learner to choose those conditions. Keep the mathematical envelope distinct from simulation of drops, source-inductance overlap, SCR firing, and capacitor charging; do not change source arrays or export columns to add a converter model.

Keep meter and MOSFET notes concise and physically qualified. Distinguish AC-only from AC+DC, average-responding from true RMS, and sine calibration. For an ideal DC-coupled sine-calibrated average-responding meter, I_ind = pi/(2 sqrt(2))·mean(abs(i)); with positive sine peak I_a, full-wave rectification gives the correct total RMS I_a/sqrt(2), while half-wave indication I_a/(2 sqrt(2)) is about 29.3% below its total RMS I_a/2. Do not transfer these examples to an AC-coupled input after DC rejection, or promise unrestricted bandwidth/crest factor. A positive R_DS(on) temperature coefficient can help static MOSFET sharing with sufficient gate enhancement; do not infer switching balance or linear-operation stability. Retain device-data, drive/layout/cooling and safe-operating-area qualifications, and the model's absence of thermal feedback into electrical losses.

Use localized EN/ES/GL text and natural notation, including decimal commas in ES/GL. Optional manufacturer references must be supplementary to the offline explanation. Same-tab links to another laboratory must use the existing work-exit guard, with a localized warning when session-only or unsaved work would be lost; cancellation must preserve the current laboratory, parameters and work, and approval must not cause duplicate warnings. Verify the destination opens the relevant section and does not silently change or transfer parameters. Keep disclosure choices, language, notes, assessment history and exact print restoration. Long expanded teaching notes must remain reachable when a result pane normally sticks; disable its sticky behavior and allow its full height while that visible disclosure is open. Verify applicability when presets/components are changed, geometry at wide/narrow widths and printed formulas in every language. Preserve model equations, coefficients, existing metrics/exports and input ranges for these teaching additions; independently check any stated example numbers.

Do not add Q_rr/I_F automatically. Leave that cue deferred until a specific exercise needs a clearly defined charge-equivalent time; it is not a device limit or a carrier-lifetime model.

### 17.9 What students should be able to do in the opening labs

Keep these learning paths accessible in the independently opened HTML. They complement the physical checks in Sections 17.8 and 32.2.

Keep 8, 8, 3, 8 and 5 investigations in 01, 02, 03, 04 and 05 respectively. Count these separately from the question banks in Section 23.5. Verify the instructions and the path back to each experiment in all three languages.

- **01 · Power semiconductor devices.** Retain eight chapters and direct routes to investigations and self-assessment. Distinguish a switching command, actual conduction, energy transfer, switching energy and average loss. Separate triggering, latching, holding and recovery. Keep the thermal example a snapshot when copied from the loss calculation. Preserve readable time-axis labels in short plots.
- **02 · Control and protection.** Keep the nine chapters and 14 independent model panels. Place the main gate resistances with their circuit and waveform. Fold secondary settings according to Section 11.2. Keep the reset and CSV for each model local. Compare the charging and discharging intervals without changing an unrelated model.
- **03 · Mean and RMS.** Preserve direct routes to understanding, exploration, calculation, practice and self-assessment. Align the waveform and its square on the same interval with their own units. Keep the signed mean, rectified mean, total RMS and AC-only RMS distinct. A constant −6 A gives a mean of −6 A and an RMS of 6 A. Keep labels and comparison values together on a phone.
- **04 · Fourier decomposition.** Make the combined waveform, editors, investigations and quiz easy to reach. Put editors first on desktop and results first on a phone. Offer a shortcut from the result to the phase φ₃ and back only when the third harmonic is within the selected order, enabled and nonzero. Changing only that phase can change the waveform without changing full-cycle RMS. DC has a sign and no independent phase. Obtain confirmation before lowering a limit that clips coefficients. Canceling preserves the original state. Keep waveform visibility independent of the mathematical sum.
- **05 · Three-phase review.** Preserve the four freely selectable views and access to all quiz questions. Keep the amplitude, frequency, probes, angle/time choice, 30° steps and playback within reach of the plot. Preserve the two-period overview and local enlargement. Swapping distinct probes reverses a nonzero signed voltage without changing phase sequence. Swapping twice restores it. Show ties at boundaries and avoid a unique phase choice at zero amplitude. Distinguish a 325 V peak example from a 230 V RMS example. A review visit must preserve input settings, probes and cursor.

---

## 18. Real-time metrics

Display metrics that genuinely help interpret the phenomenon, such as mean value, RMS, peak, peak-to-peak, energy, average power, loss components, ripple factor, switching times, thermal margins, and dimensionless ratios.

If a quantity is undefined, show a natural localized equivalent of **Undefined / No definido / Non definido**.

Never expose `NaN`, `Infinity`, or a misleading rounded zero for a small nonzero quantity.

Use adaptive numerical precision where needed.

### 18.1 Readable numerical quantities and SI prefixes

Prefer readable SI-prefixed quantities for isolated very small or large dimensional readouts when the prefix improves comprehension: for example, `636.6 µV` rather than `6.366E−4 V`. Keep the unit and prefix upright, with a space between number and unit but no space between prefix and unit. Do not show a raw JavaScript `e`/`E` representation as the default rendered mathematical result. When scientific notation is more appropriate (for example, a dimensionless residual, a fixed-unit table cell, or a magnitude outside the useful prefix range), show a properly typeset `a × 10^n` with a true exponent, not an unexplained programming literal. Native numeric inputs and machine-readable data are the exceptions described in §16.6.

Scaling for display must not alter the underlying calculation, permitted input interval, integration grid, stored parameters, or exported values. Retain useful precision, handle zero explicitly, and test positive/negative values, prefix thresholds and rounding boundaries. Do not silently show zero for a small nonzero quantity. Do not present a physically meaningful small result as mere numerical noise without an independently justified tolerance.

Use a **shared, explicitly labeled unit/scale** for compared traces and for all entries in the same fixed-unit table column. Choose it from a stable reference, such as the source amplitude, rather than switching each table cell's unit without a label. Independent readouts may use different prefixes only when each unit is explicitly shown. A prefix change must update every affected header, axis, caption, accessible description, readout, and printed table. A fixed scale that aids comparison may take priority over individually compact SI values; do not make prefix selection a universal rule regardless of context.

CSV/JSON retain their documented canonical units, decimal convention, and numeric fields. A screen change from V to mV must not change a CSV column such as `U_R_V` into millivolt data. Explain the distinction between display units and export units where needed.

Keep a displayed number and its unit together where practical, while allowing surrounding labels and cards to wrap without overflow. Do not make an entire long translated metric or equation unbreakable. For very small nonzero percentages, such as residuals or ripple, use sufficient precision or properly typeset scientific notation rather than showing `0%`. Give table headings and cards explicit quantity symbols and references; identify peak-to-peak ripple, ripple factor, ripple frequency, and conduction fraction as different quantities with their proper units.

---

### 18.2 Ripple and conduction readout definitions

Where ripple factor is shown, define it for the identified voltage/current as **AC-component RMS divided by the absolute signed mean**, over the same complete steady-state period. Use a stable centered-variance calculation or a justified equivalent for the AC RMS. Identify a displayed ratio versus percentage explicitly; peak-to-peak ripple is a different dimensional quantity. In R‖C, the headline current ripple factor uses resistor current `i_R`, not total output current `i_o`; do not interchange them because their means coincide. A zero mean makes this ripple-factor definition undefined, while a valid constant nonzero waveform has zero ripple.

Where a conduction fraction is shown, state whether it is the fraction of a complete source period during which any rectifier path conducts, a particular diode/phase conducts, or a capacitor charges. These are different measurements. Define a dimensionless fraction versus a percentage and keep the displayed, printed, and exported meanings consistent. Capacitor charging follows the sign of `i_C`; diode conduction alone is insufficient.

Where the topology's nominal pulse/ripple frequency is shown, identify it as such: `f` for single-phase half-wave, `2f` for single-phase full-wave, `3f` for balanced three-phase half-wave, and `6f` for balanced three-phase full-wave under the stated ideal periodic source assumptions. A constant or no-conduction output has no nonzero measured ripple component; a nominal pulse-frequency label must not assert otherwise. Preserve any explicitly defined different measurement rather than silently renaming its value.

---

## 19. Linked plots and diagrams

Use one linked probe in 06–16 for quantities at the same physical instant. In other topics link plots on a common time basis where this aids interpretation. Keep harmonic order, vector position and independent frequency axes distinct from a time cursor.

Plots should include explicit quantities and units, readable axes, unobtrusive grids, visually distinct curves, consistent color meanings, and responsive label positioning.

For automatic linear axes, prefer readable 1–2–5 tick steps adapted to the available label width. Tick coordinates and labels must come from the same numerical values: moving ticks to round values must also move their grid lines. Never round labels while retaining the old coordinates. Preserve the physical axis bounds/padding, complete waveform extrema, event times, probe values and marker identities; any layout-margin change must be applied equally to curves, grid lines, cursors and pointer mapping. Preserve deliberate categorical ticks, exact event ticks and logarithmic decade coordinates. Include zero whenever it is within an automatic linear range.

Format numerical tick labels directly in the selected EN/ES/GL locale, with the existing Galician fallback, and retain sufficient precision to distinguish adjacent values. Never turn a small nonzero tick into zero or expose raw e/E notation in rendered scientific labels. Language changes, responsive redraws and printing must keep the value-to-coordinate mapping and decimal convention consistent. Test default, minimum, maximum, tiny, large, signed, all-zero/degenerate and narrow-width cases, with independently checked inverse coordinate mapping; verify event/cursor markers and waveform extrema rather than only comparing label strings.

Use a common vertical scale where comparison benefits from it.

---

### 19.1 Explicit device symbols in illustrative gate-drive circuits

When an illustrative circuit is intended to show a specific device connection, use the same verified electrical symbol as elsewhere in that laboratory rather than an unexplained text-only device box. For an SCR driven by a pulse transformer, show anode A, cathode K, and gate G correctly: the secondary series-resistor path reaches G and the secondary return reaches K. Keep the transformer windings galvanically separate. A partial gate-drive schematic may leave the anode as a clearly labeled terminal to an external power circuit, but state explicitly that the power circuit is not shown.

Do not change a reduced numerical model merely because a device symbol is added. If only prescribed primary voltage and transformer flux are calculated, do not imply that gate current, latching, SCR conduction, or the power circuit are simulated. Say this in the nearby localized caption and relevant accessible description. Do not highlight the SCR as conducting based only on a primary pulse or flux reset. Inspect terminal connectivity, symbol orientation, label clearance, and the distinction between illustrative and computed states in all three languages, both themes, narrow/full-size diagrams, and printing.

---

### 19.2 Rectifier curve identities, spectra, and diagram fitting

Within the rectifier family, keep each physical quantity's color and line style consistent across basic plots, advanced plots, legends, cursor readouts, and printing. Preserve the established purple dashed resistor current `i_R` and brown solid capacitor current `i_C` where these branches are shown. Legend samples must reproduce the actual dash pattern, not merely a similar color. Use the same U–V–W phase identities throughout. Other topics may retain meaningful topic-specific color conventions.

When the neutral-return current coincides with another curve, explain the coincidence and draw distinguishable strokes, for example a wider dotted neutral trace behind the phase traces. Do not offset or alter the data to create artificial separation. Scope equations and legends to the selected load: series R/RL/RE/RLE relations must not be presented as though they described R‖C, and storage-power labels must distinguish `p_L` from `p_C`.

Spectrum plots must separate DC and fundamental labels at narrow widths, use readable scales and ticks (for example 1/2/5 progression), identify peak versus RMS magnitude, and preserve the complete-waveform THD rule in Section 17.4. Reducing the number of visible bars cannot change a rectifier's calculated THD.

Automatically fit a circuit diagram to its usable wide-screen frame without stretching text or symbols. At narrow widths, retain readable diagram labels and use local horizontal scrolling where needed. A deliberate manual diagram scale must survive language changes, parameter updates, disclosure changes, and ordinary redraws until the learner explicitly requests another scale or automatic fitting. Opening a previously hidden plot or diagram must refresh its dimensions. Check these behaviors in EN/ES/GL, both themes, and print.

---

### 19.3 Optional line voltages in three-phase full-wave rectifiers

The controlled and uncontrolled three-phase full-wave rectifiers share a native checkbox in the **Source and output voltages** figure to include or omit all six directed line voltages: `v_UV = v_U − v_V`, `v_VW = v_V − v_W`, `v_WU = v_W − v_U`, and their opposites `v_VU = −v_UV`, `v_WV = −v_VW`, `v_UW = −v_WU`. A separate native checkbox controls the three phase-to-neutral voltage curves. Reversing measurement terminals reverses voltage polarity, not the source phase sequence. The balanced line-voltage peak is `sqrt(3) V_m`; `V_m` remains the phase-to-neutral peak. Distinguish opposite directed pairs by dash patterns as well as color.

On a fresh opening, show all six line-voltage curves and hide the phase-to-neutral curves. These defaults retain the bridge-display revision already present in the supplied published baseline. Keep both checkboxes' current-visit choices through parameter/load/language/difficulty changes, probe movement, redraws, parameter reset, and entry/exit of the controlled laboratory's expanded waveform view. Reuse the same two checkboxes and their canonical view state when moving the existing plots into that view; do not add unsynchronized duplicate controls. This option is available with the core voltage/current plots at every difficulty level and does not alter disclosure defaults.

Derive each line-voltage sample and cursor reading from the same phase-voltage values used by the existing model, without changing the numerical solution, metrics, source-current spectrum or CSV waveform data. For an ideal parallel capacitor branch, `v_C = v_o`; if the model stores that shared state only as output voltage, use it for the capacitor curve and probe instead of substituting zero for an absent field. Include only selected curves when computing the voltage axis range. Reserve enough axis-label width for the actual localized numbers and exponents, and use the same actual plot margins for curves, cursors and pointer-to-angle mapping. Put the SI unit above the data area so it cannot overlap a vertical-axis number. Keep the same line-voltage colours and dash patterns in both laboratories, legends, probe readouts and printing; keep `v_o` prominent when it coincides with a line-voltage segment. Apply Section 16's attached, upright phase subscripts. Translate the control, definitions and accessible descriptions completely in EN/ES/GL.

Printing retains the chosen curve sets and their definitions, hides both interactive checkboxes, and restores both exact selections along with the existing plot/dialog state. Record the expanded dialog's scroll position while it is visible; a print-hidden element may already report zero when beforeprint runs. Restore that recorded position after the ordinary/expanded layout transition, and test consecutive prints from a scrolled view. Check both states of each checkbox and all four joint combinations in all three languages, every difficulty level, light/dark themes, narrow/wide layouts, series and capacitor loads, linked probes, live firing-angle changes, expanded/ordinary views, and printing. Verify the subtraction numerically, including negative values and the balanced-source line-voltage peak, and inspect the actual curves, legend wrapping and axes for clipping. Expanded-view legend rows and chart tracks must retain their full content height; give the voltage chart enough room for its extra rows. Let the chart tracks determine the SVG height; prevent the updated viewBox aspect ratio from inflating their intrinsic minimum size on subsequent redraws. On short screens, compact the layout while retaining both waveforms and legible axes. When a very short viewport or long scientific readout cannot fit, permit scrolling inside the view without overlapping or clipping legends, adjacent charts or plots; keep the firing control accessible.

---

### 19.4 Actual rectifier device-current waveforms

Every physical rectifier laboratory must provide a way to see the actual anode-to-cathode current of every modeled diode/SCR. An existing source/phase trace is sufficient where it is exactly the same device current, provided the equivalence and device number are explicit. A bridge pair can share a trace when the two individual currents are identical; state which two devices share it. Do not infer device numbering from a different laboratory: the legacy diode single-phase bridge has D1/D2 and D3/D4 pairs, whereas the current controlled-family bridge uses T1/T4 and T2/T3. Follow the specific circuit and its verified routing. Include an enabled freewheeling diode, including its zero-current intervals, and make the chart title identify its inclusion rather than describing every plotted device as an SCR.

Use actual switching-model currents with true on/off intervals, amplitudes, capacitor-charging pulses and exact one-sided switching limits. Logical SCR gates and conducting-state strips are useful complementary views but do not replace current waveforms in amperes. Define positive device current from anode to cathode. Keep source-current signs, complete rectifier output current, resistor current i_R and capacitor current distinct; in R‖C a conducting rectifier device carries the complete path current, not merely the resistor current.

Place the additional device view beside device mean/RMS analysis at Extended level, or explicitly identify equivalent existing traces at their existing levels. Keep the ordinary core plots concise. Where a dedicated multi-device view is added, offer all devices together and selection of one device to inspect coincident traces; do not offset equal curves or change their data for visibility. Existing exactly equivalent source/phase/pair traces may retain their controls and do not need a duplicate view. Give corresponding phases consistent colours, distinguish groups with accurate dash samples, use attached upright device subscripts, and show linked instantaneous readings in amperes. Reuse the same complete-source-pattern cursor and circuit highlights (one supply period in the ordinary case; see Section 22.4); pointer and keyboard movement must use the actual axis margins. Changing the displayed device cannot alter the model, gate commands, metrics or exports.

For half-wave topologies state the phase/device equalities; for bridges state the difference of upper/lower device currents that gives each source current. Include the freewheeling contribution when expressing total output current. Preserve the selected view during parameter, language, difficulty and resize changes and through printing. If the freewheeling device becomes absent, remove that option and return to all modeled devices rather than showing stale data. An invalid model must clear curves and readings and disable the selector until recovery. These controls follow the existing disclosure/defaults and print restoration rules.

Translate the title, selector, physical explanations and accessible descriptions in EN/ES/GL; retain mean and RMS averaging over the complete verified source-current pattern. This is one supply period only when that interval closes the waveform and device routing; otherwise use the longer interval required by Section 22.4. Keep every device-current CSV column consistent with the circuit's numbering, while preserving existing technical column names. Verify plotted samples and probe values against the unchanged model, independently check device routing/KCL and analytical R-load cases, and inspect narrow/portrait/wide layouts, both themes, all languages, disclosure transitions, live firing-angle changes and freewheeling where available, capacitor loads, missed firing windows, current extinction and repeated printing. Preserve the previously validated numerical kernels, quizzes, notes, source-current conventions and responsive parameter panels.

An independent derivative check must resolve the actual charging, discharging or inductive time constant and stay inside one switching segment. A fixed minimum perturbation can span a very short transient; a central-difference step that is too large can falsely reject a correct model through truncation error. Use a verified higher-order estimate such as central differences with Richardson extrapolation and actual representable sample separations. Retain the existing physical residual tolerance, source model and supported L/C/R_C range. Respect floating-point resolution when differentiation is not representable; keep the independent branch, continuity and power checks. Validate the corrected checker against a separately derived high-precision segment solution and deliberately corrupted state derivatives, as well as unchanged valid numerical/export cases. Never solve a failed numerical check by silently increasing its tolerance or imposing an arbitrary physical minimum.

---

### 19.5 Individual current-curve visibility in three-phase rectifiers

Provide native checkboxes in the current legends so the learner can independently show or hide each existing load/source-current curve. This applies to the combined core figure and, where separate figures exist, the load/output, source-phase/neutral and capacitor-branch figures. Identify i_o, resistor current i_R, capacitor current i_C and source phases i_U/i_V/i_W explicitly; include an existing neutral-return trace in half-wave models. Do not invent a neutral conductor or current for a three-wire bridge. A legacy internal key named iR can identify phase U, whereas ires identifies resistor current: map by physical meaning and preserve the numerical/export keys.

Start with every available current selected. Repeated appearances of the same physical quantity share one choice; different quantities remain independently selectable even when their waveforms coincide, such as i_o and i_N or series-load i_R and i_o. Do not merge their controls by numerical equality. Keep a single current-visit choice per physical quantity across those load/source/branch figures, including load changes, language and difficulty changes, probe/animation, parameter updates, presets, parameter reset, redraws/resizing and entry/exit of an expanded waveform view. Dedicated device-current views retain their own device selectors under Section 19.4. Branches absent from the chosen model have no visible enabled choice; retain their previous selection for when that branch returns. Do not add permanent storage or alter quiz work, assessment schemas, electrical parameters, computed metrics, source harmonics or numerical exports. Exports still include the complete documented model data even when curves are hidden.

Unchecked curves disappear from the actual plot and its cursor legend readings, while their labelled checkboxes remain available for restoring them. Preserve true amplitudes, switching limits, colour/dash identities and positive current references. Calculate the axis range from selected curves only; preserve a valid finite axis and show a localized explicit empty-view message if none are selected. Do not confuse an empty selection with zero physical current or a failed model. Describe the displayed currents accessibly, provide keyboard-operable controls and visible focus, and keep the checkbox nodes stable during redraws so activation does not lose focus. Disable retained controls and clear stale curves/readings on model failure; recover both validity and prior choices after a valid operating point returns.

Use attached mathematical symbols and complete EN/ES/GL names/tooltips, with line samples matching the plotted curves. In an expanded SCR waveform view, move/reuse the same legend controls with the same live plots and choices; retain readable axes, linked probes and simultaneous voltage/current access, permitting local scrolling if a short viewport needs it. Print the selected curves and their selected legend entries, hide interactive checkbox controls/instructions, and preserve the exact selections, model, language/level, dialog, notes/quiz, focus, scroll and disclosure state through consecutive prints. Verify every individual current and arbitrary combinations (including all/none), series and capacitor loads, duplicate-quantity synchronization, missing-branch return, all four levels, all three languages and both themes, ordinary/expanded narrow/portrait/wide views, live firing-angle changes, failure/recovery, complete numerical/export preservation and actual rendered print output.

### 19.6 Plot controls and reading order

In 04–16, place each existing plot key or individual trace selector immediately below its own figure inside the same panel. Keep a shared cycle, zoom, time or group control above the affected plots. Put a short local reading beside the matching key. A joint readout can follow the group if each symbol and unit clearly identifies its source. Check the reading order after a two-column layout stacks.

- Pair the name and symbol of each selectable curve with its matching line sample, pattern and color. Make the whole label usable by touch and retain keyboard focus. A selectable legend should replace a duplicate static key on screen. Preserve a static key for the visible traces on paper.
- Keep voltage, line current, branch current, device current and gate controls with their respective figures. Avoid a detached row of current checkboxes below a two-plot grid. Distinguish requested gates, applied gates, pole voltages and conducting devices. Show modulation references and carrier comparisons before the gate plots when they explain the pulses.
- In 16, put line-current checkboxes directly below **Line currents**, parallel to the voltage controls. When current fundamentals are displayed, the corresponding current choice controls both curves. Voltage fundamentals retain their own choices within enabled groups. Switched-waveform readings must be clearly identified. Preserve separate star and delta voltage selections, including a deliberate empty selection. Include phase, line or branch references in labels and explanations. Start with phase voltages in star and branch voltages in delta. Limit the voltage show-all and hide-all actions to currently available traces. Show the separate branch-current plot and its controls only in delta.
- An empty display is a valid viewing choice. Keep the selection controls available, show a localized prompt and omit misleading cursor values. Changing visibility must not change the solution, numerical exports, scored work or the enabled controls for unrelated quantities. In rectifier spectra distinguish the DC bar from the count of subsequent harmonic bars.
- Verify repeated and coincident quantities, hidden fundamentals, disabled groups, a connection change and return, resizing, language changes, expanded plots, printing and restoration. Keep selected trace keys, patterns, polarity, units and symbols legible in grayscale.

---

## 20. Physically meaningful circuit-state highlighting

Interactive schematics must reflect the **actual calculated state**.

Do not infer physical behavior solely from device conduction.

For example, do not say that a capacitor is charging merely because a diode is conducting. Use the actual sign of capacitor current or power.

Diagram labels, metrics, and explanations must agree with one another.

Trace a complete closed current path segment by segment. Emphasize conducting wires and devices against muted inactive wiring with both contrast and stroke weight. Preserve the current direction and distinguish the sign of instantaneous power from the sign of average power. Keep gate commands visible even when the device is blocked. Do not light an entire rail or an unrelated branch merely because the same node is energized.

Show real junctions with clear dots and nonconnected crossings with unambiguous routing or wire jumps. Omit a standing sentence explaining ordinary wire jumps. Check diode orientation and transistor symbols, including visible arrowheads, at fitted and enlarged sizes. Distinguish no current, a suppressed pulse, freewheeling, a floating conductor and an invalid result. Near a transition check the state immediately before, at the documented event side and immediately after it. Use the same convention in highlights, readouts, animations and event rows.

---

### 20.1 Three-phase AC source symbols and neutral references

Make the electrical meaning of a source symbol explicit. When showing the equivalent balanced star-connected source used by these bridge laboratories, draw three distinguishable AC source circles with their actual common point N. Identify phase-to-neutral voltages v_U, v_V and v_W and the three outgoing terminals U, V and W. In a three-wire bridge, N remains internal: do not draw a fourth neutral lead to the bridge or load. Avoid an isolated N with a disconnected decorative stroke. Neutral is not a ground symbol. A different modeled source connection, such as delta, must be drawn and described according to that model rather than silently changed to a physical star connection.

Include a concise EN/ES/GL caption explaining the sine-wave source circles, N as the internal star point/phase-voltage reference and the absence of an external neutral connection. Include that explanation in the accessible circuit description. A three-phase half-wave laboratory has a different circuit requirement: its neutral return must be visibly connected from source to load. Distinguish that real return path from the bridge's internal reference. Keep instantaneous phase voltages and line-voltage differences consistent with the existing notation and amplitude convention.

Changing the drawing must preserve phase sequence, terminal assignments, bridge junctions/crossing hops, device numbering, SCR gate-to-cathode returns and all numerical results. Source phase highlighting must follow actual phase current; any explicitly drawn internal neutral segments must reflect the relevant KCL currents, while no external neutral current is invented for a three-wire bridge. Verify the drawing in all languages, both themes, readable/fit views, narrow/portrait/wide layouts and print output, together with exact numerical/export preservation and restoration of student work and display choices.

---

## 21. Internal consistency checks

Where feasible, add checks such as KCL, KVL, power balance, energy balance, Parseval identity, RMS identities, switching-boundary continuity, and model residuals.

These checks are for detecting implementation problems.

A warning or residual check does **not** make an incorrect model acceptable.

Do not silently present materially inconsistent results as valid.

For switching rectifiers, check more than algebraic KCL/KVL and average power. Independently evaluate constitutive laws such as `v_L = L di_L/dt` and `i_C = C dv_C/dt`, diode conducting/blocked conditions, instantaneous power balance, and periodic stored-energy balance. Do not define a residual using the same assignment that generated the quantity and treat that tautology as independent physical evidence. Evaluate derivatives within each smooth interval and use one-sided limits at events.

Under the finite-excitation, non-impulsive models used by these laboratories, inductor current and capacitor voltage must remain continuous at switching. Source-phase currents, diode currents, or unfiltered output voltages may jump where the physical model permits; identify which state is continuous instead of demanding continuity of every trace. Check both sides of each event, including phase commutation, start/end of conduction, and a periodic boundary. A model deliberately containing ideal impulses must state and validate its different assumptions.

Use physically scaled residuals, documented absolute/relative tolerances, and independent references. Check the actual displayed and exported waveform as well as internal solver values. A small periodic energy residual or a valid average output does not establish that every instantaneous voltage/current or conduction regime is correct.

---

## 22. Numerical robustness

Treat numerical implementation as an engineering problem, not merely an algebraic transcription.

Pay particular attention to root finding, bracketing, exact threshold values, nearly equal quantities, catastrophic cancellation, very small or large exponentials, switching boundaries, discontinuities, very small or large time constants, zero-current cases, and zero-voltage cases.

Verify that root-finding intervals actually bracket a root.

Use numerically stable equivalent formulas when needed.

A clean JavaScript console is **not evidence that the physical model is correct**.

### 22.1 Analytically justified switching brackets

At known physical thresholds, preserve the analytically determined sign of the root residual. A cancellation such as `V_m*sin(asin(V_drop/V_m)) - V_drop` must not decide whether a switching root is bracketed. Use a stable equivalent formulation and explicitly justified endpoint values; do not repair a genuinely invalid interval by blindly accepting an endpoint, increasing an arbitrary tolerance, or clipping the solution. Check finite endpoint/interior values, compare signs without relying on products that may underflow, and retain the correct repetition interval of the modeled waveform. Test small and large time constants, nonzero diode drops, near-threshold headroom, exact endpoints, and any previously failing parameter set against an independent reference.

### 22.2 No stale results after a failed calculation

Treat each parameter-to-result update as one validated transaction. If calculation or result rendering fails, do **not** continue presenting the previous operating point as though it describes the current controls. Remove or explicitly invalidate all affected numerical readouts, traces, computed circuit-state highlights, and dynamic explanations; show a concise, visible, localized and accessible error notice. Distinguish calculation failure from a physically valid zero/no-conduction state. Do not expose technical stack traces as teaching content.

Distinguish a pending text edit from a failed solution. In 07–08 an incomplete or rejected entry can leave the last committed result on screen until the field is corrected or restored on leaving it. Keep the distinction visible. In 09–13 flag invalid input and block use of affected results until repaired. Keep the correction route available and disable an invalid field's linked slider. An invalid probe entry alone must not replace a valid operating point. Reject late solver replies for obsolete inputs and prevent preview, print or export from mixing two operating points.

Keep recovery controls and language selection functional. Stop animation and block numerical export, Play, and the application's Print action while the computed state is invalid. Browser-initiated printing must still display the error and must not include stale calculated results. Protect cursor, resize, theme, language, export, animation, and print handlers from using a missing/invalid model. A later successful calculation must restore normal output and actions without losing student work or valid interface choices. Also make rejected input values explicit so that a control showing an invalid entry is not silently presented as a validated operating point.

Test both the real numerical regression case and a deliberately injected calculation failure followed by recovery, in EN/ES/GL, including cursor movement, resizing, language changes, export, native print events, and return to a valid preset. Do not regard a warning alone as a repair of an incorrect numerical model.

---

### 22.3 Small time constants, cancellation, and physical limits

Keep the full supported input range physically and numerically valid. Use stable equivalent expressions for differences of nearly equal values, small exponential arguments, periodic exponential boundary conditions, and switching residuals; `expm1`, `log1p`, factored expressions, or a justified asymptotic expansion may be appropriate. For small ripple, integrate a centered variance or another stable equivalent instead of subtracting nearly equal mean-square quantities without an error analysis.

Very small positive inductance must approach the correct R/RE limit while retaining the correct conducting and blocked intervals, output voltage, and inductor voltage. Do not classify a regime as continuous and then clip a negative current to zero while leaving its voltage/state equations unchanged. Likewise, a capacitor regime must satisfy its diode-current and voltage conditions on both sides of the critical time constant. Roots and regime selection must remain stable at rounded thresholds and at neighboring representable values.

Do not conceal a solver defect by imposing an arbitrary minimum L or C, snapping a valid small value to zero, increasing acceptance tolerances, suppressing a failed check, or adding an unjustified physical model approximation. An approximation or range restriction requires a physical justification, explicit scope, and independent validation; preserve requested/supported ranges unless the user authorizes a substantive model change. Any bounded roundoff correction must be justified by an error bound and must not erase a physically meaningful small result or select the wrong switching regime.

---

### 22.4 Complete repeating patterns and operating-state selection

The supply voltage period, scheduled firing-slot interval, output-state period and source-current pattern period are distinct. An ideal controlled capacitor filter with a narrow gate can settle into a pattern with missed windows and more than one firing slot. Do not reject such a state merely because a one-slot fixed point does not exist, and do not stretch a one-cycle waveform or force source DC to zero to conceal it. Follow a correctly derived physical switching/state map, discover a candidate repeat, and verify closure of capacitor/inductor state together with source-phase/device identity over the complete pattern. Keep the alignment/parity reached from the stated initial condition; arbitrarily assigning a detected capacitor state to phase U can choose a different bridge DC sign. Average and integrate every current, power, harmonic projection and device stress over the verified complete source-current pattern. Exports must cover that same interval and retain exact left/right event limits. Use shared canonical coordinates for an interval end and the following start, including period wrapping; independent floating-point additions must not create duplicate switching events or a spurious state at a seam. Actual capacitor voltage remains continuous across missed windows and at the full-pattern seam.

Show a concise translated pattern indication when it differs from one scheduled slot: output period, number of slots, complete source-current period and number of supply cycles. Scale voltage/current/device/gate/power plots and their shared cursor to that complete interval. Preserve the live α controls, line-voltage choice and individual current visibility. Nominal `f`, `2f`, `3f`, `6f` pulse counts describe successful symmetric scheduling; they are not guaranteed observed charging/ripple frequencies. Label longer-pattern spectra in Hz and apply Section 17.4 to the supply-frequency distortion reference.

An RLE converter may admit both a zero-current blocked state reachable from rest and an established continuous-current state retained from previous operation. A periodic reference initialized from zero does not disprove the latter, and an analytical continuous candidate does not prove startup reachability. Where both are verified, expose an explicit translated state selector and explain the physical initial-current requirement. Default the series-load choice to from rest; retain the other state only when its continuity, positivity and periodic closure are established. Record the selected state in CSV and print output when this distinct-state choice applies. Ordinary verified periodic operation must not be mislabeled as an established continuous-current initial condition, especially for R, discontinuous or capacitor-filter cases. This selector is not a startup-transient simulation. Do not imply that every capacitor periodic fixed point is the unique state reached from a discharged capacitor; describe the actual selection/discovery method.

A finite search or integration guard is a computational resource constraint, not a physical nonexistence theorem. If closure or convergence cannot be verified, report that precise limitation, clear stale results, and leave the independent quiz/journal usable. Do not display an unverified final iterate, silently raise tolerances, or impose a minimum L/C. Retain diagnostic evidence and a reproducible case for further verification.

---

## 23. Mandatory self-assessment in every laboratory

Include a complete, working quiz in every laboratory before delivery, including new short refresher resources. The quiz must cover the laboratory’s central concepts and realistic misconceptions, with sufficient breadth for its actual teaching scope; do not use a token question solely to satisfy presence. Question count and progression should suit the topic rather than an arbitrary suite-wide quota. Audit every delivered laboratory for an actual rendered, answerable bank; a navigation-only index is excluded.

Each question must have a self-contained statement, fixed authored A–D alternatives, one correct answer unless a clearly labeled alternative format is explicitly requested, and an independently checked answer and explanation. Conditions must distinguish source/output/branch currents, phase and line voltage, peak and RMS, ideal and nonideal models, and operating regime wherever these affect the answer. State fixed question conditions so changing live controls cannot silently invalidate its answer. Numerical alternatives and answer keys must be verified independently of the quiz’s own grading code.

For laboratories with difficulty levels, provide suitable questions as concepts become available, retain earlier accessible questions, and preserve all answers/history when changing level. Introductory questions must be accessible on the first level. A standalone conceptual quiz must remain separate from numerical-result invalidation; a failed circuit calculation must not erase quiz work or present stale numerical results as valid quiz evidence.

Build plausible distractors around common misunderstandings. After checking, explain the correct answer and the specific error in any selected distractor. Where useful, let students expand other explanations separately.

Avoid accidental clues from option length, uniquely qualified wording, grammar, unusual terminology, or predictable answer-position patterns.

For every available scoring mode distinguish a pending choice from a graded attempt. Where retries and solution reveals exist, preserve the difference between the first independent check, a later check and a solution viewed before attempting. See Section 23.6.

The complete quiz and all feedback must work equivalently in English, Spanish, and Galician. Use accessible grouped options and keyboard controls; announce feedback and missing-selection messages without relying on color. Explicit next/previous-question actions must place keyboard focus on the new statement and keep it visible beneath any sticky controls; do not leave the question above the viewport after a long explanation. Preserve semantic choices, grades, reveal state, written reasoning, and open feedback explanations through repeated language changes, parameter resets, theme changes, and printing.

Explain that answers and notes are saved locally when storage is available, with an explicit current-visit fallback after a failure. Persistent student-work storage is required in all sixteen laboratories under the user authorization recorded in Section 2. Use stable laboratory-specific keys and validate restored data; preserve existing compatible storage contracts and handle blocked, full, corrupt and incompatible records without losing recoverable work. Provide a UTF-8 work export when answers or reasoning are recorded, and a separate localized confirmation before erasing that work. Preserve the interface-language preference. Apply Sections 7.2–7.3 to at-risk work and Section 26 to printed questions/optional solutions and exact restoration.

---

### 23.1 Fixed option order and safe migration

Use an **authored, fixed A–D order** for each question in every laboratory. The same question and bank revision must show the same option-to-letter mapping for every learner and in English, Spanish, and Galician. Do not shuffle options at startup, on reopening, on retry, when changing language or learning level, when resetting the quiz, or when printing/exporting. Questions and pedagogical progression need not be identical across laboratories.

For alternatives expressing **one comparable numerical quantity**, use an authored ascending order where it improves comprehension. Compare physical values in consistent units (including signs, prefixes and equivalent fractions/radicals), not formatted strings. Threshold alternatives with the same inequality direction can be ordered by their threshold. Preserve a justified logical order for conceptual options. Comparable pairs that describe the same two named quantities in every option may be ordered by the first quantity and then by the second to resolve ties, using the order of quantities stated in the question. This is a comparison order, not a weighted scalar score. Do not impose an arbitrary ranking across unrelated dimensions, sign combinations or alternative physical explanations; an option with intentionally incorrect units is not numerically comparable with a valid quantity.

Distribute correct-answer positions reasonably evenly across each bank without an obvious repeating sequence. Numerical/semantic clarity takes priority over an exact letter quota. Where useful, restore a reasonable distribution by reordering other conceptual questions that have no intrinsic order, without changing their wording, correctness, plausibility, or pedagogical progression. For a four-option bank whose size is not a multiple of four, counts may differ by one. Never change a correct answer, numerical value or distractor merely to meet a letter quota. The chosen order remains fixed across learners and languages, including after a numerical-order revision.

Keep stable **semantic option identities separate from displayed positions**. When migrating an older shuffled questionnaire, preserve the chosen option, its correctness, first-attempt/retry/reveal records, timestamps, notes, and other work. Apply the new authored display order without interpreting an old semantic option index as a letter. If legacy data use displayed positions, map through the saved old order before assigning the new letters. Retain the old order or original letters for historical interpretation where available; identify any letter change in migrated records and exports rather than silently relabeling history. Support successive order changes, not just one migration: retain the actual displayed letter of each recorded attempt (and of a saved selection where known), including attempts made after an earlier migration. Never label all historical attempts using the earliest permutation alone. If a prior letter cannot be recovered from valid evidence, leave it unknown rather than inventing it. Do not rewrite letter references in student-authored notes. Record question-bank and display-policy changes in technical provenance, without a public version badge.

Screen options, checked selections, feedback, printed handouts, exported records, and the teacher's answer key must use the same fixed mapping. Test clean storage, legacy shuffled records, corrupt/missing saved order, reopening, reset, all languages, print restoration, and correct/incorrect/revealed-before-attempt cases.

### 23.2 Distractors must not reveal their role through wording

Audit options comparatively, not just individually. Avoid a pattern in which only incorrect choices contain absolute qualifiers such as “always”, “necessarily”, “must”, or “automatically”, while the correct option alone is cautiously qualified or substantially more detailed. Rephrase the actual misconception in neutral, parallel language and update its explanation consistently in all three languages. Do not remove a scientifically necessary condition or ban every absolute word regardless of meaning.

Keep each question self-contained and avoid stating its answer in the stem. Preserve the underlying technical concept and the identity/correctness of each option when a wording-only revision is intended; document any genuinely substantive change separately.

Treat uniquely-longest-option counts as review flags, not automatic failures or a requirement for identical lengths. Review conspicuous cues in each language while retaining scientifically necessary conditions. A stem must ask for quantities actually represented in its choices; place related teaching extensions in the explanation if they are not being selected.

Independently derive the numerical result of each stated distractor misconception, not just the correct result. Feedback must diagnose the operation that actually produces that option; for example, using RMS instead of mean in constant-E power, or integrating a half-sine only from alpha to pi − alpha. A physically different distractor requires the question/option revision and history preservation in Section 23.4. Localizing decimals or clarifying an unchanged physical meaning does not by itself change answer identities.

---

### 23.3 Shared fundamentals and circuit-specific applications

Every rectifier laboratory must stand alone. Retain applicable fundamentals rather than replacing the bank with topology trivia. Share learning objectives across the suite; instantiate questions in each circuit's actual paths, firing sequence, current references, losses, source waveform and regime. Useful stable objective identifiers include `rect.mean-voltage`, `rect.firing-reference`, `rect.latching`, `rect.gate-eligibility`, `rect.conduction-path`, `rect.branch-current`, `rect.capacitor-state`, `rect.power-balance`, `rect.device-current`, `rect.charging-loss`, `rect.source-distortion`, `rect.source-power-factor`, `rect.formula-scope`, `rect.energy-flow`, `rect.model-scope`, `rect.complete-pattern`, `rect.operating-state` and `rect.device-stress`. Only applicable objectives belong in a given bank: a diode lab need not ask SCR latching, and a laboratory without a capacitor need not invent capacitor questions. Each bank item must identify its objective(s) and stable question/semantic-option identities in its data or assessment manifest.

Audit a coverage matrix linking laboratory, objective and question. Missing central fundamentals require correction or a documented applicability reason. Include topology features such as neutral return versus a three-wire bridge, single-path versus paired triggering, shared-device retriggering in six-SCR bridges, actual device-current sharing, capacitor charging and characteristic source harmonics. State ideal-device assumptions, peak/RMS and phase/line conventions, reference directions, continuous/discontinuous regime, successful firings and averaging period whenever they affect the answer. Half-wave freewheeling device means must sum to output mean; under an explicitly flat continuous load current the source duty is `(π − α)/(2π)`, not unity. Blocking-voltage formulas require a specified load/circuit state; a half-wave charged capacitor can nearly double peak reverse stress relative to R. A floating bridge's individual blocking voltages require a defined common-mode/leakage model.

Repetition can be valuable retrieval practice. A small number of deliberately shared definitional questions (for example THD or PF decomposition) is acceptable. Flag unintentional verbatim templates and identical numbers/options/key sequences for review; do not ban shared concepts, wording by keywords, or correct answers that coincide across topologies. Merely prefixing an identical generic item with a topology name is insufficient adaptation. Questions about card placement or file-navigation conventions should not displace electrical fundamentals. Prefer physical branch-current/heating questions and matched-circuit limiting cases. Beyond-model questions must say so, for example source-inductance overlap and its output-voltage loss. A self-contained contrast question can supply the facts about the other circuit in its stem.

There is no mandatory common-core/topology percentage or question quota. A roughly even mixture can aid initial drafting, but objective coverage, conceptual progression and meaningful practice govern acceptance. Do not force every topology to give a different answer to every common concept. Review wording and all distractor feedback comparatively in EN/ES/GL, then independently recalculate numerical alternatives and formula ranges. A correct option should not repeatedly be the uniquely longer or cautiously qualified answer.

The RMS refresher must assess the distinct waveforms it teaches, including half-sine, signed/bipolar currents, DC plus zero-mean ripple and resistive heating. The Fourier laboratory must assess source versus output current for the added R-load rectifier examples, including single-phase bridge pure-sine source current, three-phase half-wave phase DC, six-pulse source harmonics and finite-series versus complete-reference distinctions. Quiz presence alone is insufficient evidence of that coverage.

### 23.4 Substantive question revisions and retained student work

A changed circuit premise, numerical case, options' physical meanings or answer requires a new question identity/revision. Stable objective identifiers remain shared. Do not regrade an earlier answer against a changed question while retaining its old ID. Preserve prior bank snapshots with original question text, semantic choices, grading, reveal state, timestamps and recoverable displayed letters. Archive unmatched stored records rather than discarding them on the next save. Keep student-authored notes literally unchanged; exclude archived questions from current-bank first-attempt scores. Make earlier work accessible in a clearly labeled disclosure and include it in readable work exports; preserve raw unknown records if their original question text is unavailable. If a previous saved JSON record is unreadable or uses an unrecognized schema, preserve its original string before the first new save, show a concise translated recovery notice, and include that string in the work export. Do not silently overwrite the only recoverable evidence. The separate confirmed erase action may clear both current and archived work. Preserve all of this through language/level/reset/print/reopen operations, including successive bank changes, blocked storage and malformed saved data. Presentation-only letter revisions continue to follow Section 23.1.

At each level, check the load menu against every available assessment and guided case, including print. Use the conditions stated in each question independently of current settings. Keep the question identity when filtering the bank by level. If a level hides a question, restore it when possible unless the learner has moved on. Score the available questions on screen and retain work from all levels for export.

Audit the current question bank by its explicit identifier (for example, `pe-assessment-bank` where that bank format is used), not by the last question-like JSON block in the HTML. Audit archived banks separately for preservation and integrity. Their original wording and decimal separators must not be reported as defects in the current interface. Verification must remain correct if the active and historical script blocks change order.

### 23.5 Quiz availability by level

For 01–05 the full active banks contain 28, 24, 8, 10 and 12 questions respectively. The filters in 01–02 may narrow a chapter quiz. Lab 03 checks answers in place. The four views in 05 do not filter the bank. See Section 11.2 for first access.

The following counts are **cumulative active questions** in the reference collection. They describe the current banks, not quotas for a future laboratory. Archived questions are excluded. Compare the actual IDs and available learning material as well as the counts.

Read each row in the order **Essentials → Intermediate → Extended → Advanced**.

| Lab | Active questions at each level |
|---|---|
| 06 | 3 → 5 → 6 → 8 |
| 07 | 3 → 6 → 7 → 8 |
| 08 | 4 → 8 → 12 → 16 |
| 09 | 4 → 8 → 12 → 16 |
| 10 | 3 → 8 → 12 → 16 |
| 11 | 3 → 8 → 12 → 16 |
| 12 | 4 → 8 → 12 → 16 |
| 13 | 4 → 8 → 12 → 16 |
| 14 | 3 → 8 → 12 → 15 |
| 15 | 4 → 10 → 15 → 20 |
| 16 | 7 → 14 → 21 → 28 |

Lab 16 starts with seven questions and adds seven at each subsequent level.

The current total is 257 distinct questions across the course. There are 82 in 01–05, 112 in 06–13 and 63 in 14–16. If the bank changes intentionally, update the inventory, first-availability mapping, translations, printed keys, recovery information, instructor guide and associated tests together.

At the first appearance of each question, match every required load, method, measurement, setting, formula, reference direction and supporting explanation to the available controls and lessons. Test the actual review destination from default and other operating points. A folded but reachable lesson qualifies. A disabled future-level feature does not. A theoretical comparison beyond the simulator must say so and must not ask the learner to select a nonexistent option.

- In 06–13 assume ideal devices and a disconnected freewheeling branch unless the question specifies otherwise. In 14–16 assume zero added dead time unless stated. State these defaults briefly in the quiz. Keep scenario-specific assumptions next to the question. The current live circuit must not silently change a fixed-condition answer.
- Essentials tasks in 06–13 may require R and RL. Introduce RE, RLE, R‖C and forward-drop experiments from Intermediate. In particular keep RE questions in 10 and 11 at Intermediate or later. A setting retained after a level change does not authorize an earlier question about it. In 14–16 the same rule applies to added dead time.
- Check every guided case and preset against the same availability map, including the Advanced return-of-power cases in 11–13. A method being selectable does not by itself establish that its theory has been taught.
- Retain the distinction between phase-current and diode-current THD in 09. Preserve historical attempts at the replaced capacitor question in 11. Check the reasoning behind each numerical alternative, including the 47.75 V distractor in 13. Recheck signs, units, rounding and stated operating conditions independently of the grading key.

### 23.6 Assessment and review

**Choosing and checking.** Keep the full label selectable and allow long alternatives to wrap. Indicate the question, total available, pending selection and recorded status without relying on color. Checking with no selection gives an accessible prompt and records no attempt. Selecting or revisiting an option must not grade it. A new selection or retry must clear stale feedback and any previous answer highlight. Keep earlier records accessible.

**Scoring.** In 04 and 06–16 keep the current response, first-try performance and solutions viewed first distinct. Count a question as independently attempted if its first recorded grading action was a check of a selected answer. The first-try denominator is the number of such questions, and the numerator is the number correct on that check. Report reveal-first separately. A later retry or reveal must not rewrite the first action. With no independent attempts, avoid a misleading percentage. Keep the simpler topic-specific checking behavior in 01–03 and 05.

**Changing levels.** Recalculate the on-screen totals from available questions. Retain all underlying work for export. Track the current and temporarily unavailable questions by stable identity, including in Lab 16 where visible positions can change. If a level hides the active question, store its identity and restore it when eligible unless the student explicitly chose another. Keep a still-available question selected. Moving between levels or opening an explanation must not create an attempt.

**Reviewing a concept.** In 01–02 and 04–16 route review to the corresponding lesson, circuit, formula or example. In 03 give the relevant calculation feedback in place. Open only the required content. Keep **Return to question** visible and operable. If a level change would hide the reviewed lesson in 06–16, keep the return control by the level controls. In the inverters also cover manually folding the reviewed lesson and rebuilding it after changing language.

**Returning.** Restore the original level and question, open its assessment, restore the relevant disclosure choices and bring the return destination into view with logical focus. Preserve the student's current language, choices, grade, history, notes and intentional edits. Avoid resetting the live model. Keep review navigation separate from an explicit action to prepare an experiment. A view change in 05 for review must preserve the probes and cursor.

**Clearing work.** Distinguish clearing a selection, retrying a question, resetting physical parameters and erasing a work record. Destructive erasure requires separate confirmation. A failed erase must leave recoverable work visible with an accurate message. Preserve the language preference.

---

## 24. Student journals

Where useful, provide journal fields for prediction, observation, and explanation/conclusion.

Student-entered text must remain untouched when switching language.

Save available journal fields locally when browser storage is available, explain the actual save/failure state and provide export functionality. A laboratory without a journal need not invent one; it must preserve the notes and assessment work it actually offers. Save student text literally, including accents, line breaks and option-letter wording.

---

## 25. Exported data

Provide CSV export where numerical data are genuinely useful.

Clearly document separator, decimal convention, units, column definitions, sample timing, and whether sampling is uniform or event-enhanced.

Preserve stable machine-readable field names across versions where practical.

Human-readable metadata may be localized.

If an export schema changes, document the change.

Every data or work export must identify the **HTML that produced it**, not merely the export date alone. Record a stable laboratory identifier, unique HTML release identifier, export-provenance schema, and export time in UTC. Do not include a public laboratory version number. Put these in the existing metadata area of a CSV, or in a short localized provenance header for human-readable TXT exports. Preserve the pre-existing numeric tables and student-entered text exactly. Keep machine-readable keys stable across languages; do not put rich-text markup into CSV/TXT content.

Export filenames must distinguish originating HTML revisions and repeated exports. Include a descriptive laboratory/output name, a release-derived token, and a UTC timestamp; add a sequence or equivalent discriminator for repeated exports made within the same timestamp resolution. A non-public release identifier in technical export metadata is allowed: this is separate from the prohibition on showing internal codes in the normal student interface. The package manifest must map the complete release identifier to the SHA-256 hash of the corresponding HTML.

Verify both the filename and embedded provenance. Do not claim byte-identical export files when provenance intentionally changed; instead compare the existing numerical records and student work after excluding only the documented metadata additions.

For event-enhanced switching exports, sample the exact event angle/time and, where needed, store left and right limits at the same abscissa with an explicit side marker. Do not simulate a jump using arbitrary time offsets, false sloping segments, or shifted stored-state values. Preserve an established schema unless a deliberate, documented migration is needed. Explain legacy R/S/T column names as U/V/W display aliases and retain the original numerical units and branch definitions.

A genuinely new three-phase export schema without compatibility obligations must use U/V/W phase-current identities and separately identify resistor-branch and complete-output currents. Do not copy ambiguous `phase_R_current_A`, `phase_S_current_A` or `phase_T_current_A` names merely because a template uses them. Preserve and document historical aliases when revising an established schema; a display-notation change alone is not a schema migration.

Inspect an actual downloaded file from each language, not only the export function. Check numerical equivalence across languages, embedded definitions and units, complete-period mean/RMS interpretation, switching-side order, stored-state continuity, and KCL/power identities. Language, spectrum display settings, disclosure choices, diagram scale, current-curve visibility, optional line-voltage display and device-view selection must not change the numerical waveform or filter the complete documented numerical export. Hidden plot curves remain available in the existing data schema; a view control must not add, remove or reinterpret numerical columns. A deliberate numerical repair may change erroneous values; document and independently validate those corrections rather than claiming equivalence to the defective result.

### 25.1 Export choices in the reference collection

Preserve the following destinations and order. The displayed action should identify the content and file type in the selected language. Numerical data come first when the header offers both formats. Keep a working text export for recoverable student work when calculations fail.

| Lab | Numerical CSV | Work TXT |
|---|---|---|
| 01 | No numerical CSV | Work and selected model summaries |
| 02 | Local export in each of 14 models, separate from the header | Work and model settings |
| 03 | Results are included in TXT | Work, settings and results, with notes and answers recoverable on failure |
| 04 | Fourier model | Self-assessment and reasoning |
| 05 | Waveform, also available near the voltage table and at the end | Work and current settings |
| 06 | Waveforms, then metrics as separate CSV files | Self-assessment and reasoning |
| 07–13 | Combined data | Self-assessment and reasoning |
| 14–16 | Data including settings, metrics, waveforms, harmonics and switching events | Work including journal and assessment |

Preserve the distinction between **Export my work** and **Export self-assessment**. Keep the local self-assessment export where provided. Retain the full recorded work across levels, including explanations written by the student and recoverable earlier records. A TXT record is for reading. Do not promise session import or automatic synchronization between browsers, origins or devices.

Lab 04 uses a semicolon field separator with the displayed decimal convention. Other existing CSV files use commas between fields and a decimal point. Preserve established technical names, units, missing-value codes, undefined states, distinct event sides and the complete numerical channel set, including hidden traces. See Sections 17.3 and 22.4. Never infer an average by counting nonuniform samples equally.

In 06–13 distinguish the selected load, enabled device options and effective parameters. A retained input value for a disabled option is not a physical voltage drop. In 14–16 check the load against `L_mH`, including zero. In 16 distinguish connection, requested and applied gates, added delay and unavailable absolute potentials. For undefined absolute or common-mode voltages in floating states, keep the literal `undefined` in the Lab 15 CSV and an empty field in Lab 16. Test each against a defined zero. Never substitute zero for an indeterminate voltage.

---

## 26. Print / PDF

Design print output intentionally.

Print rules should use a light background, remove unnecessary interactive controls, preserve readable equations and plots, avoid isolated section headings and unnecessary blank pages, expand explanations intended to form part of the handout, and preserve student notes where appropriate.

For long quizzes, consider an option to omit distractor explanations while retaining questions, answer choices, and correct-answer explanations.

For a laboratory with difficulty levels, the default handout contains the selected level and its available earlier-level material. Temporarily expand the available major teaching groups and nested explanations intended for that handout, even if they were folded on screen. Do not expose higher-level material excluded by the selected level. Follow any explicit chapter or all-content print selection. For a fixed handout use the table below. In particular, 01–02 print all chapters regardless of the one on screen. Hide disclosure arrows and screen focus outlines in print; do not make the print layout depend on a learner having opened each block first.

Apply these specific scopes to the reference laboratories.

| Labs | Material to include even when the screen section is folded |
|---|---|
| 01–02 | All chapters, including self-assessment and applicable technical notes |
| 03 | All eight questions in two groups of four. Always include options A–D, the recorded choice or pending status, correct letter and explanation. There is no solution switch. |
| 04 | Current Fourier model, relevant calculations and assessment |
| 05 | All four measurement views and all twelve questions, even on a fresh opening |
| 06–13 | Selected and earlier available teaching content, current circuit and settings, selected plots and the eligible quiz |
| 14–16 | Selected and earlier material, actual load and connection where applicable, observation, model summary, equations, numerical qualifications, limits, technical references, journal and eligible quiz |

Respect the actual solution and distractor options in each lab. Include the conditions that make each answer valid. Omit temporary phone readings, navigation menus, focus markers, hidden future activities and interactive-only instructions. A worksheet is a snapshot. Use TXT to retain the work history across levels.

Handle repeated print-media transitions without replacing the original screen snapshot. Test a folded and an expanded starting state, both successful printing and cancellation where observable, and a delayed calculation. On return verify the first subsequent change of level as well as the immediate screen. A transient print state must not leak into level memory or saved work.

Expanding teaching content for print does not select hidden waveform curves. Preserve the chosen current curves, optional line voltages and device view under Sections 19.3–19.5, together with their applicable legends, units and definitions. Hide interactive view controls and their screen instructions while retaining the selected plot content or localized empty-view message. Plot visibility does not change the calculated metric cards or the selected-level analysis included in the handout.

After printing, restore the exact screen state: major and nested disclosure choices (including remembered level choices), selected level/chapter/language/load, parameters, notes and quiz selections/history, selected current/line-voltage/device views, expanded-waveform open/closed state, focus, page scroll, independent parameter-panel and expanded-view scroll positions, linked cursor, animation running/paused state, and manual diagram scale. Print expansion must not overwrite the learner's choices or be stored as a new preference. Restore state after both completed and canceled print actions. Cover the application's Print button and browser-initiated printing; when the model is invalid, apply Section 22.2 instead of printing stale results.

Allow long student-note wrappers and their text to fragment naturally across pages. Do not apply an unconditional `break-inside: avoid` to notes taller than a page: it can create a trailing blank page even when every note line and the credit are present. Keep only brief final blocks together, and verify the entire PDF, including its actual last page, with substantial multi-page notes. Repair the HTML/CSS rather than deleting blank PDF pages after export.

Retain the common course/institution identity and final credits in print, along with useful readable URLs for technical references. Let long definitions, references, and the final footer flow naturally across pages; do not wrap the entire document tail in an unbreakable container that creates large gaps, blank pages, or clipping. Keep a heading with useful following content and avoid a page containing only a short notation line. Keep a compact comparison, phase or device table together, including its header and body, when the entire table fits on a page; a two-row comparison should not be split merely because one row fits at the previous page end. Long tables must remain able to paginate with readable repeated headers. Preserve a pedagogically intended fresh page for a worksheet where appropriate.

Verify complete PDF output separately in English, Spanish, and Galician. For difficulty-based laboratories, cover every available level in all three languages, plus representative load-dependent printouts such as R, R‖C, and RLE where supported. Inspect rendered pages, page margins, equations, plots, selected-level content, and final credit placement; text extraction alone is insufficient for visual defects. Recheck the screen after printing.

---

## 27. Reset behavior

A global reset should reset laboratory parameters but must not silently erase student notes, quiz history, saved work, or the persistent interface-language preference.

Destructive removal of personal work must be a separate, clearly labeled operation and should normally require confirmation. Erasing notes, quiz history, or saved student work must not erase the persistent interface-language preference unless the user invokes a separately labeled action that explicitly resets interface preferences.

Local reset buttons should affect only their associated section/model.

A parameter reset is separate from an interface-view reset. Preserve current-visit disclosure, current-curve and line-voltage choices and the ordinary/expanded waveform view as required by Sections 6.2, 11.1–11.3 and 19.3–19.6. If the reset removes a modeled device or branch, follow the documented absent-device/branch behavior rather than retaining stale curves or enabling an unavailable choice. Do not add permanent storage for these display choices.

For 06–13 distinguish general reset, the two matched series comparisons, a dedicated example and a return to Essentials. They have different effects under Sections 7.4 and 14.2. For 14–16 a parameter reset restores the default RL case, zero added delay and the initial switching pattern. In 16 it restores floating star. A language change, a print operation or selecting another learning level must not act as that reset. Check both the visible controls and the recomputed operating point.

---

## 28. Technical references

Where external technical claims need support, prefer manufacturer application notes, manufacturer datasheets, standards, and authoritative technical documentation.

Official titles may remain in their original language.

Explanatory surrounding text should be localized.

The laboratory must remain useful offline even if the links cannot be opened.

In 14–16 use a modest **Technical references** disclosure with its own destination in Go to section. It opens initially at Essentials, starts folded on first entry to each later level and remembers the choice per level. Keep the additional reproduction details in 14–15 independently folded on first entry. Distinguish references from the model overview. Keep legal attribution and the final author credit in their prescribed locations even when reference material is folded.

---

## 29. Common footer and credits

Use one consistent localized **document-level footer** in every laboratory. Place it after the complete teaching content, all chapters/levels, investigations, quiz and printed solutions, technical references, and storage/export/erase notices. It must not be nested in a chapter, collapsible disclosure, sidebar, or a content column that can end before another column. A normal-flow footer after the entire main layout is preferred.

The **author, institution, and assistance-credit line is the last persistent text in the document**. Place the localized collection-version line immediately before it. A concise course/offline/local-storage note, where appropriate, precedes the version line. Follow Section 2 when omitting the removed connection and data-transmission notices. Keep these items together in a single footer, with consistent left alignment, system typography, spacing, and separation from the preceding content across all laboratories in the suite. Preserve each laboratory's overall page width and its localized names. On narrow screens the complete credit may wrap naturally; do not clip, truncate, or put it in a horizontally scrolling box.

Do not simulate final placement with `position: fixed`, `position: sticky`, viewport overlays, or large absolute offsets. The footer follows the content naturally. Transient status messages and invisible script/accessibility infrastructure are not footer content; they must not create another persistent block below the credits. In a short view, final means after all available content, not necessarily pinned to the physical bottom edge of the screen.

Use an explicit, consistent print page setup across the suite (currently A4 with 10 mm margins), avoiding browser-dependent zero-margin output.

For print/PDF, include the footer once at the end of the complete selected handout, after all expanded references and all printed quiz solutions. Keep its course note, collection version and credits together when possible, without forcing a new blank or footer-only page. Do not repeat these credits as a fixed running page footer. Verify that changing chapter, learning level, language, screen width, theme, disclosure state, or print/restoration does not move content after the author line.

### Final-footer regression checks

Check the actual DOM and rendered order, not only a CSS class name: exactly one document-level footer; one localized collection-version line immediately before a unique localized credit; the credit as its final child/text block; and no permanent teaching, reference, utility, or print-only content following it. Compare the common footer styles in EN, ES, and GL. Generate full printouts and verify that the last content block is the credit, including print-only content that does not appear on screen.

### English

**Author: Alejandro Gómez Yepes · University of Vigo · Developed with assistance from ChatGPT (OpenAI) and Claude (Anthropic)**

### Español

**Autor: Alejandro Gómez Yepes · Universidade de Vigo · Desarrollado con asistencia de ChatGPT (OpenAI) y Claude (Anthropic)**

### Galego

**Autor: Alejandro Gómez Yepes · Universidade de Vigo · Desenvolvido coa asistencia de ChatGPT (OpenAI) e Claude (Anthropic)**

Also indicate where appropriate that the resource is Power Electronics teaching material and is self-contained. Apply Section 2: omit the removed Internet-connection and data-transmission notices in EN, ES and GL, including printed footers, while retaining accurate local-storage explanations where relevant.

Show the public **collection version** once, immediately before the final localized author and institutional credits. Use these templates, replacing `{version}` with the exact `collection.version` value from the manifest, including a prerelease suffix when applicable:

- EN: `Collection version {version}`
- ES: `Versión de la colección {version}`
- GL: `Versión da colección {version}`

Use the same label and version in printed/PDF content. Keep the version line concise, in the normal footer flow and in the same typography as the course note. It identifies the collection or explicitly designated review build, rather than a separate software version for each laboratory. A version label alone does not establish publication. Internal revision identifiers, build codes and laboratory-revision dates remain absent from the normal interface and handouts. Bibliographic dates and document revisions may remain where they identify a cited source.

---

## 30. Public collection version and internal release tracking

The index and all laboratories in one collection or review build share one **collection version**, equal to `collection.version` in the package manifest. In a laboratory, show it only in the localized final footer described in Section 29, including print/PDF. The collection index and documentation may also display it in their introductory information. Do not add separate laboratory software-version badges or expose internal build identifiers in titles, headings, tooltips, accessible text or handouts. Question numbers, activity numbers, physical numerical values and student-authored version wording are unrelated and must be preserved.

Store the collection version in exactly one `<meta name="collection-version" content="{version}">` element in each HTML. Replace `{version}` with the actual manifest value. The metadata, rendered footer, index and manifest must agree; an archived release must also agree when that build has actually been published. Reuse stable HTML filenames so that links continue to resolve. A public collection version and an internal HTML release identifier serve different purposes: the former identifies the educational release as a whole; the latter distinguishes the exact bytes of one resource.

An internal, non-student-facing **release identifier** remains mandatory for traceability. Store it in HTML metadata and in the package manifest, not in the rendered page. Use `release-id` for the exact HTML identity; do not substitute the shared collection version for that identifier. Keep storage-schema and question-bank identifiers unchanged unless their own compatibility contract requires a change. Keep those technical identifiers out of learner-facing content, and never remove or rewrite the student's own notes to enforce this rule.

Each internal release identifier must refer to exactly one final HTML content. Record the actual final-file SHA-256 hash separately. A release label or truncated build token is not itself a full-file checksum. If content changes after verification, update the internal identifier and repeat the relevant checks before publishing. A corrected or extended published package receives a new collection version and preserves the preceding archived release. Use the exact version chosen for the release as a string throughout the archive. For a feature release use major and minor numbers. Add a patch number when publishing a subsequent correction. Keep the public comparison `1.0.1` → `1.1`. The two-part label `1.1` is intentional. Preserve all independent model, saved-work and export schema identifiers.

Use descriptive HTML filenames **without software/version-number suffixes**. The filename **may include syllabus/topic/unit numbering or an ordering prefix** when useful for course organization, while learner-facing content remains independent of that numbering. Do not confuse syllabus numbering with release numbering. Distribute each archived collection in a uniquely versioned package or directory, include a manifest, and preserve recoverable originals before authorized in-place edits. A stable basename does not mean its contents are unchanged.

When packaging multiple files, include the collection title and version, each exact filename, full current internal release identifier and final SHA-256 hash. The distributed manifest may record the verified published-baseline fingerprints for the public comparison. Preserve the actual immediate preparation sources, their exact hashes and detailed development lineage in the private audit; do not present the published baseline as an immediate parent when it was not. Also identify the exact requirements MD included in the package. Report unavailable source files or unfinished laboratories explicitly. The current version labels alone do not prove that a package has been published or archived. An authoring/project-source package that supplies this Markdown must include it in the expected filename set, payload inventory and checksums, with `included_in_package: true`. Distinguish the published baseline package from the current project-source package.

Record build status and date separately from publication. Cite Zenodo for the actual date and version DOI. Retain the published 1.0.1 DOI and date only as previous-release provenance. The collection DOI covers all public versions. Never substitute it for the DOI of a specific edition. After publication keep the released files unchanged.

Keep the release history out of the student interface. Compare 1.1 directly with the published 1.0.1 in the public change log. Summarise the effects on teaching, model assumptions, files, saved work and exports. Keep development history and test records in the private audit. Identify new checks separately from previously recorded results. Preserve physical values, third-party reference editions, schema identifiers, question revisions and student text.

Technical CSV/TXT provenance continues to identify the producing HTML by its laboratory identifier and unique internal release identifier, together with a UTC export timestamp and export-schema identifier. Export filenames retain their release-derived token and timestamp/sequence discriminator. Adding the public collection version to HTML footers does not authorize changing numerical export fields, saved-work keys, export schemas or student-authored text. Any separately requested collection-version export field must remain distinct from the internal release identifier and preserve existing compatibility.

Before moving or replacing a locally opened HTML, advise users to export browser-local notes where relevant. A filename/origin change can affect access to locally stored work depending on the browser; do not promise migration across filenames unless it has been tested or implemented explicitly.

Acceptance tests must confirm exactly one correctly localized collection-version line, immediately before the unique final author credit, on screen and in printed/PDF content in EN, ES and GL, including after language/state changes and print restoration. Compare narrow/wide layouts and themes, and verify that the footer remains in normal flow without clipping or an unnecessary separate page. Internal build identifiers must remain absent from normal page and handout content. Verify that each HTML's collection and requirements metadata agree, numerical/model code and saved-work/export contracts are preserved in a version-label-only revision, exports identify the current internal release, and manifest hashes match the delivered bytes. Record tested contexts and limitations without claiming universal correctness.

---

### 30.1 Latest source selection and exact requirements provenance

Before revising an existing HTML or guide, identify the latest relevant edition in the user-designated local teaching folder, project sources, and available chat-delivered files. Compare modification times, internal release identifiers, file hashes, and actual content differences. A copied file's later timestamp alone is not proof of a later edition. Record the selected source and reconcile meaningful divergent changes before editing; do not overwrite newer metrics, notation, Fourier examples, storage behavior, or disclosure fixes with an older template. Treat read-only project mirrors as references and respect the user's designated editing location.

For each new or revised HTML, record in technical metadata the unique `release-id`, release date, stable laboratory identity, and the **exact guide identifier and full guide SHA-256 used for that revision**. Existing metadata names such as `requirements-revision`, `requirements-id`, and `requirements-sha256` must agree with one another and the identified guide. On revision, retain the actual immediate source and its full hash in the private audit. Distributed HTML metadata identifies the current HTML and guide; the manifest may separately compare with published 1.0.1. Do not expose intermediate parent/template labels in the distributed HTML or manifest, and do not pretend that the published baseline was the immediate source. This separation preserves the actual preparation history without importing its private version references into the public package. A newly created laboratory has no invented parent. Put final HTML checksums in the manifest or verification record rather than creating a circular in-file self-checksum.

A later guide edit does **not** retroactively certify or relabel an unchanged HTML. Its original requirements fingerprint remains an accurate historical record. Apply the current guide and update the fingerprint when that HTML is actually revised and the relevant requirements are checked. Do not rewrite all HTML provenance merely because this MD changed.

When revising this guide, assign a new internal requirements identifier and revision date. Retain the preceding guide and its full-file SHA-256 in the private audit when its label is excluded by the public-package policy; the current distributed guide identifies only its own revision and applicable public collection. Record the new guide’s final-file hash separately in the manifest or verification record; do not introduce a circular in-file self-checksum. Verify that any HTML metadata and export provenance updated for a real HTML revision identify the same guide bytes. Updating this Markdown alone does not certify unchanged HTMLs against its new checklist.

For a guide-only revision, check the Markdown itself against the current HTML, the course documentation and the applicable verification evidence. Record the source identity and both hashes outside the guide. Keep the revised document separate from the sealed archives. Do not substitute it into an existing ZIP whose manifest and HTML identify the original bytes.

Validate the exact guide identifier selected for each release. Ensure the single identifier line, the manifest and all HTML fingerprints agree. Check the guide, generated documentation, checksums and delivered archive together. Compare the requirements with the actual files and tests whenever a build adopts a revised guide.

Keep recoverable originals and all scratch, generated verification, dependency, and rendering files outside synchronized teaching folders. Write back only the final/source files within the authorized scope. Immediately before replacing a source, compare its hash with the inspected baseline to detect concurrent edits; after saving, verify the delivered bytes and repeat the relevant checks on the saved file. Record final hashes and verification coverage, and verify that non-target and read-only reference files remain unchanged. An authorized in-place teaching-folder revision must have a recoverable backup; it is not permission to silently replace unrelated deliveries.

---

## 31. Preserve meaningful differences among laboratories

Do not alter technical content merely for superficial uniformity.

Preserve useful topic-specific differences in models, circuit layouts, physical colors, navigation, metrics, learning progression, and investigations.

The goal is a recognizable **course suite**, not cloned pages.

---

## 32. Mandatory quality assurance before delivery

Before delivery, iterate until a fresh careful inspection finds no remaining issue worth correcting.

At minimum test:

- English;
- Spanish;
- Galician;
- English on a fresh direct opening without a valid saved preference or valid link hint, and the explicit index language on a first linked opening when no saved preference takes precedence,
- persistence of the selected language across a full reload/reopening cycle;
- restoration of Spanish after selecting Español, closing/reloading, and reopening;
- restoration of Galician after selecting Galego, closing/reloading, and reopening;
- stable language preference across revisions when the browser provides the same storage origin;
- fallback to a valid index hint, then English, when the stored preference is absent, invalid or unreadable. Check that a valid saved preference wins over a conflicting hint,
- preservation of the saved language through ordinary parameter reset and student-work/quiz/note erasure;
- repeated language changes such as EN → ES → GL → EN;
- application-state preservation through language changes;
- literal preservation of student-entered text;
- light theme;
- dark theme;
- 320 px;
- 375/390 px;
- 768 px;
- 1440 px;
- all controls;
- all presets;
- parameter endpoints;
- threshold values;
- zero cases;
- very small valid values;
- very large valid values;
- open/closed disclosures;
- keyboard operation;
- focus after controls appear/disappear;
- dynamic messages;
- exports;
- full printing/PDF;
- stored state where applicable;
- absence of page-level horizontal overflow;
- stable root bracketing at previously failing numerical thresholds;
- invalidation of stale computed results, blocked numerical export and application Print after an injected failure, browser-initiated printing that shows the localized error without stale calculated results, and successful recovery under Section 22.2;
- explicit mean/DC notation equivalence where lessons use different descriptive subscripts;
- a working topic-specific quiz in every delivered laboratory, with independently verified answers, complete EN/ES/GL explanations, and suitable coverage at every supported difficulty level;
- correct and incorrect answers, missing selection, retry, reveal before first attempt, separate distractor explanations, confirmed/canceled quiz erasure, and literal reasoning-text preservation;
- quiz reload/restoration and blocked/corrupt storage where applicable, truthful notices, actual UTF-8 work downloads, and conditional exit protection for at-risk quiz work;
- stable labels and correct state for toggle buttons, and changing action labels without misleading `aria-pressed`;
- fixed A–D mappings across learners, storage states, languages, retries, resets, printing, exports, and teacher keys;
- content-preserving migration of legacy shuffled options and their answer history;
- absence of wording-based distractor clues or an answer given away by its stem;
- same-tab index/laboratory navigation, native optional new-tab actions, and cancellation before leaving at-risk student work;
- conditional native exit/reload warnings, one confirmation per authorized departure, rearming after cancel/return/editing, and no unnecessary warning after successful local saving or erasure;
- ascending physical values for comparable scalar alternatives, consistent teacher/export/print letters, and historical-letter preservation across successive display-order changes.

For laboratories with learning levels, execute the disclosure/state matrix for **each available level × EN/ES/GL**, including first entry, manual folding, return to a prior level, language/load/parameter changes, keyboard focus, and complete selected-level printing/restoration. Check the conditional current labels for every supported series/parallel load family and the correct single/dual THD presentation for every relevant source-current model or Fourier preset. Exercise the actual common-case buttons, index links, storage-policy notices, and exported files.

For newly introduced or corrected numerical behavior, retain the exact prior failure as a regression, add threshold neighbors and representative extreme combinations, and use independent checks from Section 33. Include injected failure and successful recovery under language changes and native printing. Record the tested browser, case inputs, expected behavior, maximum errors/residuals, and any untested contexts in a separate verification record. Do not replace physical validation with a large count of UI checks, or claim all operating regimes were covered when only one preset was exercised.

Explicitly inspect the **Galician rendering** rather than assuming successful string substitution implies good translation.

Also test the persistent-language invariant described in Section 3, including startup restoration and reset/erase behavior, together with the presentation invariants: mathematical minus signs in every dynamic surface; SI-prefix boundaries and units in plots/tables/print; preservation of canonical CSV data; code formatting of exact field names; absence of syllabus/source numbering dependencies in learner-facing identity and navigation; **allowance for syllabus/topic numbering in the physical HTML filename without leaking that numbering into learner-facing content**; and semantic function/fence spacing. Validate visible output, not just markup. Compare numerical kernels and exports before/after any presentation-only revision. Check that typography transformations do not alter student notes or their exports. Record the actual tested browser engines and untested contexts without treating administrative navigation restrictions as successful native-file tests.

### 32.1 Rectifier applicability and acceptance matrix

For new physical rectifier laboratories and the affected features of existing rectifier revisions, use this matrix in addition to the general checks above. An applicability rule is part of the requirement: do not copy controls, loads, neutral paths or DC qualifiers into a topology that does not support them. A shared-component revision must compare the corresponding behavior across all available affected rectifier laboratories. Features that are optional for other teaching topics do not become optional where the rectifier contract explicitly requires them.

| Applies to | Required acceptance check | Detailed contract |
| --- | --- | --- |
| Every physical rectifier | Four primary cards in the same voltage-then-current order; load-dependent series/resistor current labels; distinct complete-output RMS for R‖C; attached mathematical symbols, upright phase/branch subscripts and matching curve/legend identities. Verify supported load changes, explanations, accessible text and exports. | Sections 6.1, 16.4, 17.3 and 18.2 |
| Rectifiers with difficulty levels | Start at Essentials. Verify the teaching groups for the selected level, earlier groups folded on first entry, later groups unavailable, the independent quiz default, the shared Examples choice, direct jumps and restoration. Check native indicators, keyboard, focus, collapsed SCR details and print. | Sections 6.1, 11.1–11.3, 23.6 and 26 |
| Every physical rectifier | Width-based left parameter panel in portrait and landscape; phone fallback; breakpoint neighbors at 767/768/769 and 1100/1101 px; readable controls, cards, diagrams and actual axes; short-window keyboard access and panel-scroll restoration after print. | Sections 6.1 and 9.1 |
| Every physical rectifier | Actual modeled diode/SCR currents, including an enabled freewheeling diode, shown directly or through explicitly identified equivalent traces. Verify device numbering, signs, routing, one-sided switching values, linked readings and available device selection; a gate strip alone is insufficient. | Sections 19.4, 21–22 and 33 |
| Every physical rectifier | Optional freewheeling branch in 06–13. In 08 and 09 verify zero freewheeling current at standard settings and compare retained CSV fields with the disconnected case. Verify the low-voltage exception in 09. In all eight, check the explicit forward-drop switch with retained configured value, and the supported series DC source E. Check source and blocked paths, freewheeling where available, all actual device drops, zero/nonzero inductance, source and E thresholds, zero/nonzero forward drops, current extinction, signed E where supported, load-mode applicability, gate-driven restart, complete exports and unchanged defaults with new options disabled. Independently validate deliberate model extensions and bind all evidence to the tested files. | Sections 14.2, 17.7, 19.4, 21–22 and 33 |
| Controlled rectifiers | Both control locations show the same canonical “Firing angle α” / “Ángulo de disparo α” label and accessible definition, without a duplicated α glyph in either label and with degree units clearly identified. Verify live simultaneous voltage/current plots, precise numeric/range input in both directions, natural reference versus probe θ, 0°, 179.999999° and rejection of 180°, invalid-state recovery and pending-input flush before export/print. Test ordinary and expanded views. | Sections 6.2 and 17.7 |
| Controlled rectifiers | Detailed SCR-triggering explanation below the gate-window-width control starts closed on a fresh visit at every level, opens by native pointer/Enter/Space, and preserves its current-visit choice through other changes and print. Numerical firing controls remain outside it. | Section 6.2 |
| Three-phase rectifiers | Independently show/hide each existing load/source/branch/neutral current; all/none and mixed selections; synchronization of repeated quantities; separate controls for distinct coincident quantities; absent-branch return; finite empty-view axes; failure/recovery; unchanged metrics, complete CSV data and selected-curve print output. | Section 19.5 |
| Three-phase full-wave rectifiers, diode and SCR | All six directed line voltages visible and phase-to-neutral curves hidden initially; both states of both independent checkboxes; direct and reversed terminal subtraction and balanced-source peak; selected-curve axes, legends and linked readings; ordinary/expanded layout, live α where applicable and consecutive print/state restoration. | Sections 17.1 and 19.3 |
| Three-phase rectifiers | Clear U/V/W AC source symbols, phase-to-neutral references and actual wiring. The half-wave neutral return is connected; a three-wire bridge has no external neutral lead. Check source/terminal highlights, localized captions, accessible descriptions and printed circuits. | Sections 17.3 and 20.1 |
| Rectifier source-current analysis and Fourier source examples | DC-capable models show both correctly qualified THD definitions. Where source DC cancellation is established for the current operating pattern, a single THD may be shown; do not infer that cancellation from bridge topology alone. Follow the verified-state distinctions in Sections 17.4 and 17.7. Verify fundamental-RMS denominators, the complete-waveform/spectrum-display distinction, undefined cases, DF/PF references and source/output preset identities. | Sections 17.4–17.6 and 33 |
| Every laboratory; indexed packages where present | Working topic-specific quiz, fixed semantic A–D mapping and retained work; accurate storage/erase/exit notices without the removed connection/transmission wording. Rectifier index titles identify phase count, control type and topology in EN/ES/GL; links and supported common R/RL cases operate as documented. | Sections 2, 7.2–7.4, 23, 27 and 29 |

Run the applicable interaction checks in EN/ES/GL, all supported levels, both themes and the relevant phone/portrait/wide layouts. Include parameter/load/preset/reset, language, probe/animation, resizing, failure/recovery and repeated ordinary/expanded-view transitions where the feature supports them. Generate and inspect actual selected-level printouts with representative curve selections, including an empty current view, and verify restoration of the exact display, focus, scrolling, parameters and student work. Compare calculations and complete numerical exports with the immediate source for presentation-only changes; independently validate deliberate model/checker corrections under Sections 21–22 and 33. Record actual coverage and limitations rather than treating this checklist, HTML metadata or a guide edit as evidence that an untested behavior passed.

---

### 32.2 Refresher and device laboratories: applicability and acceptance

Apply the following matrix when creating one of these laboratories or changing an affected feature. It complements Section 32.1 for physical rectifiers; it does not require an unrelated laboratory to acquire another topic's models or controls. Use the current supported parameter domains and actual input handlers. Retain exact earlier failures as named regressions. Repeat each applicable functional/default/extreme/boundary case in EN/ES/GL, and inspect representative expanded explanations and plots at narrow and wide widths, in both themes and in actual print/PDF output.

| Laboratory or feature | Required cases and acceptance | Governing conventions |
| --- | --- | --- |
| RMS refresher: mean, zero-mean residual and integration | Exercise every taught waveform at its default, zero amplitude, signed offsets, supported amplitude/period endpoints and pulse-duty endpoints. Compute the mean and residual on the same averaging interval; independently confirm total RMS squared equals mean squared plus residual RMS squared. Include a nonorthogonal component example, such as adding a sine to itself, so the checker rejects arbitrary quadrature addition. Validate actual displayed numbers separately from unrounded metrics. Inspect sin² notation in the sine, half-wave and full-wave integration steps; the plot, extrema, probe and exports must preserve the waveform. | Sections 16.9 and 17.0 |
| Semiconductors: copied losses and dynamic feedback | Exercise several real-model loss values, an ideal/zero-loss case, copying, later electrical changes and repeated language changes. Read the feedback synchronously after the action and after translation/rendering settles. The rounded imported power and its explanatory snapshot must remain unchanged until another explicit copy; changing language translates the snapshot without recomputing it. Exercise all affected feedback choices without changing semantic answers, notes or assessment history. DOM checks do not establish what a screen reader announces. | Sections 3.1–3.2, 23 and 27 |
| Semiconductors: illustrative reverse recovery | Use the selected PN/Schottky modes, initial values, minimum/maximum supported timing, slope and softness combinations, and more than one selected period. Retain PN cases just below, exactly at and just above t_rr = T; at equality the wording is “at or after”, not “beyond”. Independently derive t_rr, peak current and triangular charge from the actual inputs; do not cap the reverse peak at the preceding forward current. Check charge prefix boundaries and nearby rounding values, including zero and both signs in the formatter tests; negative formatter fixtures do not imply a supported negative-charge operating state. Verify scope/warning visibility, unchanged curves and markers, localized units and print/restoration. | Sections 14.1 and 18.1 |
| Control and protection · gate RC model | With the same voltage step, capacitance and turn-off resistance, double the total turn-on resistance. The initial charging current halves, the 10–90% rise time doubles and the 90–10% fall time is unchanged. Check invalid entry, disabled companion slider and recovery. Confirm independent local reset and CSV for each model. | Sections 17.9 and 25.1 |
| Fourier: examples, coefficients, discontinuities and scoped PF | Check the editor order and round trip to φ₃ under Section 17.9, including omitted, disabled and zero-amplitude third harmonics. Exercise every preset and the controls for truncation order, parity, individual components and signed/disabled DC. Keep analogous bridge names for source/output examples. Under the a₀/2 convention, check a₀ = 2 I_DC and DC RMS = abs(I_DC), including negative, zero and disabled DC. Compare active finite-series RMS, mean, fundamental and applicable THD with an independent complete-period reconstruction, without confusing it with the ideal reference. Include actual jumps, continuous corners, modified/custom waveforms, no fundamental and zero current; verify the appropriate Gibbs explanation and hiding of reference-specific notes. For each source-current preset, independently pair the active current with the stated sinusoidal voltage and check PF = DPF·DF using total RMS including DC; verify the normalized DC term and ratio/percentage distinction. Check source-only applicability, phase reference and undefined denominator cases. | Sections 17.4–17.6 and 17.8 |
| Thermal benchmark, MOSFET and meter connections | Independently confirm the shared initial thermal numbers in both models, then change one model's inputs and verify that no other laboratory is silently updated. Include supported zero-loss and thermal-parameter endpoints; retain model-scope/SOA qualifications. Check both links' destination sections and cancellation/approval of the existing work-exit guard. Inspect the MOSFET note's static/full-enhancement qualification and its exclusions for linear/switching behavior. Recompute the stated full-wave/half-wave meter examples under their explicit coupling/calibration conditions, and retain AC-only versus AC+DC, bandwidth and crest-factor distinctions. Optional online references remain supplementary. | Sections 7.2–7.3, 14 and 17.8 |
| Three-phase refresher: ideal rectifier envelopes | Exercise zero and small supported source amplitude, source/frequency endpoints, both angle/time views and exact phase-selection boundaries with neighbors on each side. Independently confirm phase-to-neutral voltages, max, min, max-minus-min, phase/line RMS and probe polarities. For the ideal balanced pure-R comparison only, verify three-/six-pulse periodicity and mean-voltage envelopes; do not generalize these constructions to drops, overlap, SCR gates or capacitor current. Check the two local links, relevant-section navigation, language/state preservation and the displayed assumptions. | Sections 17.1, 17.8 and 19 |
| Automatic plot ticks and linked readouts in any affected laboratory | Include default, supported extrema, signed/all-zero/degenerate and small/large ranges, narrow-width redraws and language changes. Select readable numerical tick values first, then derive labels and grid coordinates from those same values. Independently invert the plotted coordinate mapping to verify tick values, waveform extrema, switching events and probe/peak markers; preserve logarithmic/categorical/event axes. Label-only comparisons are insufficient. Check prefix/scientific precision and Galician fallback without altering physical units or exports. | Sections 3.1, 18.1 and 19 |

For these presentation and teaching revisions, retain two distinct kinds of evidence: (1) regression against the immediate source and, where available, the source before the affected presentation changes; (2) an independently derived reference using the actual current inputs and outputs. Identical prior results prove preservation, not physical correctness. When plot margins change, compare decoded physical coordinates and data rather than requiring pixel-identical geometry. Keep model equations, numerical kernels, complete waveforms, coefficient data, valid parameter ranges and machine-readable export schemas unchanged unless a deliberate numerical repair is requested and separately validated. Metadata/provenance changes may differ; exclude only those declared fields from numerical export comparisons.

Validation must read current HTML/model/DOM values; hand-transcribed expected outputs alone cannot detect a changed delivery. Separate unrounded numerical acceptance from display-rounding acceptance, use scale-aware documented tolerances, and permit undefined ratios only when their independently verified denominator condition requires them. Reject missing inputs/metrics, duplicate or missing required cases, nonfinite physical quantities, unsuccessful integration/subprocess calls and partial result files. Include a deliberately corrupted output fixture that must fail; an unconditional success or a silent skip is not acceptance.

Record expected, executed, passed, failed and skipped cases, input domains, averaging intervals, references/tolerances, model/guide/file fingerprints, browser version and actual coverage. An interrupted run may resume from verified per-case records; retain its errors and retry history. Inspect saved files and actual generated prints/downloads, verify exact disclosure/parameter/language/work restoration, and preserve the read-only project references. A guide update or an unchanged file hash does not prove an interaction was exercised. State untested screen-reader behavior, browser engines and operating regimes explicitly, instead of claiming universal correctness.

### 32.3 Persistent work and inverter integration acceptance

Verify all sixteen delivered HTMLs, using their actual saved bytes and stable work keys. Exercise notes, unsubmitted selections, recorded first attempts/retries, reveal state and reasoning where present; reload/reopen, switch EN/ES/GL and levels, reset model parameters and restore after print. Confirm that successful saves survive reopening, that a clean page does not overwrite recoverable previous work, and that one laboratory cannot read or erase another laboratory's work. Confirmed erasure must remove the intended current/archived work and preserve the language preference. Simulate denied reads, denied writes, quota exhaustion, malformed JSON and an incompatible bank; preserve raw unknown records, disclose recovery and include it in work exports. Storage status must describe the latest attempted save, not merely a successful probe at startup. Do not substitute an export click for a successful local save.

For the three inverters, distinguish inverter leg, physical load branch and line current in every language and in screen, print and exports. Preserve the prescribed voltage/current directions and native mathematical subscripts. For balanced star/delta loads, state that R and L are per physical branch and that changing connection recomputes a periodic operating point rather than simulating a switching transition. Use the applicability matrix in Sections 14.3–14.4 and update it when supported methods change. Do not assign unsupported loads or loss models merely to match another laboratory.

In each inverter, set a delay above zero in Intermediate, return to Essentials, edit it and restore zero. Repeat with an incomplete entry and check recovery. Confirm that the 20 µs example follows its own level rule. Verify the default assumptions and exceptions for fixed-condition questions under Section 23.5.

Check the fine range in Section 14.4 against the selected method. At 50 Hz and a PWM frequency ratio of 15, the slider maximum is about 66.7 µs. Set 20 µs and change to 100 Hz with a ratio of 45. The maximum should fall to about 11.1 µs while the actual delay stays at 20 µs. Check the warning, thumb, exact entry, solver and export. Return to the original range and verify the saved value. Test the ceiling, arrow steps, Home/End, endpoint taps, fractional edits and a method change. In 15 include zero, partial and full duty.

Compare commanded and applied edges for every gate (two in 14, four in 15 and six in 16), including the period boundary, pulse suppression and simultaneous turn-offs. In 16 distinguish intentional off intervals in the 120° conduction pattern from added delay. Check diode conduction, current extinction and multiple floating legs against the circuit, including intervals with several gates off. State that the ideal imposed delay excludes transistor switching loss, driver propagation spread and compensation. Qualify analytical results that assume zero delay.

Test translated controls and keyboard operation, gate/conduction diagrams, waveform sides, parameter reset, CSV parameter/column definitions, undefined common-mode references and narrow/printed layouts. Keep numerical exports independent of plot visibility, language and student-work storage. If native browser navigation or printing is unavailable, report that exact limitation and identify simulated DOM or secondary rendering as such; do not label them native browser passes.

### 32.4 Cross-laboratory checks

Use the following scenarios when the corresponding feature changes. Run the common cases in English, Spanish and Galician. Start with clean test profiles, then repeat with saved work using synthetic notes and answer records. Record the file identity, language, viewport, theme, level, settings and observed result for each case. Test the files actually delivered, including extraction from a ZIP where applicable.

| Scenario | Expected result |
|---|---|
| Open an index card, change language, use Go to section twice and return | The correct heading, tab, labels, unique menu entries and visible focus follow the language and level. The original card receives focus. |
| Open 05 at `#assessment`, fold it, reactivate the same link, follow `#investigate`, then use browser Back and reload | Each visit to the assessment reveals the questions and puts the focused heading in view. Fresh entry without a fragment or saved choice starts folded. |
| In 06–16 open the quiz in Essentials, enter Intermediate for the first time, leave it folded and return | It is open, folded, then open. The next visit to Intermediate remains folded. Question identity and work survive. |
| In Essentials close the model and observation and open Examples. Jump to Advanced and reopen only the model. Visit Extended and Intermediate, then return to Essentials and Advanced. | On first visits only the teaching groups introduced at the selected level open by default. Examples stays open. On return both panels are folded in Essentials. In Advanced the model is open and the observation is folded. |
| Review an Advanced question, change to a lower level and switch language | The return control remains accessible. It restores the original question and level, brings focus back and preserves notes and the selected answer without grading. |
| In 06–13 select RLE with zero L, enable drops, then return to Essentials | The selected load becomes RL. Explain the fallback and the zero-L equivalence. The active drop stays editable. The stored E is disconnected. |
| In 06–13 connect the freewheeling branch, select R‖C, then return to a series load | The filter excludes E and clears and disables freewheeling. The manual branch selection returns for the series load. Check current, hints, schematic and data. |
| In 14–16 enter a positive fractional L, select R and restore RL | R has zero L in the solver and export, with a wire in the circuit. RL restores the fractional value. Verify preset, reset, keyboard focus and the printed settings. |
| In 16 switch Y → Δ → Y and hide all voltage traces in one connection | Each connection restores its own choices, including the empty view. Equations follow the physical branch. Reset returns to Y. |
| Probe, animate, resize and rotate | Watch the entire repeating pattern. The path, angle and cursor agree. Adjacent controls and content below the diagram remain steady. No preview obscures input or persists into print. |
| Print with panels folded and a subset of traces selected | The correct explanations and questions print. Only selected traces appear with their keys. Print and cancel leave the original choices, focus and reading position intact. |

**Assessment coverage.** For a full-bank check, map each stable question to its first level, prerequisites, source section, review link, translated options, explanation and printed solution. Exercise every choice in all three languages. At the reference bank size this gives 257 × 4 × 3 = 3,084 choices. The cumulative level table plus the five foundation banks gives 523 question occurrences per language across handouts, or 1,569 printed answer positions. Verify identities and letters individually. These totals change when the bank or scope changes. A single accepted alternative proves only what the grader accepts. Verify the physics independently.

**Visual comparison.** Compare the previous and candidate versions using the same parameters, font environment, viewport and theme. Include 320, 390, 768 and 1,366 CSS px, nearby breakpoints and a short landscape view. At 390 px the reference inverter model with its two inner sections folded measured about 192–213 CSS px at Essentials in the recorded Chromium environment. Treat this as a comparison aid. Readability and access to the full explanation take priority over matching a pixel count.

**Evidence.** Identify fresh runs separately from recorded baseline results. Record browser engines, simulated viewports, real devices, keyboard, touch and print paths actually exercised. A PDF generated by a browser does not demonstrate a native system dialog. A phone-sized viewport does not establish performance on physical hardware. Keep untested conditions, skipped cases and unresolved differences visible in the report.

---

## 33. Independent numerical validation

For an existing model that should not change, compare representative states before and after and require numerical equivalence.

For a newly introduced or materially changed numerical model, do **not** validate it only against itself.

Use an independent reference where practical, such as a closed-form analytical derivation, independent numerical integration, alternative algorithm, separate root solving, or manufacturer reference data where appropriate.

Test especially switching boundaries, discontinuities, roots, exact thresholds, and extreme valid parameter combinations.

### 33.1 Independence, coverage, and acceptance tolerances

Use a separately derived reference that does not call the production solver or reuse its regime-selection/root helpers. Where cancellation or very small time constants matter, use higher precision or an independently resolved time-domain/piecewise calculation with demonstrated convergence. Split integration at actual switching events and resolve short boundary layers; a coarse uniform grid that misses a narrow pulse is not an adequate reference. Increasing precision around the same wrong regime logic is not independent validation.

Cover all supported physical regimes and their boundaries: continuous/pulsed conduction, zero/no conduction, diode drops on/off, opposing-source thresholds, capacitor conduction thresholds, and zero/small/large L or C where supported. Include source amplitude, frequency, resistance, storage-element values, and opposing voltage in a reproducible corner/neighbor scan. Test rounded critical values at several decimal precisions and values immediately on both sides. Use deterministic mixed cases when useful, without treating random sampling as proof over a continuous range.

Compare independent mean/RMS, fundamental, both applicable THD definitions, power/PF, extrema, ripple, switching times, and representative instantaneous states. Verify the physical limiting model: for example, L approaching zero tends to R with no opposing source and RE with an opposing source. Compare stable residual/variance calculations for small THD and small ripple. Justify absolute/relative tolerances from quantity scales, conditioning, and reference error; never enlarge them simply to make a failing implementation pass. Preserve verified ordinary cases while correcting defective ones.

### 33.2 Retained three-phase half-wave rectifier regression cases

Retain these cases when revising the **ideal, zero-source-impedance three-phase half-wave rectifier with neutral return in periodic steady state**. They are topology-specific regression anchors, not target outputs for a bridge or every future HTML. Use positive U–V–W sequence, `v_U = V_m sin(theta)`, `V_m = 325 V` phase-to-neutral peak, `f = 50 Hz`, `R = 50 Ω`, and ideal diodes. In capacitor cases no opposing source is present; in RLE cases the specified opposing source is enabled. Values below are rounded reference results and require a documented numerical tolerance, not string equality.

| Case | Additional parameters | Required behavior/reference |
| --- | --- | --- |
| Rounded capacitor threshold | R‖C, `C = 36.755259695 µF` | No bracketing failure; mean output voltage approximately `268.772836518124 V`. Check the critical value and both neighboring regimes, including diode-current signs. |
| Very small L with opposing source | RLE, `L = 0.000001 mH = 10^−9 H`, `E = 250 V` | Pulsed conduction; mean output voltage approximately `282.826298762333 V`. At `theta = 30°`, `i_o = 0`, `v_o = 250 V`, and `v_L = 0`; verify the constitutive law and both switching sides as well as the mean. |
| Very small L with higher opposing source | RLE, same L, `E = 300 V` | Pulsed conduction; mean output voltage approximately `306.266882578719 V`; do not accept continuous-regime voltage formulas with clipped current. |
| Capacitor branch versus complete-load RMS | R‖C, `C = 2200 µF` | Headline `I_R,rms` approximately `6.347120581299 A`; separate complete-output RMS approximately `18.002604627462 A`. Verify KCL and source-current THD from the phase current, not resistor current. |

Also check ordinary R/RL/RLE/R‖C cases, supported nonideal diode cases, large storage time constants and very small nonzero ripple, zero L where supported, source/opposing-voltage equality and neighboring values, and no-conduction states. Re-derive or independently recompute reference values if the physical model changes deliberately; document that change rather than silently weakening or deleting the regression.

---

### 33.3 Controlled-family and full-wave event regressions

Independently validate all four controlled topologies and the six-diode bridge. Cover matched α = 0 series-load comparisons with the diode counterpart; ideal R at several delays on both sides of 90°; RL/RE/RLE with continuous/discontinuous current; blocked loads and source/DC threshold neighbors; narrow and wide gate windows; half-wave freewheeling; and genuine regeneration with an explicit signed DC source. For a matched capacitor comparison use the same finite R_C in both models. Only the 09 and 13 pair supports this directly in the current interfaces. For 06/10, 07/11 and 08/12, identify the different branch models and use an independent finite-resistance reference for an exact comparison. Validate the ideal six-diode capacitor model separately on both sides of its critical conduction threshold.

For the optional freewheeling path in 09, test a balanced RE case that can sustain positive load current. Use a phase peak of 0.5 V, 50 Hz, R = 10 Ω and E = −2 V. With equal device drops and the branch connected, the minimum phase spread is 0.75 V. Drops of 0.74 and 0.75 V give no interval of freewheeling. At 0.76 V the mean freewheeling current is about 5.584 mA. With a phase peak of 0.25 V and a drop of 0.7 V the branch conducts continuously, giving 0.13 A at −0.7 V and zero source currents. Check the disconnected branch separately. Use the actual path inequalities and event durations to obtain the independent reference, with a stated tolerance.

For finite R_C, include its default 0.1 Ω, smaller/larger positive values, delayed charging, missed gate windows, small nonzero C and both short/long charging time constants. Use a separately derived piecewise reference with resolved charging boundary layers. Check mean/RMS branch and source currents, fundamental, applicable THD, signed power/PF, device average/RMS, switching instants and representative one-sided states. Verify capacitor and inductor continuity, blocked/conducting inequalities, derivatives inside smooth intervals, KCL/KVL, instantaneous power and periodic storage energy. Parent-model agreement alone is a regression, not independent proof.

Preserve exact left/right rows at the same switching angle. In the existing single-phase diode bridge, test tiny nonzero L with nonzero E and drops, near-threshold headroom, huge C with small nonzero ripple, and exactly blocked constant output. Do not approximate event limits with θ ± ε, invent an RMS ripple from subtraction cancellation, or rename an ideal-bridge reverse-voltage reference as an actual operating-point device maximum.

Verify gate and conduction states at exact window boundaries, shared-pair transitions and angles spanning the 0°/360° seam. Check physical zero-fundamental and zero-current states, analytically exact zero mean, and meaningful small nonzero results. Test actual CSV downloads and A4 PDFs in EN/ES/GL, every difficulty level, representative R/R‖C/RLE loads, long notes and post-print restoration. Record numerical acceptance bounds and the actual tested browser; do not claim all browsers or every possible parameter combination were verified.

---

### 33.4 Reproducible validation evidence and independent-reference scope

Independent validation must record what was actually checked, not an unsupported phrase such as “every metric” or “87 events.” Generate counts and maxima from the actual successful comparison rows. Identify all waveform channels, device identities, phases, one-sided states, cases and events included. Existing package diagnostics covered 78 switching events in the inspected subset; that count is historical evidence, not a future acceptance quota. The external reference must explicitly check solver success and periodic convergence before accepting a result. Exclude unverified reference results from error maxima, retain them as unresolved cases, and resolve them through longer-period or initial-state analysis rather than pretending they passed. Cold-start, warmed initial guesses and analytical established states are different validation conditions; record the actual seed (including a 0.9-peak capacitor seed) and basin assumptions.

Acceptance scripts must reject invalid or missing required metrics, nonfinite physical voltages/currents, failed subprocesses, mismatched input/output cardinality, duplicate or missing required reference cases, failed integration calls (including auxiliary recovery steps), unconverged references and missing required coverage. Check both initial-state references and any claimed established kernel state. Permit undefined ratios only under an explicit quantity-specific denominator condition, with matching definedness; do not silently skip arbitrary null/NaN reference entries. Save complete failure/count ledgers and return a nonzero process status whenever acceptance is unmet. Capture background-worker exit status as well as its result file.

Include controlled failure-path regressions: invalid/missing reference voltage; all and partial kernel failures; too-short/too-long output lists; missing required pattern lengths; corrupt phase statistics; failed main and secondary integration; nonfinite established reference; mismatching established solution or bistability flag; and active/history block reordering. Run these in disposable fixtures, keep reference corpora and teaching sources intact, and require each deliberate invalid fixture to fail. A success-path comparison alone does not prove the acceptance script rejects defective results. State the actual threshold and normalization without loosening existing tolerances to obtain a pass.

Keep an explicit ledger of attempted, successfully compared, converged, undefined, skipped, failed and unresolved cases. Printing a per-phase/device array is not a comparison: include those entries in actual acceptance rows when claiming phase/device agreement. A zero-hit state search does not prove all attempted cases matched the production model if exceptions, unconverged pairs or untested kernel choices were skipped. Validate and report each claimed operating-state comparison explicitly. Report the exact absolute/relative normalization; a denominator floor such as `max(abs(reference), 1)` is scale-normalized error, not pure relative error below that floor.

Use a portable runner: per-case subprocess execution with supported timeouts works on Windows and other systems; do not rely solely on POSIX `SIGALRM`. Resume from verified per-case results after interruption and retain exceptions, timeouts, convergence state and timing. A timeout is not evidence of physical impossibility. Include parameter sets, complete analysis period, chosen operating state, numerical tolerances, guide/model fingerprints and a reproducible run command. Keep original user-provided validation packages unchanged; publish a corrected package separately when needed.

Compare actual means/RMS/fundamental/distortion, signed and aggregate phase powers, device and freewheeling mean/RMS, branch losses, ripple, switching times and both sides of each event where applicable. Check event coverage in both directions: every independent-reference event and every production event needs matching physical state/path behavior; sampling only one model's event list is insufficient. Include all source phases and all installed devices for asymmetric cases, not only phase U or device 1. For quantities undefined through zero denominator, compare the undefined state independently; do not skip a mismatch or manufacture a huge relative error around an analytical zero. Use justified absolute/relative scale-aware criteria and disclose residual numerical uncertainty.

Retain the corrected narrow-gate capacitor regressions corresponding to inspected external cases 55, 123, 125 and 191, verifying multi-slot closure and complete-pattern averages. Retain case 122 with both from-rest blocked and established-current RLE states. Verify at least one six-SCR asymmetric state requiring phasewise apparent-power summation and conditional DC handling. Cross-check R-load formulas on both sides of α = 30° for the three-phase half-wave and α = 60° for the six-pulse bridge; the discontinuous R formula has zero output at/beyond α = 150° and 120°, respectively, within the supported 0°–180° range. Flat-current DF values `2√2/π`, `3/(π√2)` and `3/π` require the stated symmetric continuous waveform, not merely a large numerical L.

---

### 33.5 Older uncontrolled-diode models: circuit, event and export regressions

Exercise manual load changes, level changes, guided cases and the general reset. Verify the actual load, component values and branch status in the diagram, results, exports and print. Compare equivalent electrical parameters across versions.

Retain the independent validation corpus accompanying the 2026-10-05 older-diode audit when these three separate models change. Its 391 parameter cases are a recorded coverage set, not a quota or proof over the continuous parameter domain. Recompute against the actual saved HTML, identify its SHA-256 and guide lineage, and account separately for active-control cases and stress cases outside the controls.

The reference must construct its own conduction intervals and periodic state from the circuit equations. For series loads use `ωL di/dθ + Ri = v_source − E − nV_F` during source conduction and the appropriate freewheeling equation; for the ideal diode capacitor model use source tracking, exponential discharge, voltage matching at turn-on and `i_R + i_C = 0` at extinction. Derive each topology's lobe, phase ownership and source-current sign independently. Exact exponential-polynomial moments are a valid independent reference; requiring time stepping where an exact piecewise solution exists is unnecessary. Demonstrate higher-precision convergence of scalars, harmonics and the compared waveform/phase/device arrays, not just integration of the production waveform.

Preserve these confirmed regressions:

| Regression | Acceptance requirement |
| --- | --- |
| Half-wave main/freewheel/extinction limits | Public waveform/probe methods accept exact left/right limits. At π and the 0°/360° seam, assign the conducting device and voltage to the correct side; at an extinction root, retain the conducting-side voltage even though current tends to zero. |
| Nearly blocked half-wave RLE with tiny L | Test `V_m = 100 V`, `f = 50 Hz`, `R = 10 Ω`, `L = 0.000001 mH`, `E + V_F = 100 V − 10^−8 V`, freewheel off, with drops both enabled and disabled. Preserve small source headroom in the exponential convolution, switching root, ripple, PF and source-current THD. Do not impose a minimum inductance. |
| Exponentially early half-wave capacitor turn-on | Include ideal-diode `C = 1 µF` and `10 µF`, `V_m = 100 V`, `f = 50 Hz`, `R = 10 Ω`. A fixed absolute bisection budget over a full lobe cannot resolve an exponentially small positive α. Use a relative-scale bracket or equivalent stable method, and distinguish genuine underflow from an unconverged root. |
| Full-wave inductive peak | The `325 V`, `50 Hz`, `50 Ω`, `150 mH`, ideal-diode, `E = 0` case has per-conducting-device peak current approximately `5.345384034009 A`. Compute the stationary point from the circuit solution; a drawing-grid maximum is insufficient. Preserve that extremum in plotted/exported samples. |
| Full-wave discontinuous carry across commutation | Include values just above the independently derived continuous/discontinuous boundary, especially `150 mH`. Current remains nonzero on both sides at π if the surviving late interval continues into the next lobe. The old pair turns off and the new pair turns on; do not force the common load current to zero merely because π is also an interval endpoint. |
| Three-phase narrow headroom and very slow capacitor discharge | Form `V_m − E − V_F` before division and use stable cosine/expm1 differences. Retain the prior capacitor-threshold/tiny-L cases in Section 33.2, plus small nonzero ripple and explicitly identified large-C API stress cases. Do not lose an ordinary near-boundary phase interval through a fixed angular snapping epsilon. |

Preserve event rows at the same angle with an explicit `limit_side` column in every waveform CSV. Keep documented existing column meanings/order compatible when adding fields. Export all installed diode currents, capacitor current and complete rectifier-output current, independent of visible trace selection. The older half-wave waveform schema is `rectifier-waveforms-event-grid-2`; the four-diode bridge schema is `fullwave-event-grid-2`. Rows are an event-preserving grid and their count may vary. Do not promise a fixed uniform row count, silently omit short charging pulses, or substitute a rounded display value for a numerical export value. Check actual downloaded CSVs in EN/ES/GL against the independent circuit reference, including the commutation carry and short-pulse cases.

Compare event coverage in both directions. Matching an independent event requires correct left/right path ownership as well as angle and quantities. Every production event must also have independently matching physical state behavior; diagnostic extra markers may be retained only if their meaning and both sides are consistent. Preserve exact event coordinates through periodic wrapping and distinguish the representable 0°/360° seam from a point slightly inside a lobe. Use event, boundary-layer and stationary-point samples for plots; do not construct one-sided limits by adding an arbitrary ε.

Numerical conditioning must be explicit. Form the API's total opposing-voltage input consistently in binary64 before solving independently at higher precision; report any half-ULP input-assembly energy correction separately. A critical current minimum within binary64 evaluation uncertainty can make the existence and width of a tiny off interval unresolved. Bound the affected local voltage/time neighborhood from the independently derived curvature and current scale, keep ordinary mean/RMS/harmonic/current tolerances unchanged, record every precision-limited point/case separately, and verify resolved neighbors on both sides. Such a bounded comparison is not a claim that the exact gap was resolved. Likewise, very large ideal capacitor currents can amplify a few angular ULPs; derive and record channel-specific angular sensitivity separately. Do not raise all tolerances, omit an entire case, conceal a failed integration/root or describe a tolerance bound as a mathematical proof of the floating-point implementation.

For an interval/event smaller than the representable angular spacing, document the coalescing/underflow rule, keep the first left and last right limit consistently at periodic endpoints, and count any unrepresentable interior queries. Retain all required cases and their aggregate quantities. A report must distinguish sampled, resolved, precision-bounded and untested behavior. Run deliberate missing/nonfinite/duplicate/parameter-mismatch/failed-reference/phase-device/event-corruption fixtures and require failure before accepting the success-path result.

---

### 33.6 Three-phase inverter dead-time validation

Derive an independent switched-circuit reference for balanced star and delta R/RL loads in 180-degree, 120-degree, sinusoidal PWM, third-harmonic injection and carrier-based SVPWM. Verify zero-dead-time regression against the immediate parent separately from independent positive-dead-time comparisons. Include both current signs, zero and small inductance, long electrical time constants, delayed edges at the period seam, pulse suppression, simultaneous turn-offs, diode conduction during gate-off intervals and current-zero extinction. Compare event times and both one-sided states, line/branch/device currents, pole/line/branch voltages where physically defined, source current, full-period means/RMS/harmonics and energy balance with declared scale-aware tolerances. Check KCL, KVL, nonnegative device-path currents, no simultaneous complementary gates, periodic closure and inductor-current continuity.

With nonzero DC-link voltage and a fully floating zero-current load, distinguish defined differential quantities from an indeterminate absolute common-mode reference. Mark undefined quantities on screen and use the documented empty CSV field in 16 under Section 25.1. Do not invent a rail clamp. Treat zero DC-link voltage separately: the ideal rails coincide, the diode voltage bounds collapse to that common rail potential, and pole/common-mode values relative to that rail are zero even when all six gates are off. Preserve small nonzero physical results; disclose any event-resolution boundary and reject an unresolved required state instead of silently shifting event times. Record all attempted/compared/failed/skipped cases and ensure invalid or failed reference calculations cannot be counted as passes. Existing numerical corpora are retained regression evidence, not proof over every parameter value.

---

## 34. Visual inspection is mandatory

Do not declare the HTML complete merely because automated tests pass.

Inspect actual rendered output, including the common header, all three language buttons, representative controls, important circuit diagrams, plot legends and labels, complex equations, investigations, quiz feedback, narrow mobile layout, dark mode, and multiple printed/PDF pages in all three languages.

Look specifically for text collisions, clipped labels, stretched mathematical glyphs, misplaced subscripts, numerical values overflowing cards, diagram text overlapping symbols, and labels describing a physical state different from the calculated state. Inspect actual open/closed arrows for both major and nested disclosures, all four level accents where present, focus visibility, branch-current labels after load changes, curve/legend dash agreement, overlapping neutral/phase traces, DC/fundamental spectrum labels at 320 px, auto-fit and manual-scale retention, number/unit wrapping, tiny nonzero percentages, printed course identity/reference URLs, and natural-flow definitions/footer without blank or almost-empty pages. Reinspect relevant states after language, level, load, disclosure, and print changes.

---

## 35. Translation quality is part of technical QA

Treat translation as part of the engineering deliverable, not cosmetic post-processing.

For Galician in particular, verify natural technical terminology, avoidance of unnecessary Spanish calques, grammatical gender and number, contractions and articles, natural instructional phrasing, standard engineering abbreviations, correct technical symbols, grammatically correct dynamically assembled sentences, and consistent terminology throughout the complete application.

If an established technical term or acronym is normally retained in English, do not force an artificial translation. Explain it naturally where appropriate.

### 35.1 Translate the technical meaning, not ambiguous literal wording

When a literal translation of source terminology is ambiguous, non-idiomatic, or could denote a different engineering concept, use the precise term that matches the actual model. Preserve the source wording only where identifying that wording is itself useful; do not silently change the physical meaning. Apply the clarified terminology consistently to view names, prose, activities, question stems, answer choices, feedback, accessible descriptions, and printed solutions.

For example, voltage obtained by exchanging measurement terminals is a **reversed-polarity line voltage** in English, a **tensión de línea con polaridad inversa** in Spanish, and a **tensión de liña con polaridade inversa** in Galician. Avoid bare `inverse voltage` where it could be confused with reciprocal quantities or a negative-sequence source. Reversing `v_UV` to `v_VU` negates the measurement; it does not itself reverse the U–V–W source phase sequence. This example is a terminology rule scoped to that measurement operation, not a prohibition on legitimate uses of “inverse” elsewhere.

---

### 35.2 Direct-current component versus continuous conduction

Translate the physical meaning before replacing an ambiguous word. A waveform's DC component is its signed mean/zero-frequency Fourier component. Continuous conduction means a current path remains conducting; it does not imply constant current. A discontinuous waveform can have a nonzero DC mean. Phase current in a half-wave rectifier can contain DC even when that phase conducts intermittently.

Mathematical continuity at a switching instant is a third meaning: with finite capacitor current or inductor voltage, capacitor voltage or inductor current has no instantaneous jump. This does not assert constant DC or continuous conduction over the whole period; an inductor current may reach zero continuously and then remain zero. Keep event-continuity explanations distinct, for example **no presenta saltos** in ES and **non presenta saltos** in GL. Do not replace every English “continuous” by a conduction-regime term.

Use **componente continua (valor medio)** in ES and **compoñente continua (valor medio)** in GL for the DC quantity, then the shorter component/mean wording where clear. Use **conducción continua/discontinua** and **condución continua/descontinua** for conduction regimes, and **media en conducción continua** / **media en condución continua** for a voltage mean under that regime. Avoid a global replacement of `media continua` by a conduction term. Determine the intended quantity from the English meaning, equations and circuit conditions.

Likewise, describe regeneration as net energy returned from the DC side/source to the AC source; avoid wording that treats energy itself as “continuous” or “alternating”. Apply contextual distinctions to prose, index descriptions, quiz stems/choices/feedback, accessible labels and print. Preserve historical wording and student notes under Section 23.4.

---

## 36. Final acceptance criterion

Continue correcting, testing, and visually inspecting until a fresh review finds **no remaining issue worth correcting within the requested scope**.

In the final delivery, distinguish clearly between verified behavior, explicit modeling assumptions, limitations of the browser/test environment, and anything not independently tested.

Do not claim that a file is “perfect” or universally correct merely because the completed test suite passes.

---

## Recommended use in future prompts

When this file is available in the Project sources, use it only for prompts whose task is to create or revise an educational interactive Power Electronics HTML. Do not invoke it merely because another task concerns the same course or subject. For an applicable HTML task, the prompt does **not** need to repeat a compact copy of these requirements.

Use this short reference when helpful.

> **Follow all requirements in `Common_Power_Electronics_HTML_Requirements.md`. Treat them as mandatory unless I explicitly override a requirement in this prompt.**

Then add only the requirements specific to the educational interactive HTML resource being created or revised.
