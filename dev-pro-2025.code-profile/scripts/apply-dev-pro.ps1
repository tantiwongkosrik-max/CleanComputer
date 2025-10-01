# Quick Apply Dev-Pro-2025 to Current Project
# Run this script in any project folder to apply Dev-Pro-2025 configuration

param(
    [string]$ProjectPath = ".",
    [switch]$Force
)

Write-Host "🚀 Applying Dev-Pro-2025 to project..." -ForegroundColor Cyan

$templatePath = "$env:USERPROFILE\.vscode-templates\dev-pro-2025"
$projectVSCodePath = Join-Path $ProjectPath ".vscode"

# Check if template exists
if (!(Test-Path $templatePath)) {
    Write-Host "❌ Dev-Pro-2025 template not found!" -ForegroundColor Red
    Write-Host "Run make-permanent-simple.ps1 first to set up the template" -ForegroundColor Yellow
    exit 1
}

# Check if .vscode already exists
if (Test-Path $projectVSCodePath) {
    if (-not $Force) {
        Write-Host "⚠️  .vscode folder already exists in this project" -ForegroundColor Yellow
        $confirm = Read-Host "Do you want to overwrite it? (y/N)"
        if ($confirm -ne "y" -and $confirm -ne "Y") {
            Write-Host "Operation cancelled" -ForegroundColor Gray
            exit 0
        }
    }
    Remove-Item $projectVSCodePath -Recurse -Force
}

# Copy template
try {
    Copy-Item $templatePath $projectVSCodePath -Recurse -Force
    Write-Host "✅ Dev-Pro-2025 applied successfully!" -ForegroundColor Green
    
    # Show what was added
    Write-Host "`nAdded files:" -ForegroundColor Cyan
    Get-ChildItem $projectVSCodePath | ForEach-Object {
        Write-Host "  📄 $($_.Name)" -ForegroundColor Gray
    }
    
    Write-Host "`n🎯 You can now:" -ForegroundColor Yellow
    Write-Host "  • Press F5 to start debugging" -ForegroundColor White
    Write-Host "  • Use Ctrl+Alt+R to reload window" -ForegroundColor White
    Write-Host "  • Use Ctrl+Alt+T to open terminal" -ForegroundColor White
    Write-Host "  • Use Ctrl+Alt+G to open Git Graph" -ForegroundColor White
    Write-Host "  • Type 'pyfunc' + Tab for Python function snippet" -ForegroundColor White
    
} catch {
    Write-Host "❌ Failed to apply Dev-Pro-2025: $($_.Exception.Message)" -ForegroundColor Red
    exit 1
}

# Optional: Open VS Code
$openCode = Read-Host "`nOpen VS Code now? (Y/n)"
if ($openCode -ne "n" -and $openCode -ne "N") {
    Write-Host "Opening VS Code..." -ForegroundColor Green
    Start-Process "code" -ArgumentList "."
}
