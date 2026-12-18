# Standards crosswalk

How the five dimensions and 25 sub-dimensions of the Sigma AI Readiness Model relate to
ISO/IEC 42001, the NIST AI Risk Management Framework, the EU AI Act, the OECD AI
Principles and the UNESCO Recommendation on the Ethics of AI.

> **Indicative, not a conformity assessment.** The Sigma model measures readiness. A high
> dimension score suggests likely readiness for the related clauses or articles, not
> compliance with them. Only an accredited body can certify conformity to ISO/IEC 42001.
> Nothing here is legal advice.

A machine-readable version is in [`standards-crosswalk.json`](standards-crosswalk.json).

## Quick reference

| Sigma dimension | ISO/IEC 42001 | NIST AI RMF | EU AI Act (principal articles) |
|---|---|---|---|
| D1 Strategy & Leadership | Cl. 4, 5, 6; A.2, A.3 | GOVERN 1 | Art. 17 |
| D2 Governance, Ethics & Risk | Cl. 6.1; A.2, A.3, A.5, A.9 | GOVERN, MAP | Arts. 5, 6, 9, 14, 26, 27 |
| D3 People, Skills & Culture | Cl. 7.2, 7.3; A.4 | GOVERN 2, 3, 4 | Arts. 4, 14 |
| D4 Data, Technology & Third-Party | Cl. 8; A.6, A.7, A.10 | MAP, MEASURE | Arts. 10, 15, 25 |
| D5 Operations, Monitoring & Sustainability | Cl. 9, 10; A.6, A.8 | MEASURE, MANAGE | Arts. 12, 17, 19, 72, 73 |

## ISO/IEC 42001 — AI management system

**Management system clauses**

| Clause | Sigma sub-dimensions |
|---|---|
| Cl. 4 Context | D1.1, D2.5 |
| Cl. 5 Leadership | D1.2, D2.2, D3.3 |
| Cl. 6 Planning | D1.3, D2.3, D2.4 |
| Cl. 7 Support | D1.4, D3.1, D3.2, D5.4 |
| Cl. 8 Operation | D4 (all), D5.1 |
| Cl. 9 Performance evaluation | D1.5, D2.5, D5.2 |
| Cl. 10 Improvement | D5.3; level-4 evidence across all dimensions |

**Annex A controls**

| Control | Sigma sub-dimensions |
|---|---|
| A.2 AI policy | D2.2 |
| A.3 Internal organization | D2.1, D3.3 |
| A.4 Resources | D1.4, D3.2, D4.3 |
| A.5 AI system impact assessment | D2.3, D2.4 |
| A.6 AI system life cycle | D4.3, D5.1, D5.4 |
| A.7 Data for AI systems | D4.1, D4.2 |
| A.8 Information for interested parties | D2.3, D5.4 |
| A.9 Use of AI systems | D2.2, D3.1 |
| A.10 Third-party relationships | D4.5 |

## NIST AI Risk Management Framework

| Function | Sigma sub-dimensions |
|---|---|
| GOVERN | D1.2, D2.1, D2.2, D2.5, D3.1, D3.2, D3.3, D3.4, D4.5 |
| MAP | D2.3, D2.4, D4.1 |
| MEASURE | D2.3, D4.4, D5.2 |
| MANAGE | D4.5, D5.1, D5.3 |

## EU AI Act

| Article | Sigma sub-dimensions |
|---|---|
| Art. 4 AI literacy | D3.1 |
| Art. 5 Prohibited practices | D2.4 |
| Art. 6 and Annex III High-risk classification | D2.4 |
| Art. 9 Risk management system | D2.4 |
| Art. 10 Data and data governance | D4.1, D4.2 |
| Art. 12 Record-keeping | D5.4 |
| Art. 13 Transparency and information | D2.3, D5.4 |
| Art. 14 Human oversight | D2.3, D3.3 |
| Art. 15 Accuracy, robustness and cybersecurity | D4.4, D5.2 |
| Art. 17 Quality management system | D1.2, D5.1 |
| Art. 19 Automatically generated logs | D5.4 |
| Art. 25 Responsibilities along the value chain | D4.5 |
| Art. 26 Deployer obligations | D2.1, D3.3 |
| Art. 27 Fundamental rights impact assessment | D2.3, D2.4 |
| Art. 50 Transparency for certain AI systems | D2.3 |
| Arts. 51–56 General-purpose AI models | D4.5 |
| Arts. 72–73 Post-market monitoring and serious incidents | D5.2, D5.3 |

Application dates under the EU AI Act have been phased and partly revised; check the
current timeline before treating any article as an obligation.

## OECD AI Principles

| Principle | Sigma sub-dimensions |
|---|---|
| Inclusive growth, sustainable development and well-being | D1.1, D5.5 |
| Human rights and democratic values, including fairness and privacy | D2.3, D4.2 |
| Transparency and explainability | D2.3, D5.4 |
| Robustness, security and safety | D4.4, D5.2 |
| Accountability | D2.1, D3.3, D5.3 |

## UNESCO Recommendation on the Ethics of AI

| Value / principle | Sigma sub-dimensions |
|---|---|
| Proportionality and do no harm | D2.4 |
| Safety and security | D4.4 |
| Fairness and non-discrimination | D2.3 |
| Sustainability | D5.5 |
| Right to privacy and data protection | D4.2 |
| Human oversight and determination | D2.3, D3.3 |
| Transparency and explainability | D2.3 |
| Responsibility and accountability | D2.1, D5.3 |
| Awareness and literacy | D3.1 |
| Multi-stakeholder and adaptive governance | D2.1, D3.4 |

UNESCO's Readiness Assessment Methodology works at national level; the Sigma model works
at organizational level. The two are complementary, not interchangeable.

## Coverage the international frameworks usually miss

Three Sigma sub-dimensions are rarely covered by ISO/IEC 42001 or NIST AI RMF work and
should be assessed directly:

- **D1.4** Investment, funding and resourcing model
- **D3.5** Arabic-language and cultural competence
- **D5.5** Sustainability — environmental, financial and continuity
