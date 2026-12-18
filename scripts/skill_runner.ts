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
