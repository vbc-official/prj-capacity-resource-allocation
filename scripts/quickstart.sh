#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="446"
SKILL_SLUG="prj-capacity-resource-allocation"
REPO_URL="https://github.com/vbc-official/prj-capacity-resource-allocation.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Team Roster & Working Days" "Headcount, roles, planning horizon (sprint or quarter), and planned PTO/holidays."
  printf '  - %s: %s\n' "Historical Overhead / KTLO" "Average % of time spent on support, incidents, tech debt, and recurring ops."
  printf '  - %s: %s\n' "Candidate Initiatives" "Ranked backlog of projects with rough effort estimates (person-weeks or story points)."
  printf '  - %s: %s\n' "Ramp Factors" "Any new hires or cross-training team members operating at partial velocity."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Capacity Planning Model (Gross Days, PTO, Focus Factor, KTLO, Net Capacity by role)."
  printf '%s\n' "2. [ ] Stack-ranked Initiative Portfolio with explicit Cut Line and 10-15% buffer."
  printf '%s\n' "3. [ ] Team WIP Limit Policy and 'One In, One Out' intake rule."
  printf '%s\n' "4. [ ] Quarterly Planned-vs-Actual calibration summary."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
