# 🚀 Dev-Pro-2025 VS Code Profile

Professional development environment configuration for VS Code in 2025.

## 📋 Overview

This profile includes:

- **24+ Essential Extensions** for modern development
- **Optimized Settings** for productivity and code quality
- **Custom Keybindings** for faster workflow
- **Multi-language Support** (Python, JavaScript, Go, C++, Docker)
- **Development Tools** (Git, Docker, Remote development)

## 🎯 Quick Installation

### Windows (Recommended)

```powershell
# Run PowerShell as Administrator (optional but recommended)
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Navigate to profile directory
cd "c:\Users\UsEr\Project-All\intelligent-automation-autogen\dev-pro-2025.code-profile"

# Install profile
.\install.ps1
```

### Alternative Installation (Bash)

```bash
# For Git Bash or WSL
bash install.sh
```

## 📦 Included Extensions

### 🐍 Python Development

- `ms-python.python` - Python language support
- `ms-toolsai.jupyter` - Jupyter notebook support
- `njpwerner.autodocstring` - Auto docstring generator

### 🌐 Web Development

- `dbaeumer.vscode-eslint` - JavaScript linting
- `esbenp.prettier-vscode` - Code formatting
- `humao.rest-client` - REST API testing
- `rangav.vscode-thunder-client` - API client

### 🔧 System Programming

- `ms-vscode.cpptools` - C/C++ support
- `golang.go` - Go language support
- `redhat.vscode-yaml` - YAML support

### 🐳 DevOps & Containers

- `ms-azuretools.vscode-docker` - Docker support
- `ms-vscode-remote.remote-containers` - Dev containers
- `ms-vscode-remote.remote-ssh` - Remote SSH development

### 🎨 Productivity & UI

- `eamodio.gitlens` - Enhanced Git integration
- `visualstudioexptteam.vscodeintellicode` - AI-assisted coding
- `oderwat.indent-rainbow` - Colorful indentation
- `usernamehw.errorlens` - Inline error highlighting
- `streetsidesoftware.code-spell-checker` - Spell checker

### 🔧 Development Tools

- `ms-vscode.hexeditor` - Hex editor
- `slevesque.vscode-multiclip` - Multiple clipboard
- `fabiospampinato.vscode-terminals` - Enhanced terminals

## ⌨️ Custom Keybindings

| Shortcut     | Action       | Description                  |
| ------------ | ------------ | ---------------------------- |
| `Ctrl+Alt+R` | Run Task     | Execute build/test tasks     |
| `Ctrl+Alt+T` | New Terminal | Open new terminal window     |
| `Ctrl+Alt+G` | Git Search   | Search Git commits (GitLens) |
| `Ctrl+Alt+P` | Quick Open   | Fast file navigation         |

## ⚙️ Key Settings

### Editor Configuration

```json
{
  "editor.formatOnSave": true,
  "editor.tabSize": 4,
  "editor.rulers": [80, 120],
  "editor.wordWrap": "bounded",
  "editor.bracketPairColorization.enabled": true
}
```

### Python Configuration

```json
{
  "python.formatting.provider": "black",
  "python.linting.enabled": true,
  "python.linting.pylintEnabled": true,
  "python.analysis.autoImportCompletions": true
}
```

### Terminal Configuration

```json
{
  "terminal.integrated.defaultProfile.windows": "PowerShell",
  "terminal.integrated.fontSize": 14,
  "terminal.integrated.fontFamily": "Consolas, 'Courier New', monospace"
}
```

## 🔄 Usage Instructions

### 1. After Installation

1. **Restart VS Code** completely
2. Open your project folder
3. Accept workspace extension recommendations if prompted
4. Extensions will automatically activate

### 2. Verify Installation

```powershell
# Check installed extensions
code --list-extensions

# Count extensions (should be 24+)
code --list-extensions | Measure-Object
```

### 3. Customize Settings

- Edit `%APPDATA%\Code\User\settings.json` for user settings
- Edit `.vscode/settings.json` in your project for workspace-specific settings

## 🛠️ Advanced Usage

### Install with Options

```powershell
# Install without extensions (settings only)
.\install.ps1 -SkipExtensions

# Force reinstall all extensions
.\install.ps1 -Force

# Verbose output
.\install.ps1 -Verbose

# Combine options
.\install.ps1 -Force -Verbose
```

### Manual Configuration

If automatic installation fails:

1. **Copy settings manually:**

   ```powershell
   cp dev-pro-2025-profile.json %APPDATA%\Code\User\settings.json
   ```

2. **Install extensions from recommendations:**
   - Open VS Code
   - `Ctrl+Shift+P` → "Extensions: Show Recommended Extensions"
   - Install all workspace recommendations

## 🔧 Troubleshooting

### Common Issues

**❌ "code command not found"**

- Install VS Code: https://code.visualstudio.com/
- Add VS Code to PATH during installation
- Or manually add: `C:\Users\[Username]\AppData\Local\Programs\Microsoft VS Code\bin`

**❌ Extensions not installing**

- Check internet connection
- Restart VS Code
- Try installing extensions manually via marketplace

**❌ Settings not applying**

- Restart VS Code completely
- Check for syntax errors in settings.json
- Reset settings and try again

**❌ PowerShell execution policy error**

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Reset Profile

```powershell
# Backup current settings
cp %APPDATA%\Code\User\settings.json %APPDATA%\Code\User\settings.backup.json

# Remove all extensions
code --list-extensions | ForEach-Object { code --uninstall-extension $_ }

# Reset settings
rm %APPDATA%\Code\User\settings.json
```

## 📁 Project Structure

```
dev-pro-2025.code-profile/
├── dev-pro-2025-profile.json    # Main profile configuration
├── install.ps1                  # PowerShell installation script
├── install.sh                   # Bash installation script
├── uninstall.ps1                # Uninstallation script
├── README.md                    # This documentation
└── .vscode/
    └── extensions.json          # Project extension recommendations
```

## 🔄 Updates

To update the profile:

1. Pull latest changes from repository
2. Run installation script again
3. Restart VS Code

## 📝 Customization

### Add Your Own Extensions

Edit `dev-pro-2025-profile.json`:

```json
{
  "extensions": ["existing.extension", "your.new.extension"]
}
```

### Modify Settings

Edit the `settings` section in `dev-pro-2025-profile.json`

### Custom Keybindings

Add to the `keybindings` array in the profile file

## 📄 License

Free to use and modify for personal and commercial projects.

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch
3. Test your changes
4. Submit a pull request

---

**🚀 Happy Coding with Dev-Pro-2025!**
