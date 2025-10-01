param(
    [switch]$Force,
    [switch]$SkipExtensions,
    [switch]$Verbose
)

Write-Host "🚀 Starting Dev-Pro-2025 VS Code Profile Installation..." -ForegroundColor Green

# Check VS Code
$vscodePath = Get-Command code -ErrorAction SilentlyContinue
if (-not $vscodePath) {
    Write-Host "❌ VS Code is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install VS Code first: https://code.visualstudio.com/" -ForegroundColor Yellow
    exit 1
}

Write-Host "✅ VS Code found" -ForegroundColor Green

# Backup existing settings
$userSettingsPath = "$env:APPDATA\Code\User\settings.json"
if (Test-Path $userSettingsPath) {
    $backupPath = "$env:APPDATA\Code\User\settings.backup.$(Get-Date -Format 'yyyyMMdd_HHmmss').json"
    Copy-Item $userSettingsPath $backupPath -Force
    Write-Host "📦 Backup created: $backupPath" -ForegroundColor Cyan
}

# Load profile
$profilePath = Join-Path $PSScriptRoot "dev-pro-2025-profile.json"
if (-not (Test-Path $profilePath)) {
    Write-Host "❌ Profile file not found: $profilePath" -ForegroundColor Red
    exit 1
}

$profile = Get-Content $profilePath | ConvertFrom-Json
Write-Host "📋 Profile loaded: $($profile.name)" -ForegroundColor Cyan

# Install Extensions
if (-not $SkipExtensions) {
    Write-Host "📦 Installing VS Code Extensions..." -ForegroundColor Cyan
    
    $extensions = $profile.extensions
    $total = $extensions.Count
    $current = 0
    
    foreach ($extension in $extensions) {
        $current++
        if ($Verbose) {
            Write-Host "[$current/$total] Installing: $extension" -ForegroundColor Yellow
        }
        
        try {
            & code --install-extension $extension --force > $null 2>&1
            if ($Verbose) {
                Write-Host "✅ Installed: $extension" -ForegroundColor Green
            }
        }
        catch {
            Write-Host "❌ Failed: $extension" -ForegroundColor Red
        }
    }
    
    Write-Host "✅ Extensions installation completed!" -ForegroundColor Green
}

# Apply Settings
Write-Host "⚙️ Applying VS Code settings..." -ForegroundColor Cyan

$userDir = "$env:APPDATA\Code\User"
if (-not (Test-Path $userDir)) {
    New-Item -ItemType Directory -Path $userDir -Force | Out-Null
}

$settingsJson = $profile.settings | ConvertTo-Json -Depth 10
Set-Content -Path $userSettingsPath -Value $settingsJson -Encoding UTF8
Write-Host "✅ Settings applied" -ForegroundColor Green

# Apply Keybindings
$keybindingsPath = "$env:APPDATA\Code\User\keybindings.json"
if ($profile.keybindings) {
    $keybindingsJson = $profile.keybindings | ConvertTo-Json -Depth 10
    Set-Content -Path $keybindingsPath -Value $keybindingsJson -Encoding UTF8
    Write-Host "✅ Keybindings applied" -ForegroundColor Green
}

Write-Host ""
Write-Host "🎉 Installation Complete!" -ForegroundColor Green
Write-Host "   ✅ Profile: $($profile.name)" -ForegroundColor White
Write-Host "   ✅ Extensions: $($profile.extensions.Count) processed" -ForegroundColor White
Write-Host "   ✅ Settings applied" -ForegroundColor White
Write-Host ""
Write-Host "💡 Please restart VS Code to see all changes" -ForegroundColor Yellow
