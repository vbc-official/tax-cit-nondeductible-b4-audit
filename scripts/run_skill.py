#!/usr/bin/env python3
"""Python runner and input validator for tax-cit-nondeductible-b4-audit."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "036",
  "slug": "tax-cit-nondeductible-b4-audit",
  "title": "Rà soát chi phí không được trừ Chỉ tiêu B4 theo NĐ 320/2025/NĐ-CP",
  "description": "Kiểm toán chuyên sâu toàn bộ các khoản chi phí hạch toán trên sổ kế toán để sàng lọc chính xác các khoản chi không được trừ đưa vào Chỉ tiêu B4 trên Tờ khai 03/TNDN theo Nghị định 320/2025/NĐ-CP và Luật Thuế TNDN 67/2025/QH15.",
  "category": "Thuế & Kế toán Doanh nghiệp 2026",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Sổ cái chi tiết chi phí",
      "detail": "Toàn bộ sổ chi tiết các tài khoản đầu 6 (621, 622, 627, 632, 635, 641, 642) và TK 811."
    },
    {
      "field": "Hồ sơ nhân sự & lương thưởng",
      "detail": "Hợp đồng lao động, quy chế lương thưởng, bảng chấm công, bảng lương và chứng từ chi trả thực tế."
    },
    {
      "field": "Bảng khấu hao & hóa đơn >= 5 triệu",
      "detail": "Bảng tính khấu hao TSCĐ, danh sách hóa đơn >= 5 triệu chưa có chứng từ thanh toán không dùng tiền mặt."
    },
    {
      "field": "Hồ sơ phạt & lãi vay",
      "detail": "Quyết định xử phạt hành chính, chứng từ nộp tiền chậm nộp thuế, khế ước vay vốn."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra 3 điều kiện cốt lõi của mọi khoản chi",
      "actions": [
        "Điều kiện 1: Thực tế phát sinh liên quan đến hoạt động sản xuất, kinh doanh của doanh nghiệp.",
        "Điều kiện 2 & 3: Có đủ hóa đơn, chứng từ hợp pháp và có chứng từ thanh toán không dùng tiền mặt đối với hóa đơn mua HHDV từng lần có giá trị >= 5 triệu đồng (theo NĐ 320/2025)."
      ]
    },
    {
      "stepTitle": "Rà soát nhóm chi phí nhân sự, lương thưởng và phúc lợi",
      "actions": [
        "Loại trừ tiền lương, thưởng không được ghi cụ thể điều kiện hưởng và mức hưởng trong Hợp đồng lao động, Thỏa ước lao động tập thể hoặc Quy chế tài chính.",
        "Kiểm tra chi phí phúc lợi trực tiếp cho người lao động không vượt quá 01 tháng lương bình quân thực tế thực hiện trong năm."
      ]
    },
    {
      "stepTitle": "Rà soát nhóm khấu hao TSCĐ, dự phòng và định mức",
      "actions": [
        "Loại trừ phần trích khấu hao vượt khung quy định, khấu hao của ô tô chở người <= 9 chỗ vượt 1,6 tỷ đồng (trừ kinh doanh vận tải/du lịch), hoặc TSCĐ không có giấy tờ sở hữu.",
        "Loại trừ các khoản trích lập dự phòng (giảm giá hàng tồn kho, nợ phải thu khó đòi) không đúng đối tượng hoặc thiếu hồ sơ chứng minh."
      ]
    },
    {
      "stepTitle": "Rà soát nhóm lãi vay, tiền phạt và chi phí khác trên TK 811",
      "actions": [
        "Loại trừ phần chi phí lãi vay tương ứng với phần vốn điều lệ còn thiếu theo tiến độ góp vốn, và lãi vay của cá nhân vượt quá 150% lãi suất cơ bản (hoặc giới hạn theo Luật).",
        "Loại trừ 100% tiền phạt vi phạm hành chính, tiền chậm nộp thuế, chi phí tài trợ không đúng đối tượng quy định."
      ]
    },
    {
      "stepTitle": "Tổng hợp Bảng kê Chỉ tiêu B4 và lưu hồ sơ giải trình",
      "actions": [
        "Tổng hợp toàn bộ giá trị các khoản chi bị loại vào Bảng kê chi tiết Chỉ tiêu B4, phân loại rõ theo từng nhóm nguyên nhân.",
        "Đối chiếu để không loại trùng (ví dụ khoản chi vừa thiếu chứng từ không dùng tiền mặt vừa là tiền phạt)."
      ]
    }
  ],
  "rules": [
    "Ngưỡng hóa đơn bắt buộc thanh toán không dùng tiền mặt để được tính chi phí được trừ: >= 5.000.000 đồng (đã gồm VAT) theo NĐ 320/2025/NĐ-CP.",
    "Trần chi phí phúc lợi = Tổng quỹ lương thực hiện trong năm / 12 tháng.",
    "Nguyên giá ô tô <= 9 chỗ được tính khấu hao hợp lệ (không kinh doanh vận tải/du lịch): tối đa 1.600.000.000 đồng."
  ],
  "pitfalls": [
    "Vẫn giữ nguyên ngưỡng thanh toán tiền mặt cũ 20 triệu đồng khi rà soát chi phí được trừ TNDN năm 2026.",
    "Quên loại tiền lương, phụ cấp hoặc thưởng Tết đã trích trước cuối năm nhưng đến hết thời hạn nộp hồ sơ quyết toán (31/03) vẫn chưa thực chi.",
    "Đưa nhầm phần thuế GTGT đầu vào không được khấu trừ (do mất hóa đơn hoặc hóa đơn bất hợp pháp) vào chi phí được trừ."
  ],
  "checklist": [
    "Bảng kê chi tiết các khoản chi không được trừ Chỉ tiêu B4 (theo từng tài khoản và nhóm luật định).",
    "Bảng kiểm tra quỹ lương, thưởng thực chi trước 31/03 và trần phúc lợi 01 tháng lương.",
    "Danh sách hóa đơn >= 5 triệu đồng thanh toán tiền mặt bị loại khỏi chi phí hợp lệ.",
    "Báo cáo đề xuất khắc phục chứng từ (nếu còn kịp bổ sung trước ngày nộp quyết toán)."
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
