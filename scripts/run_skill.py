#!/usr/bin/env python3
"""Python runner and input validator for prj-capacity-resource-allocation."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "446",
  "slug": "prj-capacity-resource-allocation",
  "title": "Realistic Team Capacity Planning and WIP Limit Enforcement",
  "description": "Builds realistic team capacity models accounting for PTO, support/KTLO overhead, and context-switching tax, paired with Work-In-Progress (WIP) limits to protect delivery predictability.",
  "category": "Operations, Projects & Leadership",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Team Roster & Working Days",
      "detail": "Headcount, roles, planning horizon (sprint or quarter), and planned PTO/holidays."
    },
    {
      "field": "Historical Overhead / KTLO",
      "detail": "Average % of time spent on support, incidents, tech debt, and recurring ops."
    },
    {
      "field": "Candidate Initiatives",
      "detail": "Ranked backlog of projects with rough effort estimates (person-weeks or story points)."
    },
    {
      "field": "Ramp Factors",
      "detail": "Any new hires or cross-training team members operating at partial velocity."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Calculate Gross and Net Available Capacity",
      "actions": [
        "Start with Gross Days (Headcount x Working Days in period) and subtract known PTO, company holidays, and new-hire ramp discounts.",
        "Apply the Focus Factor (typically 0.70-0.80) and subtract dedicated KTLO/support allocation to get Net Project Capacity."
      ]
    },
    {
      "stepTitle": "Stack-Rank Initiatives and Draw the Cut Line",
      "actions": [
        "Place candidate initiatives in strict priority order (1, 2, 3...) - no tied P1s.",
        "Sum effort estimates down the list and draw a hard capacity cut line at 85-90% of Net Project Capacity, leaving a 10-15% buffer."
      ]
    },
    {
      "stepTitle": "Check Skill-Specific Bottlenecks",
      "actions": [
        "Verify capacity by specialty (e.g., Data Eng, Design, QA) so a surplus of backend hours does not mask a frontend bottleneck.",
        "Flag critical single-person dependencies for cross-training or re-sequencing."
      ]
    },
    {
      "stepTitle": "Set and Enforce WIP Limits",
      "actions": [
        "Cap active concurrent projects at <= 1-2 major initiatives per sub-team (or <= 2 active tasks per IC).",
        "Institute a 'One In, One Out' intake rule: any new mid-quarter request requires pausing or dropping an active item."
      ]
    },
    {
      "stepTitle": "Track Planned vs. Actuals and Tune Quarterly",
      "actions": [
        "Compare planned vs. actual KTLO and project delivery at quarter-end to recalibrate the Focus Factor.",
        "Present trade-off options visually to sponsors whenever demand exceeds the cut line."
      ]
    }
  ],
  "rules": [
    "Net Capacity Formula: Net Capacity = (Gross Days - PTO - Holidays) x Focus Factor (0.75) - KTLO Allocation.",
    "Utilization Ceiling: never allocate >85% of Net Capacity to committed deliverables.",
    "Context-Switching Tax: each concurrent project beyond 2 reduces effective output by ~15-20% due to switching overhead."
  ],
  "pitfalls": [
    "Assuming 40 hours/week of pure project output per employee with zero allowance for meetings, Slack, or PTO.",
    "Allowing 6 'top priority' projects to run in parallel at 15% speed instead of finishing 2 at 100% speed.",
    "Accepting mid-cycle scope additions without visibly pushing something below the cut line."
  ],
  "checklist": [
    "Capacity Planning Model (Gross Days, PTO, Focus Factor, KTLO, Net Capacity by role).",
    "Stack-ranked Initiative Portfolio with explicit Cut Line and 10-15% buffer.",
    "Team WIP Limit Policy and 'One In, One Out' intake rule.",
    "Quarterly Planned-vs-Actual calibration summary."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
