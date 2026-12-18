# Changelog

All notable changes to the Sigma AI Readiness Model are recorded here.
Versions follow [Semantic Versioning](https://semver.org): a change to weights,
sub-dimensions or level definitions is a major version.

## [1.0.0] — 2026-12-18

First public release.

### Added
- Machine-readable model specification (`model/sigma-model.json`): five weighted
  dimensions, 25 sub-dimensions, five maturity levels, overall bands and the
  Readiness Index.
- Reference scorer (`scorer/sigma_score.py`): weighted dimension and overall scores,
  maturity band, 0–100 Readiness Index, critical items, and gaps ranked by
  weighted impact. Python 3 standard library only.
- JSON Schema for assessment input (`schema/scores.schema.json`).
- Fictional worked example (`examples/example-scores.json`).
- Crosswalk to ISO/IEC 42001, NIST AI RMF, the EU AI Act, the OECD AI Principles
  and the UNESCO Recommendation on the Ethics of AI, in Markdown and JSON.
- `CITATION.cff` and Zenodo metadata for citation and DOI minting.
