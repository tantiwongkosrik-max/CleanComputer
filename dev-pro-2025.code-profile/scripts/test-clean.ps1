# Test Dev-Pro-2025 Installation
Write-Host "Testing Dev-Pro-2025 Installation..." -ForegroundColor Cyan

$tests = @()

# Test 1: Check template directory
$templatePath = "$env:USERPROFILE\.vscode-templates\dev-pro-2025"
if (Test-Path $templatePath) {
    Write-Host "✅ Template directory found" -ForegroundColor Green
    $tests += "PASS"
} else {
    Write-Host "❌ Template directory not found" -ForegroundColor Red
    $tests += "FAIL"
}

# Test 2: Check global VS Code settings
$userSettingsPath = "$env:APPDATA\Code\User\settings.json"
if (Test-Path $userSettingsPath) {
    Write-Host "✅ Global VS Code settings applied" -ForegroundColor Green
    $tests += "PASS"
} else {
    Write-Host "❌ Global VS Code settings not found" -ForegroundColor Red
    $tests += "FAIL"
}

# Test 3: Check template files
if (Test-Path $templatePath) {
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
    if ($allFound) { $tests += "PASS" } else { $tests += "FAIL" }
}

# Test 4: Check context menu file
$regFile = "..\config\dev-pro-2025-context-menu.reg"
if (Test-Path $regFile) {
    Write-Host "✅ Context menu registry file created" -ForegroundColor Green
    $tests += "PASS"
} else {
    Write-Host "❌ Context menu registry file not found" -ForegroundColor Red
    $tests += "FAIL"
}

# Test 5: Check main profile file
$profileFile = "..\dev-pro-2025-profile.json"
if (Test-Path $profileFile) {
    Write-Host "✅ Main profile configuration found" -ForegroundColor Green
    $tests += "PASS"
} else {
    Write-Host "❌ Main profile configuration not found" -ForegroundColor Red
    $tests += "FAIL"
}

# Results
$passed = ($tests | Where-Object { $_ -eq "PASS" }).Count
$total = $tests.Count

Write-Host "`n📊 Summary: $passed/$total tests passed" -ForegroundColor $(if ($passed -eq $total) { "Green" } else { "Yellow" })

if ($passed -eq $total) {
    Write-Host "`n🎉 Dev-Pro-2025 is ready to use!" -ForegroundColor Green
} else {
    Write-Host "`nSome issues found. Run make-permanent.ps1 again." -ForegroundColor Yellow
}

Write-Host "`nUsage:" -ForegroundColor Cyan
Write-Host "  cd your-project-folder" -ForegroundColor Gray
Write-Host "  .\scripts\apply-dev-pro.ps1" -ForegroundColor Gray
Write-Host "  code ." -ForegroundColor Gray
