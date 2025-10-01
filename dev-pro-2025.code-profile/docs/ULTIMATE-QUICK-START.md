# 🚀 Dev-Pro-2025 Ultimate Quick Start Guide

Welcome to **Dev-Pro-2025** - Professional Development Environment Profile for VS Code!

## 📋 What's Included

### ✅ Extensions (24 Professional Tools)

- **Python Development**: Python, Pylance, Python Debugger, Jupyter
- **Web Development**: HTML/CSS/JS Support, Live Server, Thunder Client
- **Version Control**: Git Graph, GitLens
- **Code Quality**: ESLint, Prettier, Error Lens
- **Productivity**: Auto Rename Tag, Bracket Pair Colorizer
- **Remote Development**: SSH, Containers, WSL
- **Database**: MySQL, MongoDB
- **Cloud**: Azure, Docker
- **AI Assistant**: GitHub Copilot

### ⌨️ Custom Keybindings

- **Ctrl+Alt+R**: Reload Window
- **Ctrl+Alt+T**: Open Terminal
- **Ctrl+Alt+G**: Open Git Graph
- **Ctrl+Alt+P**: Open Command Palette

### 🎨 Code Snippets

- **Python**: class, function, async function, test function
- **JavaScript**: function, arrow function, class, async function

### 🐛 Debug Configurations

- Python scripts, Flask apps, Django apps
- Node.js applications
- Chrome debugging for web apps
- And more...

### 🔧 Build Tasks

- Run Python scripts
- Start development servers
- Run tests
- Build projects

## 🚀 Quick Installation

### Option 1: Automatic Installation (Recommended)

```powershell
# Run the installation script
.\install.ps1
```

### Option 2: Global Profile Setup

```powershell
# Apply to all VS Code instances
.\make-global.ps1
```

### Option 3: Manual Project Setup

```powershell
# Apply to specific project
.\setup-project.ps1
```

## 📂 File Structure

```
dev-pro-2025.code-profile/
├── 📄 dev-pro-2025-profile.json    # Main profile configuration
├── 📁 .vscode/                     # VS Code workspace settings
│   ├── settings.json               # Enhanced editor settings
│   ├── extensions.json             # Required extensions
│   ├── launch.json                 # Debug configurations
│   ├── tasks.json                  # Build tasks
│   ├── snippets/                   # Code snippets
│   └── keybindings.json           # Custom shortcuts
├── 🔧 Scripts/
│   ├── install.ps1                 # Install extensions & settings
│   ├── make-global.ps1            # Apply globally
│   ├── setup-project.ps1          # Quick project setup
│   ├── apply-to-project.ps1       # Comprehensive setup
│   └── uninstall.ps1              # Uninstall profile
├── 🤖 AI Integration/
│   ├── custom_chat_mode.json      # AI assistant config
│   └── userinput.py               # Interactive input handler
└── 📚 Documentation/
    ├── README.md                   # Complete documentation
    ├── QUICK-START.md             # Basic guide
    └── dashboard_rules.md         # Dashboard guidelines
```

## 💡 Usage Examples

### 1. Start New Python Project

```powershell
# Create project and apply Dev-Pro-2025
mkdir my-python-project
cd my-python-project
..\dev-pro-2025.code-profile\setup-project.ps1
code .
```

### 2. Enable Debug Configuration

1. Open VS Code in your project
2. Press `F5` or go to Run > Start Debugging
3. Select from available configurations:
   - Python File
   - Flask App
   - Django App
   - Node.js App

### 3. Use Code Snippets

- Type `pyclass` + Tab → Python class template
- Type `pyfunc` + Tab → Python function template
- Type `jsarrow` + Tab → JavaScript arrow function

### 4. Custom Keybindings

- `Ctrl+Alt+R`: Reload VS Code window
- `Ctrl+Alt+T`: Open integrated terminal
- `Ctrl+Alt+G`: Open Git Graph
- `Ctrl+Alt+P`: Open Command Palette

## 🔧 Customization

### Add Your Own Extensions

Edit `dev-pro-2025-profile.json`:

```json
{
  "extensions": ["existing.extensions", "your.new.extension"]
}
```

### Modify Settings

Edit `.vscode/settings.json`:

```json
{
  "your.custom.setting": "value"
}
```

### Add Code Snippets

Create files in `.vscode/snippets/`:

- `python.json` - Python snippets
- `javascript.json` - JavaScript snippets
- `typescript.json` - TypeScript snippets

## 🐛 Troubleshooting

### Extensions Not Installing

```powershell
# Manual extension installation
code --install-extension ms-python.python
code --install-extension ms-python.pylance
# ... continue for all extensions
```

### Settings Not Applied

```powershell
# Reload VS Code
# Press Ctrl+Shift+P → "Developer: Reload Window"
# Or use custom shortcut: Ctrl+Alt+R
```

### Profile Not Working

```powershell
# Check VS Code profile
code --list-profiles

# Reset to default and reapply
.\uninstall.ps1
.\install.ps1
```

## 📋 Verification Checklist

After installation, verify:

- [ ] 24 extensions installed (`code --list-extensions`)
- [ ] Custom keybindings working (Ctrl+Alt+R)
- [ ] Code snippets available (type `pyfunc` + Tab)
- [ ] Debug configurations visible (F5 menu)
- [ ] Build tasks available (Ctrl+Shift+P → "Tasks: Run Task")
- [ ] Git Graph accessible (Ctrl+Alt+G)
- [ ] Python IntelliSense working
- [ ] Terminal opens with Ctrl+Alt+T

## 🔄 Updates

To update Dev-Pro-2025:

```powershell
# Backup current settings
.\uninstall.ps1

# Get latest version
git pull origin main

# Reinstall
.\install.ps1
```

## 🆘 Support

### Common Issues:

1. **PowerShell Execution Policy**: Run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`
2. **Missing Extensions**: Run `.\install.ps1` again
3. **Settings Override**: Check user settings vs workspace settings priority

### Getting Help:

- Check the complete `README.md` for detailed information
- Review logs in VS Code Output panel
- Use interactive setup: `python userinput.py`

## 🎯 Next Steps

1. **Explore Features**: Try all debug configurations and build tasks
2. **Customize**: Add your preferred extensions and settings
3. **Share**: Set up Dev-Pro-2025 on team projects
4. **Integrate**: Connect with your CI/CD pipeline
5. **Extend**: Create additional snippets and tasks

---

**Happy Coding with Dev-Pro-2025! 🚀**

_Professional Development Environment for Modern Developers_
