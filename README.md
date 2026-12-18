# Realistic Team Capacity Planning and WIP Limit Enforcement (Hoạch định năng lực đội ngũ thực tế và áp dụng giới hạn WIP)

> **Category / Danh mục:** Operations, Projects & Leadership | **Repository:** `vbc-official/prj-capacity-resource-allocation` | **License:** MIT

- **EN:** Builds realistic team capacity models accounting for PTO, support/KTLO overhead, and context-switching tax, paired with Work-In-Progress (WIP) limits to protect delivery predictability.
- **VI:** **Hoạch định năng lực đội ngũ thực tế và áp dụng giới hạn WIP** - Xây dựng mô hình năng lực nhóm tính đủ ngày nghỉ, chi phí vận hành KTLO và hao hụt do chuyển ngữ cảnh, kết hợp giới hạn WIP để bảo vệ tính dự báo của tiến độ giao hàng.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Realistic Team Capacity Planning and WIP Limit Enforcement** (**Hoạch định năng lực đội ngũ thực tế và áp dụng giới hạn WIP**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- A team consistently commits to 100% of theoretical hours and misses quarterly or sprint targets every cycle.
- Leadership keeps adding 'urgent' initiatives without removing existing work, causing burnout and stalled projects.
- Planning quarterly headcount or project staffing across competing product and operational streams.

**Sample Prompts (EN / VI):**
- *"Use `prj-capacity-resource-allocation` to execute Realistic Team Capacity Planning and WIP Limit Enforcement for my current project."*
- *"Áp dụng skill `prj-capacity-resource-allocation` (Hoạch định năng lực đội ngũ thực tế và áp dụng giới hạn WIP) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Realistic Team Capacity Planning and WIP Limit Enforcement."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Never plan to 100% utilization: queue theory proves that >85% utilization causes exponential wait times and missed deadlines.
- Explicitly budget for Keep-The-Lights-On (KTLO), bugs, meetings, and PTO before allocating project capacity.
- Stop starting and start finishing: enforce strict WIP limits per person and per team to cut context-switching waste.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Team Roster & Working Days** | Headcount, roles, planning horizon (sprint or quarter), and planned PTO/holidays. |
| **Historical Overhead / KTLO** | Average % of time spent on support, incidents, tech debt, and recurring ops. |
| **Candidate Initiatives** | Ranked backlog of projects with rough effort estimates (person-weeks or story points). |
| **Ramp Factors** | Any new hires or cross-training team members operating at partial velocity. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Team Roster & Working Days": "<Headcount, roles, planning horizon (sprint or qu>",
  "Historical Overhead / KTLO": "<Average % of time spent on support, incidents, t>",
  "Candidate Initiatives": "<Ranked backlog of projects with rough effort est>",
  "Ramp Factors": "<Any new hires or cross-training team members ope>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Calculate Gross and Net Available Capacity
  - Start with Gross Days (Headcount x Working Days in period) and subtract known PTO, company holidays, and new-hire ramp discounts.
  - Apply the Focus Factor (typically 0.70-0.80) and subtract dedicated KTLO/support allocation to get Net Project Capacity.

### Step 2: Stack-Rank Initiatives and Draw the Cut Line
  - Place candidate initiatives in strict priority order (1, 2, 3...) - no tied P1s.
  - Sum effort estimates down the list and draw a hard capacity cut line at 85-90% of Net Project Capacity, leaving a 10-15% buffer.

### Step 3: Check Skill-Specific Bottlenecks
  - Verify capacity by specialty (e.g., Data Eng, Design, QA) so a surplus of backend hours does not mask a frontend bottleneck.
  - Flag critical single-person dependencies for cross-training or re-sequencing.

### Step 4: Set and Enforce WIP Limits
  - Cap active concurrent projects at <= 1-2 major initiatives per sub-team (or <= 2 active tasks per IC).
  - Institute a 'One In, One Out' intake rule: any new mid-quarter request requires pausing or dropping an active item.

### Step 5: Track Planned vs. Actuals and Tune Quarterly
  - Compare planned vs. actual KTLO and project delivery at quarter-end to recalibrate the Focus Factor.
  - Present trade-off options visually to sponsors whenever demand exceeds the cut line.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Net Capacity Formula: Net Capacity = (Gross Days - PTO - Holidays) x Focus Factor (0.75) - KTLO Allocation.
- Utilization Ceiling: never allocate >85% of Net Capacity to committed deliverables.
- Context-Switching Tax: each concurrent project beyond 2 reduces effective output by ~15-20% due to switching overhead.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Assuming 40 hours/week of pure project output per employee with zero allowance for meetings, Slack, or PTO.
- [!] Allowing 6 'top priority' projects to run in parallel at 15% speed instead of finishing 2 at 100% speed.
- [!] Accepting mid-cycle scope additions without visibly pushing something below the cut line.

### Verification Checklist
- [ ] Capacity Planning Model (Gross Days, PTO, Focus Factor, KTLO, Net Capacity by role).
- [ ] Stack-ranked Initiative Portfolio with explicit Cut Line and 10-15% buffer.
- [ ] Team WIP Limit Policy and 'One In, One Out' intake rule.
- [ ] Quarterly Planned-vs-Actual calibration summary.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/prj-capacity-resource-allocation.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\prj-capacity-resource-allocation` (Windows) or `~/.gemini/config/plugins/prj-capacity-resource-allocation` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/prj-capacity-resource-allocation/` into `.agents/skills/prj-capacity-resource-allocation` or `.claude/skills/prj-capacity-resource-allocation`.

### Repository Layout / Cấu trúc tệp
```text
prj-capacity-resource-allocation/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/prj-capacity-resource-allocation/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
