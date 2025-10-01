# Dev-Pro-2025 VS Code Profile Uninstallation Script
# สำหรับการถอนการติดตั้ง profile และ extensions

param(
    [switch]$Force,
    [switch]$KeepSettings,
    [switch]$KeepExtensions
)

Write-Host "🗑️  Dev-Pro-2025 Profile Uninstallation" -ForegroundColor Yellow
Write-Host ""

# อ่าน profile เพื่อดู extensions ที่ต้องถอด
$profilePath = Join-Path $PSScriptRoot "dev-pro-2025-profile.json"
if (Test-Path $profilePath) {
    $profile = Get-Content $profilePath | ConvertFrom-Json
    Write-Host "📋 Profile loaded: $($profile.name)" -ForegroundColor Cyan
} else {
    Write-Host "❌ Profile file not found: $profilePath" -ForegroundColor Red
    exit 1
}

# ถาม confirmation ถ้าไม่ใช่ Force mode
if (-not $Force) {
    Write-Host "⚠️  This will:" -ForegroundColor Yellow
    if (-not $KeepExtensions) {
        Write-Host "   - Uninstall $($profile.extensions.Count) VS Code extensions" -ForegroundColor White
    }
    if (-not $KeepSettings) {
        Write-Host "   - Reset VS Code settings to default" -ForegroundColor White
        Write-Host "   - Remove custom keybindings" -ForegroundColor White
    }
    Write-Host ""
    
    $confirm = Read-Host "Are you sure you want to continue? (y/N)"
    if ($confirm -notmatch '^[Yy]') {
        Write-Host "❌ Uninstallation cancelled" -ForegroundColor Red
        exit 0
    }
}

# Backup ก่อนลบ
Write-Host "📦 Creating backup..." -ForegroundColor Cyan
$backupDir = "backup_$(Get-Date -Format 'yyyyMMdd_HHmmss')"
New-Item -ItemType Directory -Path $backupDir -Force | Out-Null

$userSettingsPath = "$env:APPDATA\Code\User\settings.json"
$keybindingsPath = "$env:APPDATA\Code\User\keybindings.json"

if (Test-Path $userSettingsPath) {
    Copy-Item $userSettingsPath (Join-Path $backupDir "settings.json") -Force
}
if (Test-Path $keybindingsPath) {
    Copy-Item $keybindingsPath (Join-Path $backupDir "keybindings.json") -Force
}

Write-Host "✅ Backup created in: $backupDir" -ForegroundColor Green

# ถอนการติดตั้ง Extensions
if (-not $KeepExtensions) {
    Write-Host "📦 Uninstalling extensions..." -ForegroundColor Cyan
    
    $extensions = $profile.extensions
    $total = $extensions.Count
    $current = 0
    $failed = @()
    
    foreach ($extension in $extensions) {
        $current++
        Write-Progress -Activity "Uninstalling Extensions" -Status "Uninstalling $extension" -PercentComplete (($current / $total) * 100)
        
        Write-Host "[$current/$total] Uninstalling: $extension" -ForegroundColor Yellow
        
        try {
            $result = & code --uninstall-extension $extension 2>&1
            if ($LASTEXITCODE -eq 0) {
                Write-Host "✅ Uninstalled: $extension" -ForegroundColor Green
            } else {
                $failed += $extension
                Write-Host "❌ Failed: $extension" -ForegroundColor Red
            }
        }
        catch {
            $failed += $extension
            Write-Host "❌ Error uninstalling $extension : $($_.Exception.Message)" -ForegroundColor Red
        }
    }
    
    Write-Progress -Activity "Uninstalling Extensions" -Completed
    
    if ($failed.Count -gt 0) {
        Write-Host "⚠️  Failed to uninstall $($failed.Count) extensions:" -ForegroundColor Yellow
        $failed | ForEach-Object { Write-Host "  - $_" -ForegroundColor Red }
    } else {
        Write-Host "✅ All extensions uninstalled successfully!" -ForegroundColor Green
    }
}

# รีเซ็ต Settings
if (-not $KeepSettings) {
    Write-Host "⚙️  Resetting VS Code settings..." -ForegroundColor Cyan
    
    # ลบ settings.json
    if (Test-Path $userSettingsPath) {
        Remove-Item $userSettingsPath -Force
        Write-Host "✅ Settings reset" -ForegroundColor Green
    }
    
    # ลบ keybindings.json
    if (Test-Path $keybindingsPath) {
        Remove-Item $keybindingsPath -Force
        Write-Host "✅ Keybindings reset" -ForegroundColor Green
    }
}

# ลบ .vscode/extensions.json ในโปรเจ็กต์
$projectExtensionsFile = Join-Path $PSScriptRoot ".vscode\extensions.json"
if (Test-Path $projectExtensionsFile) {
    Remove-Item $projectExtensionsFile -Force
    Write-Host "✅ Project extensions recommendations removed" -ForegroundColor Green
}

# สรุปผลลัพธ์
Write-Host ""
Write-Host "🎉 Uninstallation Complete!" -ForegroundColor Green
Write-Host ""
Write-Host "📋 Summary:" -ForegroundColor Cyan
if (-not $KeepExtensions) {
    Write-Host "   ✅ Extensions uninstalled" -ForegroundColor White
}
if (-not $KeepSettings) {
    Write-Host "   ✅ Settings reset to default" -ForegroundColor White
    Write-Host "   ✅ Keybindings reset" -ForegroundColor White
}
Write-Host "   ✅ Backup created: $backupDir" -ForegroundColor White
Write-Host ""

# การกู้คืน
Write-Host "🔄 To restore your settings:" -ForegroundColor Yellow
Write-Host "   cp $backupDir\settings.json `"$userSettingsPath`"" -ForegroundColor White
Write-Host "   cp $backupDir\keybindings.json `"$keybindingsPath`"" -ForegroundColor White
Write-Host ""

Write-Host "💡 Restart VS Code to see changes" -ForegroundColor Cyan
Write-Host "✨ Uninstallation completed!" -ForegroundColor Green
