# Interactive HTML Learning Resources for Power Electronics

**Alejandro Gómez Yepes · Universidade de Vigo**  
Version **1.1** · 26 December 2026 · English, Spanish and Galician

[Open the laboratories](https://agyepes.github.io/power-electronics-interactive-html/) · [Download version 1.1](https://github.com/agyepes/power-electronics-interactive-html/releases/download/v1.1/Interactive_HTML_Learning_Resources_for_Power_Electronics_v1.1.zip) · [Read the user guide](https://agyepes.github.io/power-electronics-interactive-html/DOCUMENTATION.html) · [View the GitHub release](https://github.com/agyepes/power-electronics-interactive-html/releases/tag/v1.1) · [View the Zenodo archive](https://doi.org/10.5281/zenodo.25665873)

Explore **16 interactive laboratories and 257 self-assessment questions**. Predict the effect of a circuit change, adjust a parameter and compare the current paths, waveforms and calculated values with your prediction.

| Labs | Topics |
| --- | --- |
| 01–05 | Power semiconductor devices, control and protection, mean and RMS values, Fourier harmonics and balanced three-phase systems |
| 06–09 | Single-phase and three-phase diode rectifiers in half-wave and full-wave configurations |
| 10–13 | Single-phase and three-phase thyristor rectifiers in half-wave and full-wave configurations |
| 14–16 | Single-phase half-bridge, single-phase full-bridge and three-phase voltage-source inverters |

## What changed in 1.1

The three new inverter labs add 63 questions. Students can compare switching patterns, explore pulse-width modulation and dead time, and switch between floating star and delta loads in the three-phase lab. All eight rectifier labs now offer optional freewheeling on series loads and a switch for forward voltage drops. See the [change log](collection/CHANGELOG.md) for improvements to navigation, feedback, mobile layouts, printing and local saving.

## Offline use and saved work

Extract the complete ZIP into one folder and open `index.html` in a modern browser with JavaScript enabled. Keep the filenames unchanged.

**Before upgrading, export your work, especially from an open copy of Lab 03 in version 1.0.1.** That edition kept work in Lab 03 only while the page was open. All 16 labs in 1.1 can save work locally when browser storage is available. Work does not synchronise between browsers, devices or online and offline copies. Export notes and answers as TXT and numerical data as CSV where offered.

## Citation and downloads

> Gómez Yepes, A. (2026). *Interactive HTML Learning Resources for Power Electronics* (Version 1.1) [Interactive educational resources]. Zenodo. [10.5281/zenodo.25665873](https://doi.org/10.5281/zenodo.25665873)

Use the DOI for the version you used. The [collection DOI](https://doi.org/10.5281/zenodo.23244290) covers all editions. See [CITATION.cff](CITATION.cff) and the [citation guide](collection/CITATION.md).

The complete course ZIP contains 31 files. Download the named ZIP and its [companion checksum](https://github.com/agyepes/power-electronics-interactive-html/releases/download/v1.1/Interactive_HTML_Learning_Resources_for_Power_Electronics_v1.1.zip.sha256) from the release. GitHub also generates source archives that include repository maintenance files.

```text
445d27f4aa7743bfe3900805fa6a314e4e48c45e4295ffad324633d6eae1f5aa  Interactive_HTML_Learning_Resources_for_Power_Electronics_v1.1.zip
```

| Earlier edition | GitHub | Zenodo |
| --- | --- | --- |
| 1.0.1 · 10 October 2026 | [Release 1.0.1](https://github.com/agyepes/power-electronics-interactive-html/releases/tag/v1.0.1) | [10.5281/zenodo.23284179](https://doi.org/10.5281/zenodo.23284179) |
| 1.0 · 7 October 2026, archived 8 October | [Release 1.0](https://github.com/agyepes/power-electronics-interactive-html/releases/tag/v1.0) | [10.5281/zenodo.23244291](https://doi.org/10.5281/zenodo.23244291) |

## Licences and authorship

[CC BY 4.0](collection/LICENSE-CONTENT.txt) covers original teaching material, diagrams, questions, explanations, documentation and collection metadata. [MIT](collection/LICENSE-CODE.txt) covers original implementation code, including JavaScript, CSS and structural HTML. These licences apply to different components within the same HTML files. Student work and third-party material retain their own rights. See the [licence scopes](collection/LICENSING.txt) and [third-party notices](collection/THIRD_PARTY_NOTICES.txt).

Alejandro Gómez Yepes used ChatGPT (OpenAI) and Claude (Anthropic) to assist in developing and refining the resources. This acknowledgement does not imply collaboration with or endorsement by either company.

## Maintaining the collection

The `collection` directory contains the exact contents of the course ZIP. The [manifest](collection/MANIFEST.json) records the build and its 29 payload files. The [checksum list](collection/SHA256SUMS.txt) covers all 30 other files, including the manifest. The Zenodo record supplies the publication date and version DOI for this build.

Run `python scripts/verify_collection.py` to check the package. GitHub Pages serves the files from the root of `gh-pages`, alongside `.nojekyll` and `.gitattributes`. A push to `main` alone does not deploy the site. To publish the verified, committed files from `main`, run `python scripts/publish_collection.py` with Git and GitHub CLI authenticated for this repository.

For later editions, keep the existing HTML filenames stable, retain earlier tags and downloads, and create a new GitHub release. Use **New version** on the [Zenodo record](https://zenodo.org/records/25665873) and upload the same ZIP and checksum. Keep automatic GitHub archiving disabled to avoid duplicate Zenodo records. Update the repository citation metadata for the new DOI and check both public downloads.

CC BY 4.0 covers the original explanatory text in this README. MIT covers the original verification and publishing scripts.
