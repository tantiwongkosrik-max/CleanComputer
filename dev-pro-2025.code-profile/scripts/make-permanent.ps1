# Apply Dev-Pro-2025 Profile to All New Projects Automatically
# This script ensures every new VS Code project uses Dev-Pro-2025 configuration

Write-Host "Setting up Dev-Pro-2025 as Default Development Environment..." -ForegroundColor Cyan

# Get current script location
$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Path
$profilePath = $scriptPath

# 1. Apply Global VS Code Settings
Write-Host "Applying global VS Code settings..." -ForegroundColor Yellow

# Copy settings to user directory
$userDataPath = "$env:APPDATA\Code\User"
if (Test-Path $userDataPath) {
    # Copy enhanced settings
    if (Test-Path "$profilePath\.vscode\settings.json") {
        Copy-Item "$profilePath\.vscode\settings.json" "$userDataPath\settings.json" -Force
        Write-Host "Global settings applied!" -ForegroundColor Green
    }
    
    if (Test-Path "$profilePath\.vscode\keybindings.json") {
        Copy-Item "$profilePath\.vscode\keybindings.json" "$userDataPath\keybindings.json" -Force
        Write-Host "Keybindings applied!" -ForegroundColor Green
    }
    
    # Copy snippets
    $snippetsPath = "$userDataPath\snippets"
    if (!(Test-Path $snippetsPath)) {
        New-Item -ItemType Directory -Path $snippetsPath -Force
    }
    if (Test-Path "$profilePath\.vscode\snippets") {
        Copy-Item "$profilePath\.vscode\snippets\*" "$snippetsPath\" -Force
        Write-Host "Code snippets applied!" -ForegroundColor Green
    }
    
} else {
    Write-Host "VS Code user directory not found!" -ForegroundColor Red
}

# 2. Set Default Profile Template
Write-Host "Setting up project template..." -ForegroundColor Yellow

# Create VS Code workspace default configuration
$workspaceTemplatePath = "$env:USERPROFILE\.vscode-templates"
if (!(Test-Path $workspaceTemplatePath)) {
    New-Item -ItemType Directory -Path $workspaceTemplatePath -Force
}

Copy-Item "$profilePath\.vscode" "$workspaceTemplatePath\dev-pro-2025" -Recurse -Force
Write-Host "Project template created!" -ForegroundColor Green

# 3. Create PowerShell function for automatic project setup
Write-Host "Creating automatic project setup function..." -ForegroundColor Yellow

$functionScript = @"
function Setup-DevPro2025 {
    param([string]`$ProjectPath = ".")
    
    `$templatePath = "`$env:USERPROFILE\.vscode-templates\dev-pro-2025"
    `$projectVSCodePath = "`$ProjectPath\.vscode"
    
    if (Test-Path `$templatePath) {
        if (!(Test-Path `$projectVSCodePath)) {
            Copy-Item `$templatePath `$projectVSCodePath -Recurse -Force
            Write-Host "Dev-Pro-2025 applied to project!" -ForegroundColor Green
        } else {
            Write-Host ".vscode folder already exists" -ForegroundColor Yellow
        }
    } else {
        Write-Host "Dev-Pro-2025 template not found!" -ForegroundColor Red
    }
}

Set-Alias -Name devpro -Value Setup-DevPro2025
"@

# Add to PowerShell profile
$psProfile = $PROFILE
if (!(Test-Path $psProfile)) {
    New-Item -ItemType File -Path $psProfile -Force
}

# Check if function already exists
$profileContent = Get-Content $psProfile -Raw -ErrorAction SilentlyContinue
if ($profileContent -notmatch "Setup-DevPro2025") {
    Add-Content -Path $psProfile -Value "`n# Dev-Pro-2025 Auto Setup`n$functionScript"
    Write-Host "PowerShell function added to profile!" -ForegroundColor Green
} else {
    Write-Host "PowerShell function already exists" -ForegroundColor Blue
}

# 4. Create context menu registry file
Write-Host "Creating context menu integration..." -ForegroundColor Yellow

$regContent = @"
Windows Registry Editor Version 5.00

[HKEY_CLASSES_ROOT\Directory\shell\DevPro2025]
@="Setup Dev-Pro-2025 Environment"

[HKEY_CLASSES_ROOT\Directory\shell\DevPro2025\command]
@="powershell.exe -Command \"cd '%1'; Setup-DevPro2025; code .\""

[HKEY_CLASSES_ROOT\Directory\Background\shell\DevPro2025]
@="Setup Dev-Pro-2025 Environment Here"

[HKEY_CLASSES_ROOT\Directory\Background\shell\DevPro2025\command]
@="powershell.exe -Command \"Setup-DevPro2025; code .\""
"@

$regFile = "$profilePath\dev-pro-2025-context-menu.reg"
$regContent | Out-File $regFile -Encoding ASCII
Write-Host "Context menu registry file created!" -ForegroundColor Green

# 5. Final instructions
Write-Host "`nDev-Pro-2025 Auto-Setup Complete!" -ForegroundColor Green

Write-Host "`nWhat has been configured:" -ForegroundColor Cyan
Write-Host "  - Global VS Code settings applied" -ForegroundColor White
Write-Host "  - PowerShell function 'devpro' created" -ForegroundColor White
Write-Host "  - Template for new projects ready" -ForegroundColor White
Write-Host "  - Context menu registry file created" -ForegroundColor White

Write-Host "`nUsage:" -ForegroundColor Cyan
Write-Host "  - Open any folder in terminal and run: devpro" -ForegroundColor White
Write-Host "  - Or use: Setup-DevPro2025" -ForegroundColor White
Write-Host "  - Right-click any folder and select 'Setup Dev-Pro-2025 Environment'" -ForegroundColor White

Write-Host "`nFor immediate use:" -ForegroundColor Yellow
Write-Host "  1. Restart PowerShell or run: . `$PROFILE" -ForegroundColor White
Write-Host "  2. Navigate to any project folder" -ForegroundColor White
Write-Host "  3. Run: devpro" -ForegroundColor White
Write-Host "  4. Run: code ." -ForegroundColor White

Write-Host "`nOptional: Run dev-pro-2025-context-menu.reg as Administrator for right-click context menu" -ForegroundColor Blue

Write-Host "`nFrom now on, no need to setup again! Dev-Pro-2025 will be used automatically!" -ForegroundColor Magenta
