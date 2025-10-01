# 🚀 Quick Start Guide - Dev-Pro-2025

## ⚡ Super Quick Installation (1 minute)

### Windows (PowerShell)

```powershell
# 1. Open PowerShell as regular user
cd "c:\Users\UsEr\Project-All\intelligent-automation-autogen\dev-pro-2025.code-profile"

# 2. Run installation
.\install.ps1

# 3. Restart VS Code
```

## ✅ Verification Steps

After installation, verify everything works:

### 1. Check Extensions

```powershell
code --list-extensions | Select-String "ms-python|eamodio|dbaeumer"
```

Should show Python, GitLens, ESLint extensions.

### 2. Test Settings

- Open VS Code
- Check if rulers appear at 80 and 120 characters
- Font should be Consolas, size 14
- Auto-save should be enabled

### 3. Test Keybindings

- `Ctrl+Alt+T` → Should open new terminal
- `Ctrl+Alt+R` → Should show task runner menu

## 🔧 Quick Customization

### Change Theme

```json
"workbench.colorTheme": "Dark+ (default dark)"
```

### Change Font Size

```json
"editor.fontSize": 16
```

### Add Your Extensions

Edit `dev-pro-2025-profile.json` and add to extensions array.

## 🆘 Common Issues & Quick Fixes

### Issue: Extensions not installing

**Fix:**

```powershell
# Run with force flag
.\install.ps1 -Force
```

### Issue: Settings not applying

**Fix:**

```powershell
# Check if settings file exists
Get-Content "$env:APPDATA\Code\User\settings.json"

# If not, run installer again
.\install.ps1
```

### Issue: Code command not found

**Fix:**

1. Install VS Code from https://code.visualstudio.com/
2. Make sure "Add to PATH" is checked during installation
3. Restart terminal/PowerShell

## 🎯 What's Included?

### Essential Extensions (24)

✅ Python development (python, jupyter, autodocstring)  
✅ Web development (eslint, prettier, rest-client)  
✅ Git integration (gitlens)  
✅ Docker support (docker, remote-containers)  
✅ Code quality (error-lens, spell-checker)  
✅ Productivity tools (multiclip, indent-rainbow)

### Optimized Settings

✅ Auto-save on focus change  
✅ Format on save  
✅ 4-space tabs  
✅ 80/120 character rulers  
✅ Bracket colorization  
✅ PowerShell as default terminal

### Custom Shortcuts

✅ `Ctrl+Alt+R` - Run tasks  
✅ `Ctrl+Alt+T` - New terminal  
✅ `Ctrl+Alt+G` - Git search  
✅ `Ctrl+Alt+P` - Quick open

## 🔄 Update Profile

To update with new extensions/settings:

```powershell
# Pull latest changes
git pull

# Reinstall
.\install.ps1 -Force
```

## 🗑️ Uninstall

```powershell
.\uninstall.ps1
```

---

**Need help?** Check the full README.md for detailed documentation.
