# Sigma AI Readiness Model

**An open, scored AI readiness and AI governance maturity model for organizations, built in the Middle East and mapped to ISO/IEC 42001, NIST AI RMF, the EU AI Act, OECD and UNESCO.**

Created by **Prof. Samer Barakat** ([ORCID 0000-0002-1475-9259](https://orcid.org/0000-0002-1475-9259)), Sigma AI Consulting.

[![Paper: SSRN](https://img.shields.io/badge/paper-SSRN%206265058-blue)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6265058)
[![Model: CC BY 4.0](https://img.shields.io/badge/model-CC%20BY%204.0-lightgrey)](LICENSE-MODEL.md)
[![Code: MIT](https://img.shields.io/badge/code-MIT-green)](LICENSE)
<!-- After the first Zenodo release, add the DOI badge here:
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.XXXXXXX.svg)](https://doi.org/10.5281/zenodo.XXXXXXX) -->

---

## What it is

Most AI governance frameworks stop at principles. The Sigma AI Readiness Model turns them into **a number an executive can act on**: a weighted maturity score for each dimension, an overall readiness band, a 0–100 Readiness Index, and a ranked list of the gaps that move the score most.

This repository publishes the model's structure in machine-readable form, a reference scoring implementation, and a crosswalk to the main international AI standards, so researchers, auditors, consultants and tool builders can use, cite and build on it.

## The model at a glance

| # | Dimension | Weight | Core question |
|---|-----------|:------:|---------------|
| D1 | Strategy & Leadership | **25%** | Does AI have direction, ownership and funding? |
| D2 | Governance, Ethics & Risk | **20%** | Are AI decisions controlled, ethical and defensible? |
| D3 | People, Skills & Culture | **20%** | Can the organization actually use AI? |
| D4 | Data, Technology & Third-Party | **20%** | Is the data and technology foundation trustworthy? |
| D5 | Operations, Monitoring & Sustainability | **15%** | Does AI hold up after go-live? |

Each dimension has five sub-dimensions (25 in total), listed in [`model/sigma-model.json`](model/sigma-model.json). Among them are items the international frameworks usually leave out: **funding beyond the pilot (D1.4)**, **Arabic-language and cultural competence (D3.5)**, and **environmental, financial and continuity sustainability (D5.5)**.

Strategy carries the heaviest weight because in the region the binding constraint is rarely technical capability; it is whether leadership has committed direction and money. Operations carries the lightest because an organization can be ready to govern AI before it has a large production estate to monitor.

### Maturity levels (each sub-dimension is scored 0–4)

| Score | Level | Meaning |
|:-----:|-------|---------|
| 0 | **Absent** | The capability does not exist in any recognizable form |
| 1 | **Foundational** | Isolated, informal and dependent on individuals |
| 2 | **Developing** | Documented in parts, applied inconsistently |
| 3 | **Established** | Standardized, resourced and routinely applied |
| 4 | **Leading** | Measured, continuously improved and externally demonstrable |

### Overall bands (weighted score on the 0–4 scale)

| Weighted score | Band |
|---|---|
| 0.00 – 0.49 | Absent |
| 0.50 – 1.49 | Foundational |
| 1.50 – 2.49 | Developing |
| 2.50 – 3.49 | Established |
| 3.50 – 4.00 | Leading |

**Readiness Index** = weighted score ÷ 4 × 100, rounded.

## Quick start

Requires Python 3.8+ and nothing else.

```bash
git clone https://github.com/samerbarakat-sigma/sigma-ai-readiness-model.git
cd sigma-ai-readiness-model
python3 scorer/sigma_score.py examples/example-scores.json
```

Output for the fictional example organization:

```
Overall: 1.73/4.00   Index: 43/100   Band: DEVELOPING
D1 Strategy & Leadership                   25%    2.20    Developing
D2 Governance, Ethics & Risk               20%    1.60    Developing
D3 People, Skills & Culture                20%    1.60    Developing
D4 Data, Technology & Third-Party          20%    1.80    Developing
D5 Operations, Monitoring & Sustainability  15%    1.20  Foundational
```

Other options:

```bash
python3 scorer/sigma_score.py my-scores.json --target 3 --output result.json   # full JSON result
python3 scorer/sigma_score.py my-scores.json --json                            # print JSON
```

Input is a JSON object mapping sub-dimension IDs (`D1.1` … `D5.5`) to scores 0–4, optionally with an evidence note. See [`schema/scores.schema.json`](schema/scores.schema.json). Leave out any item you did not assess rather than scoring it 0: absent and unmeasured are different findings.

Gaps are ranked by **weighted impact**, the improvement in the overall score from closing that gap, which is often not the lowest raw score.

## Repository contents

| Path | What it holds |
|---|---|
| [`model/sigma-model.json`](model/sigma-model.json) | Dimensions, weights, 25 sub-dimensions, maturity levels and bands |
| [`scorer/sigma_score.py`](scorer/sigma_score.py) | Reference scoring: weighted means, band, Readiness Index, ranked gaps |
| [`schema/scores.schema.json`](schema/scores.schema.json) | JSON Schema for assessment input |
| [`examples/example-scores.json`](examples/example-scores.json) | A complete fictional assessment |
| [`mappings/standards-crosswalk.md`](mappings/standards-crosswalk.md) | Crosswalk to ISO/IEC 42001, NIST AI RMF, EU AI Act, OECD, UNESCO ([JSON](mappings/standards-crosswalk.json)) |
| [`CITATION.cff`](CITATION.cff) | How to cite this work |

## Government and public-sector version (Sigma-GRF)

The **Sigma AI Government Readiness Framework (Sigma-GRF)** adapts the model for public organizations. It regroups the five dimensions into five government pillars: AI Strategy & Leadership; AI Governance & Accountability; People & AI Capability; Data & Technology Readiness; and Ethics, Risk & Compliance. It addresses procurement and vendor governance, public transparency and explainability, and cross-agency data sovereignty, keeping the same 0–4 scale and Absent-to-Leading bands. Its output runs **Government AI Readiness Score → Maturity Level → Governance Gaps → Priority Actions → AI Governance Roadmap**.

Open-access paper: [doi.org/10.5281/zenodo.21959838](https://doi.org/10.5281/zenodo.21959838)

## What is open, and what is in the platforms

This repository covers the model's **structure and scoring method**. The full assessment instrument (level statements for each of the 25 sub-dimensions, evidence requirements, the question bank, sector benchmarks, regional regulatory overlays, reports and roadmaps) is delivered through the Sigma platforms:

- **[Sigma AI Consulting](https://sigma-ai-consulting.com)**: AI Decision Intelligence Platform for governance, benchmarking and compliance navigation
- **Sigma Academic Edition**: accreditation-aligned teaching tool for universities
- **Sigma Law**: AI liability scanning and legal compliance tooling for law firms
- **Sigma Ethics**: built around the SAEEM ethics framework
- **Sigma NGO**: AI readiness and funding-discovery tooling for nonprofits

Full reference page: <https://sigma-ai-consulting.com/ai-readiness-model/>. For a guided assessment, academic access or partnership enquiries, visit <https://sigma-ai-consulting.com>.

## Important limits

- A Sigma score measures **readiness**. It is **not a certification** of conformity with ISO/IEC 42001 or any other standard. Only an accredited certification body can certify.
- The standards crosswalk is indicative, and nothing in this repository is legal advice.
- Score what exists, not what is planned, and resolve uncertain evidence downward.

## Citation

If you use the model, the scorer or the crosswalk, please cite:

> Barakat, S. (2026). *The Sigma AI Readiness Model: A Circular Flow Framework for Organizational AI Transformation*. SSRN. https://doi.org/10.2139/ssrn.6265058

For the government framework, cite:

> Barakat, S. (2026). *The Sigma AI Government Readiness Framework: A Five-Pillar Maturity Model for Public-Sector AI Governance* (Version 3). Zenodo. https://doi.org/10.5281/zenodo.21959838

GitHub's **"Cite this repository"** button (from [`CITATION.cff`](CITATION.cff)) gives APA and BibTeX for the software release.

## Author

**Prof. Samer Barakat** is Full Professor of MIS and Digital Business at Applied Science Private University (Amman, Jordan), with 27+ years in MIS and Digital Business. He is the founder of Sigma AI Consulting and sole developer of the Sigma platform ecosystem, President of Nazaaha (the Arab Council for Supporting Publishing Ethics and Scientific Integrity), and author of the Sigma Series of books on AI governance and ethics.

- Profile: <https://sigma-ai-consulting.com/samer-barakat.html>
- ORCID: <https://orcid.org/0000-0002-1475-9259>

### Books in the Sigma Series

| Title | Volume | Link |
|---|---|---|
| The Governance Gap: Why AI Readiness Starts With Leadership, Not Technology | I | [Amazon](https://www.amazon.com/Governance-Gap-Readiness-Leadership-Technology-ebook/dp/B0H3G3ZWBQ) |
| The Ethical Machine: AI Ethics, Accountability, and Governance for Practitioners | II | [Amazon](https://www.amazon.com/dp/B0H42RYZDK) |
| AI for NGOs: A Practical Guide to Fundraising, Grant Writing, and Organizational Transformation | — | [Amazon](https://www.amazon.com/dp/B0HD9YWW51) |

### Related work by the author

- Barakat, S., Yaghi, K., & El Emary, I. (2026). A structured measurement instrument for assessing generative engine optimization readiness: Design, operationalization, and pilot application in the Arab digital economy. *Proceedings on Engineering Sciences*. https://doi.org/10.24874/PES08.04A.001

## Contributing

Issues are welcome for errors in the crosswalk, scorer bugs, and proposals for sector or jurisdiction mappings. Changes to weights, sub-dimensions or level definitions are made by the model author and released as new versions.

## License

- **Model content** (`model/`, `mappings/`, `schema/`, documentation): [Creative Commons Attribution 4.0 International](LICENSE-MODEL.md). You may use and adapt it with attribution to Samer Barakat and a citation of the paper above.
- **Code** (`scorer/`): [MIT License](LICENSE).

"Sigma AI Readiness Model" and "Sigma AI Consulting" are names of Sigma AI Consulting. Adapted versions must not be presented as the official model.
