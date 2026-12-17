<#
.SYNOPSIS
PowerShell runner for ai-tiktok-shop.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Template', 'Validate')]
    [string]$Mode = 'Info',
    [string]$Path = ''
)

$ErrorActionPreference = 'Stop'
$SkillSlug = 'ai-tiktok-shop'
$Fields = @('goal', 'context', 'audience', 'outputFormat')

$SuggestedPrompts = @(
    'Người dùng cần viết kịch bản video ngắn 30-45 giây gắn giỏ hàng góc trái để chạy chuyển đổi tự nhiên hoặc chạy quảng cáo GMV Max',
    'Người dùng cần lên lịch trình phiên Livestream (1-3 tiếng) gồm khung giờ vàng, mini-game giữ chân, thứ tự tung deal mồi/flash deal và lời thoại chốt đơn liên tục',
    'Người dùng muốn rà soát (audit) và viết lại lời thoại cũ đang bị TikTok cảnh báo lỗi từ cấm, cam kết quá đà hoặc dính lỗi điều hướng nền tảng khác'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{ Slug = $SkillSlug; Title = 'AI TikTok Shop - Write TikTok Shop sales and livestream scripts | Viết kịch bản bán hàng và livestream'; Fields = ($Fields -join ', ') } | Format-List
    }
    'Template' {
        $out = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($f in $Fields) { $tpl[$f] = '' }
        $tpl | ConvertTo-Json | Set-Content -Path $out -Encoding UTF8
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide -Path to JSON." }
        $obj = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @($Fields | Where-Object { [string]::IsNullOrWhiteSpace([string]$obj.$_) })
        [PSCustomObject]@{ Slug = $SkillSlug; Ready = ($missing.Count -eq 0); Missing = $missing } | ConvertTo-Json
    }
}
