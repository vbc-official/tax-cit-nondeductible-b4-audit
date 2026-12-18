#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="036"
SKILL_SLUG="tax-cit-nondeductible-b4-audit"
REPO_URL="https://github.com/vbc-official/tax-cit-nondeductible-b4-audit.git"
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
  printf '  - %s: %s\n' "Sổ cái chi tiết chi phí" "Toàn bộ sổ chi tiết các tài khoản đầu 6 (621, 622, 627, 632, 635, 641, 642) và TK 811."
  printf '  - %s: %s\n' "Hồ sơ nhân sự & lương thưởng" "Hợp đồng lao động, quy chế lương thưởng, bảng chấm công, bảng lương và chứng từ chi trả thực tế."
  printf '  - %s: %s\n' "Bảng khấu hao & hóa đơn >= 5 triệu" "Bảng tính khấu hao TSCĐ, danh sách hóa đơn >= 5 triệu chưa có chứng từ thanh toán không dùng tiền mặt."
  printf '  - %s: %s\n' "Hồ sơ phạt & lãi vay" "Quyết định xử phạt hành chính, chứng từ nộp tiền chậm nộp thuế, khế ước vay vốn."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng kê chi tiết các khoản chi không được trừ Chỉ tiêu B4 (theo từng tài khoản và nhóm luật định)."
  printf '%s\n' "2. [ ] Bảng kiểm tra quỹ lương, thưởng thực chi trước 31/03 và trần phúc lợi 01 tháng lương."
  printf '%s\n' "3. [ ] Danh sách hóa đơn >= 5 triệu đồng thanh toán tiền mặt bị loại khỏi chi phí hợp lệ."
  printf '%s\n' "4. [ ] Báo cáo đề xuất khắc phục chứng từ (nếu còn kịp bổ sung trước ngày nộp quyết toán)."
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
