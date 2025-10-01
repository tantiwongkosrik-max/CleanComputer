# Quick Dev-Pro-2025 Setup for Any Project
# Usage: .\setup-project.ps1 [project-path]

param([string]$ProjectPath = ".")

$projectPath = Resolve-Path $ProjectPath
Write-Host "🚀 Setting up Dev-Pro-2025 for: $projectPath" -ForegroundColor Green

# Create .vscode if not exists
$vscodeDir = Join-Path $projectPath ".vscode"
if (-not (Test-Path $vscodeDir)) {
    New-Item -ItemType Directory -Path $vscodeDir -Force | Out-Null
}

# Copy all .vscode files
$sourceVscode = Join-Path $PSScriptRoot ".vscode"
Get-ChildItem $sourceVscode -File | ForEach-Object {
    Copy-Item $_.FullName $vscodeDir -Force
    Write-Host "✅ Copied: $($_.Name)" -ForegroundColor Green
}

Write-Host "🎉 Project setup complete!" -ForegroundColor Green
Write-Host "💡 Open project in VS Code and accept extension recommendations" -ForegroundColor Cyan
