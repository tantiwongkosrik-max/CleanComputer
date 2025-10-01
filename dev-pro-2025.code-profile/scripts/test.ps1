# Test Dev-Pro-2025 Installation
Write-Host "🧪 Testing Dev-Pro-2025..." -ForegroundColor Cyan

$passed = 0
$total = 0

# Test 1: Template directory
$total++
$templatePath = "$env:USERPROFILE\.vscode-templates\dev-pro-2025"
if (Test-Path $templatePath) {
    Write-Host "✅ Template directory found" -ForegroundColor Green
    $passed++
} else {
    Write-Host "❌ Template directory not found" -ForegroundColor Red
}

# Test 2: Global VS Code settings
$total++
$userSettingsPath = "$env:APPDATA\Code\User\settings.json"
if (Test-Path $userSettingsPath) {
    Write-Host "✅ Global VS Code settings applied" -ForegroundColor Green
    $passed++
} else {
    Write-Host "❌ Global VS Code settings not found" -ForegroundColor Red
}

# Test 3: Template files
$total++
$templateFiles = @("settings.json", "extensions.json", "launch.json", "tasks.json")
$allFound = $true

foreach ($file in $templateFiles) {
    if (Test-Path "$templatePath\$file") {
        Write-Host "✅ $file found in template" -ForegroundColor Green
    } else {
        Write-Host "❌ $file missing from template" -ForegroundColor Red
        $allFound = $false
    }
}

if ($allFound) { $passed++ }

# Test 4: Config files
$total++
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$configPath = Join-Path (Split-Path -Parent $scriptDir) "config"
if ((Test-Path "$configPath\custom_chat_mode.json") -and (Test-Path "$configPath\dev-pro-2025-context-menu.reg")) {
    Write-Host "✅ Configuration files found" -ForegroundColor Green
    $passed++
} else {
    Write-Host "❌ Some configuration files missing" -ForegroundColor Red
}

# Test 5: Main profile
$total++
$profilePath = Join-Path (Split-Path -Parent $scriptDir) "dev-pro-2025-profile.json"
if (Test-Path $profilePath) {
    Write-Host "✅ Main profile configuration found" -ForegroundColor Green
    $passed++
} else {
    Write-Host "❌ Main profile configuration not found" -ForegroundColor Red
}

# Results
Write-Host "`n📊 Test Results: $passed/$total tests passed" -ForegroundColor $(if ($passed -eq $total) { "Green" } else { "Yellow" })

if ($passed -eq $total) {
    Write-Host "`n🎉 Dev-Pro-2025 is ready to use!" -ForegroundColor Green
    Write-Host "`nUsage:" -ForegroundColor Cyan
    Write-Host "  cd your-project-folder" -ForegroundColor White
    Write-Host "  .\scripts\apply-dev-pro.ps1" -ForegroundColor White
    Write-Host "  code ." -ForegroundColor White
} else {
    Write-Host "`n⚠️  Some issues found. Try running:" -ForegroundColor Yellow
    Write-Host "  .\scripts\make-permanent.ps1" -ForegroundColor White
    Write-Host "  .\scripts\install.ps1" -ForegroundColor White
}

Write-Host "`n📋 Dev-Pro-2025 Test Complete!" -ForegroundColor Cyan
