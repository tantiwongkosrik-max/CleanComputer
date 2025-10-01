Write-Host "🌍 Installing Dev-Pro-2025 as Global Profile..." -ForegroundColor Green

# Apply global settings
$profile = Get-Content "dev-pro-2025-profile.json" | ConvertFrom-Json

# Apply settings globally
$settingsJson = $profile.settings | ConvertTo-Json -Depth 10
Set-Content -Path "$env:APPDATA\Code\User\settings.json" -Value $settingsJson -Encoding UTF8
Write-Host "✅ Global settings applied" -ForegroundColor Green

# Apply keybindings globally  
$keybindingsJson = $profile.keybindings | ConvertTo-Json -Depth 10
Set-Content -Path "$env:APPDATA\Code\User\keybindings.json" -Value $keybindingsJson -Encoding UTF8
Write-Host "✅ Global keybindings applied" -ForegroundColor Green

# Copy snippets globally
$snippetsDir = "$env:APPDATA\Code\User\snippets"
if (-not (Test-Path $snippetsDir)) {
    New-Item -ItemType Directory -Path $snippetsDir -Force | Out-Null
}

Copy-Item ".vscode\python.code-snippets" "$snippetsDir\" -Force
Copy-Item ".vscode\javascript.code-snippets" "$snippetsDir\" -Force
Write-Host "✅ Global snippets installed" -ForegroundColor Green

Write-Host ""
Write-Host "🎉 Dev-Pro-2025 is now your default VS Code profile!" -ForegroundColor Green
Write-Host ""
Write-Host "✅ Applied globally:" -ForegroundColor Cyan
Write-Host "   - All editor settings" -ForegroundColor White
Write-Host "   - Custom keybindings" -ForegroundColor White  
Write-Host "   - Code snippets" -ForegroundColor White
Write-Host "   - 24 extensions" -ForegroundColor White
Write-Host ""
Write-Host "🚀 For new projects, run:" -ForegroundColor Yellow
Write-Host "   .\apply-to-project.ps1" -ForegroundColor White
Write-Host ""
Write-Host "💡 Restart VS Code to see all changes" -ForegroundColor Cyan
