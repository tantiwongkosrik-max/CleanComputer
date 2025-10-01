# 🚀 Dev-Pro-2025 Profile - Complete Setup

**Professional Development Environment for VS Code**

✨ **สำเร็จแล้ว! Dev-Pro-2025 ได้ถูกติดตั้งและกำหนดค่าเสร็จสิ้น**

## 🎯 What's Configured

### ✅ Global VS Code Settings Applied

- Enhanced editor configuration
- Custom keybindings (Ctrl+Alt+R, Ctrl+Alt+T, etc.)
- Professional color scheme and UI settings
- Python and JavaScript optimizations

### ✅ Project Template Ready

- Complete `.vscode` configuration template
- Debug configurations for 10+ languages
- Build tasks for development workflow
- Code snippets for Python and JavaScript
- Extension recommendations

### ✅ Automatic Project Setup

- Template system for instant project configuration
- PowerShell functions for easy application
- Context menu integration (optional)

## 🚀 How to Use

### Option 1: Quick Apply Script

```powershell
# Navigate to any project folder
cd your-project-folder

# Apply Dev-Pro-2025
c:\Users\UsEr\Project-All\intelligent-automation-autogen\dev-pro-2025.code-profile\apply-dev-pro.ps1

# Open VS Code
code .
```

### Option 2: Manual Template Copy

```powershell
# Copy template to your project
Copy-Item "$env:USERPROFILE\.vscode-templates\dev-pro-2025" ".\.vscode" -Recurse -Force

# Open VS Code
code .
```

### Option 3: PowerShell Function (if configured)

```powershell
# Use the devpro function (if PowerShell profile was updated)
devpro
code .
```

## 📋 Features Available

### 🐛 Debug Configurations (Press F5)

- **Python**: Script, Flask app, Django app, FastAPI
- **JavaScript**: Node.js, Browser debugging
- **Web**: Chrome debugging for web apps
- **C++**: GDB debugging
- **Java**: Java application debugging
- **Go**: Delve debugging
- **Rust**: LLDB debugging

### ⌨️ Custom Keybindings

- **Ctrl+Alt+R**: Reload VS Code window
- **Ctrl+Alt+T**: Open integrated terminal
- **Ctrl+Alt+G**: Open Git Graph
- **Ctrl+Alt+P**: Open Command Palette

### 🎨 Code Snippets

**Python:**

- `pyclass` → Python class template
- `pyfunc` → Python function template
- `pyasync` → Async function template
- `pytest` → Test function template

**JavaScript:**

- `jsfunc` → JavaScript function
- `jsarrow` → Arrow function
- `jsclass` → Class template
- `jsasync` → Async function

### 🔧 Build Tasks (Ctrl+Shift+P → "Tasks: Run Task")

- **Run Python Script**: Execute current Python file
- **Start Flask Development Server**: Run Flask app
- **Start Django Development Server**: Run Django app
- **Run Tests**: Execute test suite
- **Install Python Dependencies**: pip install -r requirements.txt
- **Lint Python Code**: Run linting tools
- **Format Code**: Auto-format current file
- **Build Project**: General build task

## 🔌 Extensions Included (24 Total)

### Core Development

- Python (ms-python.python)
- Pylance (ms-python.pylance)
- Python Debugger (ms-python.debugpy)
- Jupyter (ms-toolsai.jupyter)

### Web Development

- HTML/CSS/JS Support
- Live Server (ritwickdey.liveserver)
- Thunder Client (rangav.vscode-thunder-client)

### Version Control

- Git Graph (mhutchie.git-graph)
- GitLens (eamodio.gitlens)

### Code Quality

- ESLint (dbaeumer.vscode-eslint)
- Prettier (esbenp.prettier-vscode)
- Error Lens (usernamehw.errorlens)

### Productivity

- Auto Rename Tag (formulahendry.auto-rename-tag)
- Bracket Pair Colorizer (coenraads.bracket-pair-colorizer)
- Path Intellisense (christian-kohler.path-intellisense)

### Remote Development

- Remote SSH (ms-vscode-remote.remote-ssh)
- Remote Containers (ms-vscode-remote.remote-containers)
- Remote WSL (ms-vscode-remote.remote-wsl)

### Database & Cloud

- MySQL (formulahendry.vscode-mysql)
- MongoDB (mongodb.mongodb-vscode)
- Azure Tools (ms-vscode.vscode-azure-account)
- Docker (ms-azuretools.vscode-docker)

### AI & Advanced

- GitHub Copilot (github.copilot)
- REST Client (humao.rest-client)

## 🧪 Verification

Run the test script to verify installation:

