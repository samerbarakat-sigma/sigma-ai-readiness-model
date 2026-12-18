# Sigma AI Readiness Model v1.0.0: first open release

The Sigma AI Readiness Model, an AI readiness and AI governance maturity model developed
by Prof. Samer Barakat, is now available as open, machine-readable data with a reference
scoring tool.

## What's included

- **Model specification** (JSON): 5 weighted dimensions, 25 sub-dimensions, 5 maturity levels
  (Absent → Leading), overall bands and a 0–100 Readiness Index.
- **Reference scorer** (Python, no dependencies): turns 25 scores into dimension scores, an
  overall band, critical items, and gaps ranked by their weighted impact on the overall score.
- **Standards crosswalk**: indicative mapping to ISO/IEC 42001 (clauses and Annex A), NIST AI
  RMF, EU AI Act articles, OECD AI Principles and the UNESCO Recommendation on the Ethics of AI.
- **JSON Schema** for assessment input, plus a fictional worked example.

## What sets it apart

- Built for the Middle East: it assesses **Arabic-language and cultural competence (D3.5)**
  and treats funding beyond the pilot (D1.4) and sustainability (D5.5) as scored
  capabilities. ISO and NIST assessments usually leave these out.
- Evidence-based: scores reflect what exists, not what is planned.
- Gap ranking by weighted impact shows which fix moves the overall score most.

## Try it

```bash
python3 scorer/sigma_score.py examples/example-scores.json
```

## Cite

Barakat, S. (2026). *The Sigma AI Readiness Model: A Circular Flow Framework for
Organizational AI Transformation*. SSRN. https://doi.org/10.2139/ssrn.6265058

Full guided assessments: https://sigma-ai-consulting.com

**Licenses:** model content CC BY 4.0, code MIT. A Sigma score measures readiness and
is not a certification.
