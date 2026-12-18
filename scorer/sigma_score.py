#!/usr/bin/env python3
"""Sigma AI Readiness Model — weighted scoring, band assignment, gap ranking.

Reference implementation of the Sigma AI Readiness Model v1.0.0
(c) 2026 Samer Barakat / Sigma AI Consulting — MIT License.
Model: Barakat, S. (2026). The Sigma AI Readiness Model. SSRN. doi:10.2139/ssrn.6265058
https://sigma-ai-consulting.com

Usage:
    python3 scorer/sigma_score.py scores.json
    python3 scorer/sigma_score.py scores.json --output report-data.json
    python3 scorer/sigma_score.py scores.json --target 3        # target level for gap analysis

Input: a JSON object mapping sub-dimension IDs to scores. Two accepted shapes,
which may be mixed in the same file:

    {"D1.1": 3, "D1.2": {"score": 2, "evidence": "Draft policy, unapproved"}}

Scores are integers 0-4. Omit a sub-dimension entirely if it was not assessed —
the dimension mean is then taken over the items present, and the omission is
reported. Do not score an unassessed item 0; absent and unmeasured are different
findings.
"""

import argparse
import json
import sys

WEIGHTS = {
    "D1": 0.25,
    "D2": 0.20,
    "D3": 0.20,
    "D4": 0.20,
    "D5": 0.15,
}

DIMENSION_NAMES = {
    "D1": "Strategy & Leadership",
    "D2": "Governance, Ethics & Risk",
    "D3": "People, Skills & Culture",
    "D4": "Data, Technology & Third-Party",
    "D5": "Operations, Monitoring & Sustainability",
}

SUB_DIMENSIONS = {
    "D1.1": "AI vision and business-case linkage",
    "D1.2": "Executive sponsorship and board-level ownership",
    "D1.3": "Portfolio prioritization and use-case pipeline",
    "D1.4": "Investment, funding and resourcing model",
    "D1.5": "Value measurement and benefits realization",
    "D2.1": "Governance structure, mandate and decision rights",
    "D2.2": "Policy, standards and lifecycle controls",
    "D2.3": "Ethics framework and human oversight",
    "D2.4": "AI risk management and use-case classification",
    "D2.5": "Regulatory compliance, legal and audit readiness",
    "D3.1": "Workforce AI literacy",
    "D3.2": "Specialist capability and talent pipeline",
    "D3.3": "Role clarity and accountability",
    "D3.4": "Change management and adoption culture",
    "D3.5": "Arabic-language and cultural competence",
    "D4.1": "Data governance, quality and lineage",
    "D4.2": "Data protection, privacy, residency and sovereignty",
    "D4.3": "Platform, infrastructure and architecture",
    "D4.4": "Security of AI systems",
    "D4.5": "Third-party, vendor and model supply chain",
    "D5.1": "Deployment and release discipline",
    "D5.2": "Performance, drift and quality monitoring",
    "D5.3": "Incident management, escalation and redress",
    "D5.4": "Documentation, logging and evidence retention",
    "D5.5": "Sustainability — environmental, financial and continuity",
}

# Lower bound of each band on the 0-4 scale, highest first.
BANDS = [
    (3.50, "Leading"),
    (2.50, "Established"),
    (1.50, "Developing"),
    (0.50, "Foundational"),
    (0.00, "Absent"),
]

MAX_SCORE = 4


def band_for(score):
    for threshold, name in BANDS:
        if score >= threshold:
            return name
    return "Absent"


def parse_scores(raw):
    """Normalize input into {id: {"score": int, "evidence": str}} and validate."""
    parsed = {}
    errors = []

    for key, value in raw.items():
        sid = key.strip().upper()
        if sid not in SUB_DIMENSIONS:
            errors.append(f"Unknown sub-dimension ID: {key}")
            continue

        if isinstance(value, dict):
            score = value.get("score")
            evidence = value.get("evidence", "")
        else:
            score = value
            evidence = ""

        if score is None:
            continue  # explicitly not assessed

        if not isinstance(score, int) or isinstance(score, bool):
            errors.append(f"{sid}: score must be an integer 0-4, got {score!r}")
            continue
        if not 0 <= score <= MAX_SCORE:
            errors.append(f"{sid}: score must be 0-4, got {score}")
            continue

        parsed[sid] = {"score": score, "evidence": evidence}

    return parsed, errors