```powershell
cd "c:\Users\UsEr\Project-All\intelligent-automation-autogen\dev-pro-2025.code-profile"
.\test-simple.ps1
```

## 📂 File Structure

```
dev-pro-2025.code-profile/
├── 📄 dev-pro-2025-profile.json         # Main profile configuration
├── 📁 .vscode/                          # Complete VS Code workspace template
│   ├── settings.json                    # Enhanced editor settings
│   ├── extensions.json                  # Required extensions list
│   ├── launch.json                      # Debug configurations (10 languages)
│   ├── tasks.json                       # Build tasks (8 tasks)
│   ├── keybindings.json                # Custom keybindings
│   ├── python.code-snippets            # Python code snippets
│   └── javascript.code-snippets        # JavaScript code snippets
├── 🔧 Scripts/
│   ├── install.ps1                      # Install extensions & settings
│   ├── make-global.ps1                  # Apply globally to VS Code
│   ├── make-permanent-simple.ps1        # Setup auto-application
│   ├── apply-dev-pro.ps1               # Quick project setup
│   ├── test-simple.ps1                 # Test installation
│   └── uninstall.ps1                   # Remove profile
├── 🤖 AI Integration/
│   ├── custom_chat_mode.json           # Enhanced AI assistant config
│   └── userinput.py                    # Interactive Python utility
├── 📚 Documentation/
│   ├── README.md                        # This file
│   ├── QUICK-START.md                   # Basic quick start
│   ├── ULTIMATE-QUICK-START.md          # Complete guide
│   └── dashboard_rules.md              # Dashboard management rules
└── 🖱️ Integration/
    └── dev-pro-2025-context-menu.reg   # Windows context menu (optional)
```

## 🔄 Template Location

Your Dev-Pro-2025 template is stored at:

```
C:\Users\UsEr\.vscode-templates\dev-pro-2025\
```

This template can be applied to any project using the scripts provided.

## 🎓 Usage Examples

### Example 1: New Python Project

```powershell
mkdir my-python-project
cd my-python-project
..\dev-pro-2025.code-profile\apply-dev-pro.ps1
# Creates .vscode folder with complete configuration
# Press F5 → Select "Python File" to debug
```

### Example 2: Existing Web Project

```powershell
cd existing-web-project
Copy-Item "$env:USERPROFILE\.vscode-templates\dev-pro-2025" ".\.vscode" -Recurse -Force
code .
# Use Ctrl+Alt+T to open terminal
# Use Live Server extension for web development
```

### Example 3: Flask Development

```powershell
cd flask-project
..\dev-pro-2025.code-profile\apply-dev-pro.ps1
# Press F5 → Select "Flask App" to debug Flask application
# Use Ctrl+Shift+P → "Tasks: Run Task" → "Start Flask Development Server"
```

## 🆘 Troubleshooting

### Extensions Not Working

```powershell
# Check if extensions are installed
code --list-extensions

# Reinstall if needed
cd "c:\Users\UsEr\Project-All\intelligent-automation-autogen\dev-pro-2025.code-profile"
.\install.ps1
```

### Settings Not Applied

```powershell
# Reload VS Code window
# Press Ctrl+Alt+R (custom keybinding)
# Or Ctrl+Shift+P → "Developer: Reload Window"
```

### Template Missing

```powershell
# Reinstall template
cd "c:\Users\UsEr\Project-All\intelligent-automation-autogen\dev-pro-2025.code-profile"
.\make-permanent-simple.ps1
```

## 🔄 Updates & Maintenance

### Update Extensions

Extensions will auto-update, or manually update via VS Code Extensions panel.

### Update Configuration

Modify files in `.vscode-templates\dev-pro-2025\` and they will apply to new projects.

### Backup Configuration

```powershell
# Backup current template
Copy-Item "$env:USERPROFILE\.vscode-templates\dev-pro-2025" "dev-pro-2025-backup" -Recurse
```

## 🎯 Next Steps

1. **Try the debug configurations**: Press F5 in any project
2. **Use code snippets**: Type `pyfunc` + Tab in Python files
3. **Explore tasks**: Ctrl+Shift+P → "Tasks: Run Task"
4. **Customize**: Modify template files to suit your needs
5. **Share**: Apply Dev-Pro-2025 to team projects

---

## 🏆 Success!

**Dev-Pro-2025 is now permanently configured!**

✅ **Global VS Code settings applied**  
✅ **Project template system ready**  
✅ **24 professional extensions installed**  
✅ **Debug configurations for 10+ languages**  
✅ **Custom keybindings and snippets**  
✅ **Build tasks and automation**

**From now on, you can apply Dev-Pro-2025 to any project instantly!**

---

_Professional Development Environment by Dev-Pro-2025_
