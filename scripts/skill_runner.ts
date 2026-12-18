import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
