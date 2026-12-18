# Rà soát chi phí không được trừ Chỉ tiêu B4 theo NĐ 320/2025/NĐ-CP

> **Nhóm chuyên môn:** Thuế & Kế toán Doanh nghiệp 2026 | **Kho độc lập:** `vbc-official/tax-cit-nondeductible-b4-audit` | **Giấy phép:** MIT

Kiểm toán chuyên sâu toàn bộ các khoản chi phí hạch toán trên sổ kế toán để sàng lọc chính xác các khoản chi không được trừ đưa vào Chỉ tiêu B4 trên Tờ khai 03/TNDN theo Nghị định 320/2025/NĐ-CP và Luật Thuế TNDN 67/2025/QH15.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Rà soát chi phí không được trừ Chỉ tiêu B4 theo NĐ 320/2025/NĐ-CP** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Trước khi khóa sổ lập BCTC và Quyết toán Thuế TNDN 03/TNDN hàng năm.
- Khi doanh nghiệp có nhiều khoản chi phí nhạy cảm: tiền lương/thưởng, phúc lợi, khấu hao vượt mức, lãi vay, chi phí thanh toán >= 5 triệu bằng tiền mặt.
- Rà soát rủi ro bị xuất toán chi phí trước khi có đợt thanh tra, kiểm tra thuế.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `tax-cit-nondeductible-b4-audit` để thực hiện: Rà soát chi phí không được trừ Chỉ tiêu B4 theo NĐ 320/2025/NĐ-CP."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Rà soát chi phí không được trừ Chỉ tiêu B4 theo NĐ 320/2025/NĐ-CP."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Rà soát chi phí không được trừ Chỉ tiêu B4 theo NĐ 320/2025/NĐ-CP."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Thuế TNDN số 67/2025/QH15 (Điều quy định về các khoản chi được trừ và không được trừ khi xác định thu nhập chịu thuế).
- Nghị định 320/2025/NĐ-CP hướng dẫn chi tiết điều kiện chi phí được trừ, đặc biệt đồng bộ ngưỡng thanh toán không dùng tiền mặt từ 5 triệu đồng trở lên.
- Các quy định liên quan về trích lập dự phòng (Thông tư 48/2019/TT-BTC và sửa đổi), khấu hao TSCĐ (TT 45/2013/TT-BTC).

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Sổ cái chi tiết chi phí** | Toàn bộ sổ chi tiết các tài khoản đầu 6 (621, 622, 627, 632, 635, 641, 642) và TK 811. |
| **Hồ sơ nhân sự & lương thưởng** | Hợp đồng lao động, quy chế lương thưởng, bảng chấm công, bảng lương và chứng từ chi trả thực tế. |
| **Bảng khấu hao & hóa đơn >= 5 triệu** | Bảng tính khấu hao TSCĐ, danh sách hóa đơn >= 5 triệu chưa có chứng từ thanh toán không dùng tiền mặt. |
| **Hồ sơ phạt & lãi vay** | Quyết định xử phạt hành chính, chứng từ nộp tiền chậm nộp thuế, khế ước vay vốn. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Sổ cái chi tiết chi phí": "<Toàn bộ sổ chi tiết các tài khoản đầu 6 (621, 62>",
  "Hồ sơ nhân sự & lương thưởng": "<Hợp đồng lao động, quy chế lương thưởng, bảng ch>",
  "Bảng khấu hao & hóa đơn >= 5 triệu": "<Bảng tính khấu hao TSCĐ, danh sách hóa đơn >= 5 >",
  "Hồ sơ phạt & lãi vay": "<Quyết định xử phạt hành chính, chứng từ nộp tiền>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Kiểm tra 3 điều kiện cốt lõi của mọi khoản chi
  - Điều kiện 1: Thực tế phát sinh liên quan đến hoạt động sản xuất, kinh doanh của doanh nghiệp.
  - Điều kiện 2 & 3: Có đủ hóa đơn, chứng từ hợp pháp và có chứng từ thanh toán không dùng tiền mặt đối với hóa đơn mua HHDV từng lần có giá trị >= 5 triệu đồng (theo NĐ 320/2025).

### Bước 2: Rà soát nhóm chi phí nhân sự, lương thưởng và phúc lợi
  - Loại trừ tiền lương, thưởng không được ghi cụ thể điều kiện hưởng và mức hưởng trong Hợp đồng lao động, Thỏa ước lao động tập thể hoặc Quy chế tài chính.
  - Kiểm tra chi phí phúc lợi trực tiếp cho người lao động không vượt quá 01 tháng lương bình quân thực tế thực hiện trong năm.

### Bước 3: Rà soát nhóm khấu hao TSCĐ, dự phòng và định mức
  - Loại trừ phần trích khấu hao vượt khung quy định, khấu hao của ô tô chở người <= 9 chỗ vượt 1,6 tỷ đồng (trừ kinh doanh vận tải/du lịch), hoặc TSCĐ không có giấy tờ sở hữu.
  - Loại trừ các khoản trích lập dự phòng (giảm giá hàng tồn kho, nợ phải thu khó đòi) không đúng đối tượng hoặc thiếu hồ sơ chứng minh.

### Bước 4: Rà soát nhóm lãi vay, tiền phạt và chi phí khác trên TK 811
  - Loại trừ phần chi phí lãi vay tương ứng với phần vốn điều lệ còn thiếu theo tiến độ góp vốn, và lãi vay của cá nhân vượt quá 150% lãi suất cơ bản (hoặc giới hạn theo Luật).
  - Loại trừ 100% tiền phạt vi phạm hành chính, tiền chậm nộp thuế, chi phí tài trợ không đúng đối tượng quy định.

### Bước 5: Tổng hợp Bảng kê Chỉ tiêu B4 và lưu hồ sơ giải trình
  - Tổng hợp toàn bộ giá trị các khoản chi bị loại vào Bảng kê chi tiết Chỉ tiêu B4, phân loại rõ theo từng nhóm nguyên nhân.
  - Đối chiếu để không loại trùng (ví dụ khoản chi vừa thiếu chứng từ không dùng tiền mặt vừa là tiền phạt).

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Ngưỡng hóa đơn bắt buộc thanh toán không dùng tiền mặt để được tính chi phí được trừ: >= 5.000.000 đồng (đã gồm VAT) theo NĐ 320/2025/NĐ-CP.
- Trần chi phí phúc lợi = Tổng quỹ lương thực hiện trong năm / 12 tháng.
- Nguyên giá ô tô <= 9 chỗ được tính khấu hao hợp lệ (không kinh doanh vận tải/du lịch): tối đa 1.600.000.000 đồng.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Vẫn giữ nguyên ngưỡng thanh toán tiền mặt cũ 20 triệu đồng khi rà soát chi phí được trừ TNDN năm 2026.
- [!] Quên loại tiền lương, phụ cấp hoặc thưởng Tết đã trích trước cuối năm nhưng đến hết thời hạn nộp hồ sơ quyết toán (31/03) vẫn chưa thực chi.
- [!] Đưa nhầm phần thuế GTGT đầu vào không được khấu trừ (do mất hóa đơn hoặc hóa đơn bất hợp pháp) vào chi phí được trừ.

### Checklist đầu ra bắt buộc
- [ ] Bảng kê chi tiết các khoản chi không được trừ Chỉ tiêu B4 (theo từng tài khoản và nhóm luật định).
- [ ] Bảng kiểm tra quỹ lương, thưởng thực chi trước 31/03 và trần phúc lợi 01 tháng lương.
- [ ] Danh sách hóa đơn >= 5 triệu đồng thanh toán tiền mặt bị loại khỏi chi phí hợp lệ.
- [ ] Báo cáo đề xuất khắc phục chứng từ (nếu còn kịp bổ sung trước ngày nộp quyết toán).

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/tax-cit-nondeductible-b4-audit.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\tax-cit-nondeductible-b4-audit` (Windows) hoặc `~/.gemini/config/plugins/tax-cit-nondeductible-b4-audit` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/tax-cit-nondeductible-b4-audit/` vào `.agents/skills/tax-cit-nondeductible-b4-audit` hoặc `.claude/skills/tax-cit-nondeductible-b4-audit`.

### Cấu trúc tệp trong Repository
```text
tax-cit-nondeductible-b4-audit/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/tax-cit-nondeductible-b4-audit/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
