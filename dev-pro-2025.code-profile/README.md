# 🚀 Dev-Pro-2025 Profile

**Professional Development Environment for VS Code**

## 📁 Directory Structure

```
dev-pro-2025.code-profile/
├── 📄 dev-pro-2025-profile.json    # Main profile configuration
├── 📁 .vscode/                     # VS Code workspace template
├── 📁 .cursor/                     # Cursor AI rules
├── 📁 scripts/                     # PowerShell automation scripts
├── 📁 config/                      # Configuration files
└── 📁 docs/                        # Documentation
```

## 🚀 Quick Start

### Apply to Any Project

```powershell
# Navigate to your project
cd your-project-folder

# Apply Dev-Pro-2025 configuration
.\scripts\apply-dev-pro.ps1

# Open VS Code
code .
```

### One-time Setup (if not done)

```powershell
# Install extensions and global settings
.\scripts\install.ps1

# Make permanent for all projects
.\scripts\make-permanent.ps1
```

## 📋 What's Included

- ✅ **24 Professional Extensions** (Python, Web Dev, Git, Docker, etc.)
- ✅ **Debug Configurations** for 10+ languages
- ✅ **Custom Keybindings** (Ctrl+Alt+R, Ctrl+Alt+T, etc.)
- ✅ **Code Snippets** for Python and JavaScript
- ✅ **Build Tasks** for development workflow
- ✅ **AI Integration** with enhanced chat modes

## 📚 Documentation

- [📖 Complete Guide](docs/README-COMPLETE.md) - Full documentation
- [⚡ Quick Start](docs/QUICK-START.md) - Basic setup
- [🎯 Ultimate Guide](docs/ULTIMATE-QUICK-START.md) - Detailed instructions
- [✅ Setup Status](docs/SETUP-COMPLETE.txt) - Completion summary

## 🔧 Scripts

| Script               | Purpose                                      |
| -------------------- | -------------------------------------------- |
| `apply-dev-pro.ps1`  | Apply configuration to current project       |
| `install.ps1`        | Install extensions and global settings       |
| `make-permanent.ps1` | Setup automatic application for new projects |
| `make-global.ps1`    | Apply global VS Code settings                |
| `test.ps1`           | Test installation and configuration          |
| `uninstall.ps1`      | Remove Dev-Pro-2025 configuration            |

## 🎯 Features

### Debug Configurations (Press F5)

- Python (Script, Flask, Django, FastAPI)
- JavaScript (Node.js, Browser)
- C++, Java, Go, Rust
- Web debugging

### Custom Keybindings

- **Ctrl+Alt+R** - Reload window
- **Ctrl+Alt+T** - Open terminal
- **Ctrl+Alt+G** - Open Git Graph
- **Ctrl+Alt+P** - Command palette

### Code Snippets

- `pyfunc` + Tab → Python function
- `pyclass` + Tab → Python class
- `jsarrow` + Tab → JavaScript arrow function

## 🧪 Test Installation

```powershell
.\scripts\test.ps1
```

## 📍 Template Location

Your configuration template is stored at:

```
C:\Users\UsEr\.vscode-templates\dev-pro-2025\
```

## 🎓 Usage Examples

### New Python Project

```powershell
mkdir my-python-app
cd my-python-app
..\dev-pro-2025.code-profile\scripts\apply-dev-pro.ps1
code .
# Press F5 → Select "Python File" to debug
```

### Existing Project

```powershell
cd existing-project
Copy-Item "$env:USERPROFILE\.vscode-templates\dev-pro-2025" ".\.vscode" -Recurse -Force
code .
```

## 🆘 Troubleshooting

### Extensions Missing

```powershell
.\scripts\install.ps1
```

### Settings Not Applied

```powershell
# Reload VS Code: Ctrl+Alt+R
# Or reinstall: .\scripts\make-permanent.ps1
```

### Template Missing

```powershell
.\scripts\make-permanent.ps1
```

---

**Ready to boost your productivity! 🚀**

_Professional Development Environment by Dev-Pro-2025_