def analyze(scores, target=3):
    dimensions = {}
    weighted_total = 0.0
    weight_present = 0.0

    for dim, weight in WEIGHTS.items():
        items = {
            sid: data for sid, data in scores.items() if sid.startswith(dim + ".")
        }
        expected = [s for s in SUB_DIMENSIONS if s.startswith(dim + ".")]
        missing = [s for s in expected if s not in items]

        if not items:
            dimensions[dim] = {
                "name": DIMENSION_NAMES[dim],
                "weight": weight,
                "score": None,
                "band": None,
                "assessed": 0,
                "missing": missing,
            }
            continue

        values = [d["score"] for d in items.values()]
        mean = sum(values) / len(values)
        weighted_total += mean * weight
        weight_present += weight

        dimensions[dim] = {
            "name": DIMENSION_NAMES[dim],
            "weight": weight,
            "score": round(mean, 2),
            "band": band_for(mean),
            "assessed": len(values),
            "missing": missing,
            "min": min(values),
            "max": max(values),
            "spread": max(values) - min(values),
        }

    # Renormalize if whole dimensions are unassessed, so the overall score stays
    # on the 0-4 scale rather than being silently depressed by absent dimensions.
    if weight_present == 0:
        overall = None
    elif abs(weight_present - 1.0) > 1e-9:
        overall = round(weighted_total / weight_present, 2)
    else:
        overall = round(weighted_total, 2)

    gaps = []
    for sid, data in scores.items():
        if data["score"] >= target:
            continue
        dim = sid.split(".")[0]
        shortfall = target - data["score"]
        # Weighted impact of closing this one gap on the overall score.
        impact = shortfall * WEIGHTS[dim] / 5
        gaps.append(
            {
                "id": sid,
                "name": SUB_DIMENSIONS[sid],
                "dimension": DIMENSION_NAMES[dim],
                "current": data["score"],
                "target": target,
                "shortfall": shortfall,
                "weighted_impact": round(impact, 4),
                "evidence": data["evidence"],
            }
        )
    gaps.sort(key=lambda g: (-g["weighted_impact"], g["id"]))

    critical = [
        {"id": sid, "name": SUB_DIMENSIONS[sid], "score": d["score"]}
        for sid, d in sorted(scores.items())
        if d["score"] <= 1
    ]

    return {
        "overall": {
            "weighted_score": overall,
            "band": band_for(overall) if overall is not None else None,
            "readiness_index": round(overall / MAX_SCORE * 100) if overall is not None else None,
            "items_assessed": len(scores),
            "items_total": len(SUB_DIMENSIONS),
        },
        "dimensions": dimensions,
        "gaps": gaps,
        "critical_items": critical,
        "target_level": target,
    }


def render(result):
    out = []
    o = result["overall"]

    out.append("SIGMA AI READINESS — RESULT")
    out.append("=" * 62)
    if o["weighted_score"] is None:
        out.append("No scores supplied.")
        return "\n".join(out)

    out.append(
        f"Overall: {o['weighted_score']:.2f}/4.00   "
        f"Index: {o['readiness_index']}/100   Band: {o['band'].upper()}"
    )
    out.append(f"Assessed: {o['items_assessed']} of {o['items_total']} sub-dimensions")
    out.append("")

    out.append(f"{'DIMENSION':<42}{'WT':>5}{'SCORE':>8}{'BAND':>14}")
    out.append("-" * 69)
    for dim in sorted(result["dimensions"]):
        d = result["dimensions"][dim]
        if d["score"] is None:
            out.append(f"{dim} {d['name']:<38}{d['weight']:>5.0%}{'—':>8}{'not assessed':>14}")
            continue
        bar = "█" * int(round(d["score"] * 4)) + "·" * (16 - int(round(d["score"] * 4)))
        out.append(
            f"{dim} {d['name']:<38}{d['weight']:>5.0%}{d['score']:>8.2f}{d['band']:>14}"
        )
        spread_note = f"  spread {d['min']}–{d['max']}" if d["spread"] >= 2 else ""
        out.append(f"     {bar}{spread_note}")
    out.append("")

    if result["critical_items"]:
        out.append("CRITICAL — scored at or below Foundational:")
        for c in result["critical_items"]:
            out.append(f"  {c['id']}  {c['name']} ({c['score']})")
        out.append("")

    out.append(f"PRIORITY GAPS (target level {result['target_level']}, ranked by weighted impact)")
    out.append("-" * 69)
    if not result["gaps"]:
        out.append("  None — all assessed items are at or above target.")
    for i, g in enumerate(result["gaps"][:10], 1):
        out.append(
            f"{i:>2}. {g['id']}  {g['name'][:44]:<44} {g['current']}→{g['target']}  "
            f"+{g['weighted_impact']:.3f}"
        )
    if len(result["gaps"]) > 10:
        out.append(f"    … and {len(result['gaps']) - 10} more")
    out.append("")

    missing_all = [
        s for d in result["dimensions"].values() for s in d.get("missing", [])
    ]
    if missing_all:
        out.append(f"NOT ASSESSED ({len(missing_all)}): {', '.join(sorted(missing_all))}")
        out.append("Dimension means are taken over assessed items only.")

    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description="Score a Sigma AI Readiness assessment.")
    ap.add_argument("scores", help="path to JSON file of sub-dimension scores")
    ap.add_argument("--output", help="write full result JSON to this path")
    ap.add_argument(
        "--target",
        type=int,
        default=3,
        choices=range(0, 5),
        help="target maturity level for gap analysis (default: 3)",
    )
    ap.add_argument("--json", action="store_true", help="print JSON instead of a table")
    args = ap.parse_args()

    try:
        with open(args.scores, encoding="utf-8") as f:
            raw = json.load(f)
    except json.JSONDecodeError as e:
        sys.exit(f"Could not parse {args.scores}: {e}")
    except OSError as e:
        sys.exit(f"Could not read {args.scores}: {e}")

    if not isinstance(raw, dict):
        sys.exit("Input must be a JSON object mapping sub-dimension IDs to scores.")

    # Tolerate a wrapper object so the same file can carry engagement metadata.
    if "scores" in raw and isinstance(raw["scores"], dict):
        raw = raw["scores"]

    scores, errors = parse_scores(raw)
    for err in errors:
        print(f"warning: {err}", file=sys.stderr)
    if not scores:
        sys.exit("No valid scores found.")

    result = analyze(scores, target=args.target)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        print(f"Wrote {args.output}", file=sys.stderr)

    print(json.dumps(result, indent=2, ensure_ascii=False) if args.json else render(result))


if __name__ == "__main__":
    main()
