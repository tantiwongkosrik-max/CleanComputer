# Dev-Pro-2025 Project Setup Script
# สำหรับใช้ Dev-Pro-2025 profile กับโปรเจ็กต์ใหม่

param(
    [Parameter(Mandatory=$false)]
    [string]$ProjectPath = ".",
    [switch]$Force
)

$projectPath = Resolve-Path $ProjectPath
Write-Host "🚀 Setting up Dev-Pro-2025 profile for: $projectPath" -ForegroundColor Green

# สร้าง .vscode directory
$vscodeDir = Join-Path $projectPath ".vscode"
if (-not (Test-Path $vscodeDir)) {
    New-Item -ItemType Directory -Path $vscodeDir -Force | Out-Null
    Write-Host "📁 Created .vscode directory" -ForegroundColor Cyan
} elseif (-not $Force) {
    $response = Read-Host ".vscode directory already exists. Overwrite? (y/N)"
    if ($response -notmatch '^[Yy]') {
        Write-Host "❌ Setup cancelled" -ForegroundColor Red
        exit 0
    }
}

# ค้นหา Dev-Pro-2025 profile directory
$profileDir = $null
$searchPaths = @(
    "$PSScriptRoot",
    "$env:USERPROFILE\dev-pro-2025.code-profile",
    "$env:USERPROFILE\Documents\dev-pro-2025.code-profile",
    "$env:USERPROFILE\Project-All\intelligent-automation-autogen\dev-pro-2025.code-profile"
)

foreach ($path in $searchPaths) {
    if (Test-Path (Join-Path $path "dev-pro-2025-profile.json")) {
        $profileDir = $path
        break
    }
}

if (-not $profileDir) {
    Write-Host "❌ Dev-Pro-2025 profile not found!" -ForegroundColor Red
    Write-Host "Please ensure dev-pro-2025-profile.json exists in one of these locations:" -ForegroundColor Yellow
    $searchPaths | ForEach-Object { Write-Host "  - $_" -ForegroundColor White }
    exit 1
}

Write-Host "📋 Found profile at: $profileDir" -ForegroundColor Cyan

# คัดลอกไฟล์ configuration
$configFiles = @(
    "settings.json",
    "extensions.json", 
    "keybindings.json",
    "launch.json",
    "tasks.json",
    "python.code-snippets",
    "javascript.code-snippets",
    "README.md"
)

$sourceVscode = Join-Path $profileDir ".vscode"
$copiedFiles = 0

foreach ($file in $configFiles) {
    $sourcePath = Join-Path $sourceVscode $file
    $destPath = Join-Path $vscodeDir $file
    
    if (Test-Path $sourcePath) {
        Copy-Item $sourcePath $destPath -Force
        Write-Host "✅ Copied: $file" -ForegroundColor Green
        $copiedFiles++
    } else {
        Write-Host "⚠️  Skipped: $file (not found)" -ForegroundColor Yellow
    }
}

# ตรวจสอบ project type และปรับแต่ง
$projectType = "unknown"
if (Test-Path (Join-Path $projectPath "package.json")) {
    $projectType = "node"
    Write-Host "📦 Detected Node.js project" -ForegroundColor Cyan
} elseif (Test-Path (Join-Path $projectPath "requirements.txt")) {
    $projectType = "python"
    Write-Host "🐍 Detected Python project" -ForegroundColor Cyan
} elseif (Test-Path (Join-Path $projectPath "go.mod")) {
    $projectType = "go"
    Write-Host "🔵 Detected Go project" -ForegroundColor Cyan
} elseif (Test-Path (Join-Path $projectPath "Dockerfile")) {
    $projectType = "docker"
    Write-Host "🐳 Detected Docker project" -ForegroundColor Cyan
}

# สร้าง .gitignore ถ้ายังไม่มี
$gitignorePath = Join-Path $projectPath ".gitignore"
if (-not (Test-Path $gitignorePath)) {
    $gitignoreContent = @"
# Dev-Pro-2025 generated .gitignore

# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
.venv/
.env

# Node.js
node_modules/
npm-debug.log*
yarn-debug.log*
yarn-error.log*
.npm
.eslintcache

# IDE
.vscode/settings.json
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Logs
*.log
logs/

# Build outputs
dist/
build/
"@
    
    Set-Content -Path $gitignorePath -Value $gitignoreContent -Encoding UTF8
    Write-Host "📝 Created .gitignore file" -ForegroundColor Green
}

# สร้าง README.md template ถ้ายังไม่มี
$readmePath = Join-Path $projectPath "README.md"
if (-not (Test-Path $readmePath)) {
    $readmeContent = @"
# Project Name

## 🚀 Dev-Pro-2025 Configured Project

This project is configured with Dev-Pro-2025 professional development environment.

## ⚙️ Development Setup

### Prerequisites
- VS Code with Dev-Pro-2025 extensions
- Python 3.8+ (for Python projects)
- Node.js 16+ (for Node.js projects)
- Docker (for containerized projects)

### Quick Start
1. Open project in VS Code
2. Accept extension recommendations when prompted
3. Use \`Ctrl+Alt+R\` to see available tasks
4. Start coding with enhanced productivity!

### Available Tasks (\`Ctrl+Alt+R\`)
- Run Tests
- Format Code
- Build/Run Docker
- Start Development Server

### Debug Configurations (\`F5\`)
- Current File
- Main Application
- Tests
- Docker Containers

## 📝 Code Snippets

Type these prefixes and press Tab:
- \`pymain\` - Python main function
- \`pyclass\` - Python class template
- \`arrow\` - JavaScript arrow function
- \`rfc\` - React functional component

---
*Powered by Dev-Pro-2025 Professional Development Profile*
"@
    
    Set-Content -Path $readmePath -Value $readmeContent -Encoding UTF8
    Write-Host "📖 Created README.md template" -ForegroundColor Green
}

# แสดงสรุป
Write-Host ""
Write-Host "🎉 Dev-Pro-2025 Setup Complete!" -ForegroundColor Green
Write-Host ""
Write-Host "📋 Summary:" -ForegroundColor Cyan
Write-Host "   ✅ Project: $projectPath" -ForegroundColor White
Write-Host "   ✅ Type: $projectType" -ForegroundColor White
Write-Host "   ✅ Files copied: $copiedFiles" -ForegroundColor White
Write-Host "   ✅ Configuration applied" -ForegroundColor White
Write-Host ""
Write-Host "🚀 Next Steps:" -ForegroundColor Yellow
Write-Host "   1. Restart VS Code or reload window" -ForegroundColor White
Write-Host "   2. Accept extension recommendations" -ForegroundColor White
Write-Host "   3. Start coding with Dev-Pro-2025!" -ForegroundColor White
Write-Host ""
Write-Host "⌨️  Shortcuts:" -ForegroundColor Cyan
Write-Host "   Ctrl+Alt+R - Run tasks" -ForegroundColor White
Write-Host "   Ctrl+Alt+T - New terminal" -ForegroundColor White
Write-Host "   Ctrl+Alt+G - Git search" -ForegroundColor White
Write-Host "   F5 - Start debugging" -ForegroundColor White
