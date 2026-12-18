---
name: prj-capacity-resource-allocation
description: >-
  Use when: A team consistently commits to 100% of theoretical hours and misses quarterly or sprint targets every cycle. Builds realistic team capacity models accounting for PTO, support/KTLO overhead, and context-switching tax, paired with Work-In-Progress (WIP) limits to protect delivery predictability. Produces: Capacity Planning Model (Gross Days, PTO, Focus Factor, KTLO, Net Capacity by role). | Kích hoạt khi cần: Hoạch định năng lực đội ngũ thực tế và áp dụng giới hạn WIP - Xây dựng mô hình năng lực nhóm tính đủ ngày nghỉ, chi phí vận hành KTLO và hao hụt do chuyển ngữ cảnh, kết hợp giới hạn WIP để bảo vệ tính dự báo của tiến độ giao hàng..
---

# Realistic Team Capacity Planning and WIP Limit Enforcement (Hoạch định năng lực đội ngũ thực tế và áp dụng giới hạn WIP)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Operations, Projects & Leadership | **Repository:** `vbc-official/prj-capacity-resource-allocation`
> **VI Summary:** Xây dựng mô hình năng lực nhóm tính đủ ngày nghỉ, chi phí vận hành KTLO và hao hụt do chuyển ngữ cảnh, kết hợp giới hạn WIP để bảo vệ tính dự báo của tiến độ giao hàng.

## 1. When to Use / Khi nào kích hoạt
- A team consistently commits to 100% of theoretical hours and misses quarterly or sprint targets every cycle.
- Leadership keeps adding 'urgent' initiatives without removing existing work, causing burnout and stalled projects.
- Planning quarterly headcount or project staffing across competing product and operational streams.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Never plan to 100% utilization: queue theory proves that >85% utilization causes exponential wait times and missed deadlines.
- Explicitly budget for Keep-The-Lights-On (KTLO), bugs, meetings, and PTO before allocating project capacity.
- Stop starting and start finishing: enforce strict WIP limits per person and per team to cut context-switching waste.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Team Roster & Working Days** | Headcount, roles, planning horizon (sprint or quarter), and planned PTO/holidays. |
| **Historical Overhead / KTLO** | Average % of time spent on support, incidents, tech debt, and recurring ops. |
| **Candidate Initiatives** | Ranked backlog of projects with rough effort estimates (person-weeks or story points). |
| **Ramp Factors** | Any new hires or cross-training team members operating at partial velocity. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Net Capacity Formula: Net Capacity = (Gross Days - PTO - Holidays) x Focus Factor (0.75) - KTLO Allocation.
- Utilization Ceiling: never allocate >85% of Net Capacity to committed deliverables.
- Context-Switching Tax: each concurrent project beyond 2 reduces effective output by ~15-20% due to switching overhead.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Assuming 40 hours/week of pure project output per employee with zero allowance for meetings, Slack, or PTO.
- [!] Allowing 6 'top priority' projects to run in parallel at 15% speed instead of finishing 2 at 100% speed.
- [!] Accepting mid-cycle scope additions without visibly pushing something below the cut line.

### Verification Checklist
- [ ] Capacity Planning Model (Gross Days, PTO, Focus Factor, KTLO, Net Capacity by role).
- [ ] Stack-ranked Initiative Portfolio with explicit Cut Line and 10-15% buffer.
- [ ] Team WIP Limit Policy and 'One In, One Out' intake rule.
- [ ] Quarterly Planned-vs-Actual calibration summary.
