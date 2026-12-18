<#
.SYNOPSIS
PowerShell runner for standalone skill repository tax-cit-nondeductible-b4-audit.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/tax-cit-nondeductible-b4-audit'
)

$ErrorActionPreference = 'Stop'
$SkillId = '036'
$SkillSlug = 'tax-cit-nondeductible-b4-audit'
$RepoUrl = 'https://github.com/vbc-official/tax-cit-nondeductible-b4-audit.git'

$RequiredInputs = @(
    @{ Field = 'Sổ cái chi tiết chi phí'; Detail = 'Toàn bộ sổ chi tiết các tài khoản đầu 6 (621, 622, 627, 632, 635, 641, 642) và TK 811.' },
    @{ Field = 'Hồ sơ nhân sự & lương thưởng'; Detail = 'Hợp đồng lao động, quy chế lương thưởng, bảng chấm công, bảng lương và chứng từ chi trả thực tế.' },
    @{ Field = 'Bảng khấu hao & hóa đơn >= 5 triệu'; Detail = 'Bảng tính khấu hao TSCĐ, danh sách hóa đơn >= 5 triệu chưa có chứng từ thanh toán không dùng tiền mặt.' },
    @{ Field = 'Hồ sơ phạt & lãi vay'; Detail = 'Quyết định xử phạt hành chính, chứng từ nộp tiền chậm nộp thuế, khế ước vay vốn.' }
)
$Checklist = @(
    'Bảng kê chi tiết các khoản chi không được trừ Chỉ tiêu B4 (theo từng tài khoản và nhóm luật định).',
    'Bảng kiểm tra quỹ lương, thưởng thực chi trước 31/03 và trần phúc lợi 01 tháng lương.',
    'Danh sách hóa đơn >= 5 triệu đồng thanh toán tiền mặt bị loại khỏi chi phí hợp lệ.',
    'Báo cáo đề xuất khắc phục chứng từ (nếu còn kịp bổ sung trước ngày nộp quyết toán).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Rà soát chi phí không được trừ Chỉ tiêu B4 theo NĐ 320/2025/NĐ-CP'
            Category = 'Thuế & Kế toán Doanh nghiệp 2026'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
