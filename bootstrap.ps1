Param(
  [string]$RepoName = "computer-cleaner-tool",
  [string]$GitHubUser = "tantiwongkosrik-max"   # เปลี่ยนได้ถ้าชื่อ user ไม่ตรง
)

$ErrorActionPreference = "Stop"
$RepoUrl = "https://github.com/$GitHubUser/$RepoName.git"

function Write-Info($msg) { Write-Host "==> $msg" -ForegroundColor Cyan }
function Write-Warn($msg) { Write-Host "⚠️  $msg" -ForegroundColor Yellow }
function Write-Ok($msg)   { Write-Host "✅ $msg" -ForegroundColor Green }

function Get-PythonCmd {
  if (Get-Command py -ErrorAction SilentlyContinue) { return "py" }
  elseif (Get-Command python -ErrorAction SilentlyContinue) { return "python" }
  else { throw "ไม่พบ Python 3 กรุณาติดตั้งจาก https://www.python.org/downloads/" }
}

# ตรวจเครื่องมือพื้นฐาน
Write-Info "ตรวจสอบ Git และ Python (และ GitHub CLI ถ้ามี)"
try { git --version | Out-Null } catch { throw "ไม่พบ Git กรุณาติดตั้งจาก https://git-scm.com/downloads" }
$pythonCmd = Get-PythonCmd
$HasGh = $true; try { gh --version | Out-Null } catch { $HasGh = $false }

# สร้างโฟลเดอร์โปรเจกต์
Write-Info "เตรียมโปรเจกต์ $RepoName"
New-Item -ItemType Directory -Force -Path $RepoName | Out-Null
Set-Location $RepoName

# เขียนไฟล์โปรเจกต์
Write-Info "สร้างไฟล์โปรเจกต์ (.gitignore, requirements.txt, README.md, main.py)"

@"
__pycache__/
*.py[cod]
*$py.class
.Python
build/
dist/
*.egg-info/
venv/
.env/
.env.*
.DS_Store
Thumbs.db
computer_cleaner_settings.json
ComputerCleaner_Backup/
*.log
"@ | Set-Content .gitignore -Encoding UTF8

"psutil>=5.9.0" | Set-Content requirements.txt -Encoding UTF8

@"
# 🧹 Computer Cleaner Tool

เครื่องมือทำความสะอาดคอมพิวเตอร์ที่ช่วยลบไฟล์ชั่วคราว/แคช เคลียร์ถังขยะ และดูข้อมูลระบบ ด้วย GUI ที่ใช้งานง่าย (Python + tkinter).

วิธีใช้งานย่อ:
1) ติดตั้ง: pip install -r requirements.txt
2) รัน: python main.py
3) เลือก ""🔍 สแกนหาไฟล์ขยะ"" แล้ว ""🧹 เริ่มทำความสะอาด""

หมายเหตุ:
- หากต้องการสิทธิ์ลบไฟล์ระบบ/ชั่วคราวมากขึ้น ให้เปิดโปรแกรมด้วย Run as Administrator
"@ | Set-Content README.md -Encoding UTF8

@"
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os, sys, shutil, platform, threading, json
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from datetime import datetime

try:
    import psutil
except ImportError:
    print("กรุณาติดตั้ง psutil ด้วยคำสั่ง: pip install psutil")
    sys.exit(1)

class ComputerCleaner:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🧹 Computer Cleaner Tool")
        self.root.geometry("900x650")
        self.is_scanning = False
        self.is_cleaning = False
        self.scanned_files = []
        self.total_scan_size = 0
        self.cleaned_files = 0
        self.freed_space = 0

        self.backup_enabled = tk.BooleanVar(value=True)
        self.days_var = tk.IntVar(value=30)

        self.build_ui()
        self.load_settings()

    def build_ui(self):
        header = tk.Frame(self.root, bg="#2c3e50")
        header.pack(fill="x")
        tk.Label(header, text="Computer Cleaner Tool", font=("Arial", 20, "bold"),
                 fg="white", bg="#2c3e50").pack(pady=(10, 0))
        tk.Label(header, text="ทำให้คอมของคุณเร็วเหมือนเครื่องใหม่! 🚀",
                 fg="#ecf0f1", bg="#2c3e50").pack(pady=(0, 10))

        self.nb = ttk.Notebook(self.root)
        self.nb.pack(fill="both", expand=True, padx=12, pady=10)

        self.clean_tab = ttk.Frame(self.nb)
        self.info_tab = ttk.Frame(self.nb)
        self.settings_tab = ttk.Frame(self.nb)

        self.nb.add(self.clean_tab, text="🧹 ทำความสะอาด")
        self.nb.add(self.info_tab, text="📊 ข้อมูลระบบ")
        self.nb.add(self.settings_tab, text="⚙️ การตั้งค่า")

        self.build_clean_tab()
        self.build_info_tab()
        self.build_settings_tab()
        self.build_status_bar()

    def build_clean_tab(self):
        self.clean_options = {
            "temp_files": tk.BooleanVar(value=True),
            "browser_cache": tk.BooleanVar(value=True),
            "recycle_bin": tk.BooleanVar(value=True),
            "system_cache": tk.BooleanVar(value=True),
            "log_files": tk.BooleanVar(value=False),
            "old_downloads": tk.BooleanVar(value=False),
        }

        grp = tk.LabelFrame(self.clean_tab, text="เลือกสิ่งที่ต้องการทำความสะอาด")
        grp.pack(fill="x", padx=10, pady=10)
        items = [
            ("temp_files", "🗂️ ไฟล์ชั่วคราว (Temp)"),
            ("browser_cache", "🌐 แคชเบราว์เซอร์"),
            ("recycle_bin", "🗑️ ถังขยะ (Recycle Bin)"),
            ("system_cache", "💾 แคชระบบ"),
            ("log_files", "📄 ไฟล์ Log"),
            ("old_downloads", "📁 ไฟล์ดาวน์โหลดเก่า (30+วัน)"),
        ]
        for i, (k, label) in enumerate(items):
            tk.Checkbutton(grp, text=label, variable=self.clean_options[k]).grid(row=i//2, column=i%2, sticky="w", padx=10, pady=4)
        grp.grid_columnconfigure(0, weight=1); grp.grid_columnconfigure(1, weight=1)

        btns = tk.Frame(self.clean_tab); btns.pack(fill="x", padx=10, pady=8)
        self.scan_btn = tk.Button(btns, text="🔍 สแกนหาไฟล์ขยะ", command=self.start_scan, bg="#3498db", fg="white")
        self.clean_btn = tk.Button(btns, text="🧹 เริ่มทำความสะอาด", command=self.start_cleaning, state="disabled", bg="#e74c3c", fg="white")
        self.scan_btn.pack(side="left", expand=True, fill="x", padx=(0,6))
        self.clean_btn.pack(side="left", expand=True, fill="x", padx=(6,0))

        self.progress_var = tk.DoubleVar()
        ttk.Progressbar(self.clean_tab, variable=self.progress_var, maximum=100).pack(fill="x", padx=10, pady=(0,8))

        self.stats_label = tk.Label(self.clean_tab, text="พร้อมสำหรับการสแกน")
        self.stats_label.pack(anchor="w", padx=12)

        self.result = scrolledtext.ScrolledText(self.clean_tab, height=16, font=("Consolas", 10))
        self.result.pack(fill="both", expand=True, padx=10, pady=10)
        self.log("🎉 ยินดีต้อนรับ! กดสแกนเพื่อเริ่มค้นหาไฟล์ขยะ")

    def build_info_tab(self):
        self.info_text = scrolledtext.ScrolledText(self.info_tab, font=("Consolas", 10))
        self.info_text.pack(fill="both", expand=True, padx=10, pady=10)
        tk.Button(self.info_tab, text="🔄 รีเฟรชข้อมูล", command=self.refresh_info, bg="#27ae60", fg="white").pack(pady=(0,10))
        self.refresh_info()

    def build_settings_tab(self):
        fr = tk.LabelFrame(self.settings_tab, text="การตั้งค่า")
        fr.pack(fill="x", padx=10, pady=10)
        tk.Checkbutton(fr, text="💾 สร้างไฟล์สำรองก่อนลบ (แนะนำ)", variable=self.backup_enabled).pack(anchor="w", padx=12, pady=6)

        row = tk.Frame(fr); row.pack(anchor="w", padx=12, pady=6)
        tk.Label(row, text="📅 ลบไฟล์ที่เก่ากว่า").pack(side="left")
        tk.Spinbox(row, from_=1, to=365, width=6, textvariable=self.days_var).pack(side="left", padx=6)
        tk.Label(row, text="วัน").pack(side="left")

        tk.Button(self.settings_tab, text="💾 บันทึกการตั้งค่า", command=self.save_settings, bg="#f39c12", fg="white").pack(pady=10)

    def build_status_bar(self):
        bar = tk.Frame(self.root, relief="sunken", bd=1); bar.pack(fill="x", side="bottom")
        self.status = tk.Label(bar, text="พร้อมใช้งาน"); self.status.pack(side="left", padx=8)
        self.disk_label = tk.Label(bar, text=""); self.disk_label.pack(side="right", padx=8)
        self.update_disk_label()

    def log(self, msg):
        self.result.insert(tk.END, msg + "\n"); self.result.see(tk.END); self.root.update_idletasks()
    def update_status(self, msg):
        self.status.config(text=msg); self.root.update_idletasks()

    def format_size(self, n):
        for unit in ["B","KB","MB","GB","TB"]:
            if n < 1024: return f"{n:.2f} {unit}"
            n /= 1024
        return f"{n:.2f} PB"

    def update_disk_label(self):
        try:
            drive = "C:\\" if platform.system()=="Windows" else "/"
            u = shutil.disk_usage(drive)
            self.disk_label.config(text=f"💿 {u.used/1e9:.1f}GB / {u.total/1e9:.1f}GB (เหลือ {u.free/1e9:.1f}GB)")
        except Exception:
            self.disk_label.config(text="💿 ไม่สามารถอ่านข้อมูลดิสก์ได้")

    # Settings
    def save_settings(self):
        data = {"backup_enabled": self.backup_enabled.get(), "days_to_keep": self.days_var.get(),
                "clean_options": {k: v.get() for k, v in self.clean_options.items()}}
        try:
            with open(os.path.join(os.path.expanduser("~"), "computer_cleaner_settings.json"), "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            messagebox.showinfo("สำเร็จ", "บันทึกการตั้งค่าเรียบร้อย")
        except Exception as e:
            messagebox.showerror("ผิดพลาด", str(e))

    def load_settings(self):
        try:
            p = os.path.join(os.path.expanduser("~"), "computer_cleaner_settings.json")
            if os.path.exists(p):
                with open(p, "r", encoding="utf-8") as f:
                    d = json.load(f)
                self.backup_enabled.set(d.get("backup_enabled", True))
                self.days_var.set(d.get("days_to_keep", 30))
                for k, v in d.get("clean_options", {}).items():
                    if k in self.clean_options: self.clean_options[k].set(v)
        except Exception: pass

    # Scan
    def start_scan(self):
        if self.is_scanning or self.is_cleaning: return
        self.is_scanning = True
        self.scanned_files = []; self.total_scan_size = 0
        self.result.delete(1.0, tk.END); self.progress_var.set(0)
        self.update_status("🔍 กำลังสแกน..."); self.clean_btn.config(state="disabled")
        threading.Thread(target=self.scan_worker, daemon=True).start()

    def walk_and_collect(self, root_dir, older_than_secs=None, name_filter=None):
        files, total = [], 0
        if not os.path.exists(root_dir): return files, total
        for r, dnames, fnames in os.walk(root_dir):
            for fn in fnames:
                p = os.path.join(r, fn)
                try:
                    if name_filter and not name_filter(p): continue
                    if older_than_secs:
                        if (datetime.now().timestamp() - os.path.getmtime(p)) < older_than_secs: continue
                    sz = os.path.getsize(p); files.append(p); total += sz
                except Exception: pass
        return files, total

    def scan_temp(self):
        dirs = list(filter(None, [
            os.environ.get("TEMP"), os.environ.get("TMP"),
            os.path.join(os.environ.get("USERPROFILE",""), "AppData", "Local", "Temp"),
            "C:\\Windows\\Temp"
        ]))
        allf, total = [], 0
        for d in dirs:
            f, s = self.walk_and_collect(d, older_than_secs=3600)  # >1hr
            allf += f; total += s
        return allf, total

    def scan_browser_cache(self):
        u = os.environ.get("USERPROFILE","")
        dirs = [
            os.path.join(u,"AppData","Local","Google","Chrome","User Data","Default","Cache"),
            os.path.join(u,"AppData","Local","Microsoft","Edge","User Data","Default","Cache"),
            os.path.join(u,"AppData","Local","Mozilla","Firefox","Profiles"),
        ]
        allf, total = [], 0
        for d in dirs:
            f, s = self.walk_and_collect(d)
            allf += f; total += s
        return allf, total

    def scan_recycle(self):
        allf, total = [], 0
        for drv in ["C:\\","D:\\","E:\\","F:\\"]:
            d = os.path.join(drv, "$Recycle.Bin")
            f, s = self.walk_and_collect(d)
            allf += f; total += s
        return allf, total

    def scan_system_cache(self):
        dirs = [
            "C:\\Windows\\SoftwareDistribution\\Download",
            "C:\\Windows\\System32\\config\\systemprofile\\AppData\\Local\\Microsoft\\Windows\\INetCache",
        ]
        allf, total = [], 0
        older = self.days_var.get()*24*3600
        for d in dirs:
            f, s = self.walk_and_collect(d, older_than_secs=older)
            allf += f; total += s
        return allf, total

    def scan_logs(self):
        dirs = [
            "C:\\Windows\\Logs",
            "C:\\ProgramData\\Logs",
            os.path.join(os.environ.get("USERPROFILE",""),"AppData","Local","Logs"),
        ]
        allf, total = [], 0
        for d in dirs:
            f, s = self.walk_and_collect(d, name_filter=lambda p: p.lower().endswith((".log",".txt")))
            allf += f; total += s
        return allf, total

    def scan_old_downloads(self):
        d = os.path.join(os.path.expanduser("~"), "Downloads")
        older = self.days_var.get()*24*3600
        return self.walk_and_collect(d, older_than_secs=older)

    def scan_worker(self):
        tasks = []
        if self.clean_options["temp_files"].get():      tasks.append(("ไฟล์ชั่วคราว", self.scan_temp))
        if self.clean_options["browser_cache"].get():   tasks.append(("แคชเบราว์เซอร์", self.scan_browser_cache))
        if self.clean_options["recycle_bin"].get():     tasks.append(("ถังขยะ", self.scan_recycle))
        if self.clean_options["system_cache"].get():    tasks.append(("แคชระบบ", self.scan_system_cache))
        if self.clean_options["log_files"].get():       tasks.append(("ไฟล์ Log", self.scan_logs))
        if self.clean_options["old_downloads"].get():   tasks.append(("ดาวน์โหลดเก่า", self.scan_old_downloads))

        total = len(tasks) or 1
        for i,(name, fn) in enumerate(tasks):
            try:
                self.log(f"• สแกน{name}...")
                files, size = fn()
                self.scanned_files += files
                self.total_scan_size += size
                self.log(f"  ✅ พบ {len(files):,} รายการ ({self.format_size(size)})")
            except Exception as e:
                self.log(f"  ❌ {name} ผิดพลาด: {e}")
            self.progress_var.set((i+1)/total*100)

        if self.scanned_files:
            self.clean_btn.config(state="normal")
            self.stats_label.config(text=f"📊 พบ {len(self.scanned_files):,} รายการ | {self.format_size(self.total_scan_size)}")
            self.update_status("✅ สแกนเสร็จสิ้น")
        else:
            self.stats_label.config(text="🎉 ไม่พบไฟล์ขยะ")
            self.update_status("🎉 คอมสะอาดแล้ว")
        self.is_scanning = False

    # Clean
    def start_cleaning(self):
        if self.is_cleaning or not self.scanned_files: return
        if not messagebox.askyesno("ยืนยัน", f"ลบ {len(self.scanned_files):,} รายการ? การลบอาจย้อนกลับไม่ได้"):
            return
        self.is_cleaning = True
        self.cleaned_files = 0; self.freed_space = 0
        self.update_status("🧹 กำลังทำความสะอาด...")
        self.clean_btn.config(state="disabled")
        threading.Thread(target=self.clean_worker, daemon=True).start()

    def backup_file(self, src, backup_root):
        try:
            os.makedirs(backup_root, exist_ok=True)
            base = os.path.basename(src) or "dir"
            ts = datetime.now().strftime("%Y%m%d_%H%M%S")
            dst = os.path.join(backup_root, f"{base}_{ts}.bak")
            if os.path.isfile(src): shutil.copy2(src, dst)
            else: shutil.copytree(src, dst, dirs_exist_ok=True)
        except Exception: pass

    def clean_worker(self):
        backup_root = os.path.join(os.path.expanduser("~"), "ComputerCleaner_Backup", datetime.now().strftime("%Y%m%d_%H%M%S")) if self.backup_enabled.get() else None
        total = len(self.scanned_files)
        for i, p in enumerate(self.scanned_files):
            try:
                if not os.path.exists(p): continue
                size = 0
                if os.path.isfile(p): size = os.path.getsize(p)
                else:
                    for r, d, fns in os.walk(p):
                        for fn in fns:
                            try: size += os.path.getsize(os.path.join(r, fn))
                            except: pass
                if backup_root: self.backup_file(p, backup_root)
                if os.path.isfile(p): os.remove(p)
                else: shutil.rmtree(p, ignore_errors=True)
                self.cleaned_files += 1; self.freed_space += size
            except Exception as e:
                self.log(f"⚠️ ลบไม่ได้: {p} ({e})")
            self.progress_var.set((i+1)/total*100)
            if i % 50 == 0:
                self.log(f"กำลังลบ... {self.cleaned_files:,}/{total:,}")

        self.stats_label.config(text=f"✅ ลบแล้ว {self.cleaned_files:,} | คืน {self.format_size(self.freed_space)}")
        self.update_status("✅ ทำความสะอาดเสร็จสิ้น")
        messagebox.showinfo("สำเร็จ", f"ลบแล้ว {self.cleaned_files:,} รายการ\nคืนพื้นที่ {self.format_size(self.freed_space)}")
        self.is_cleaning = False

    # Info
    def refresh_info(self):
        self.info_text.delete(1.0, tk.END)
        try:
            info = []
            info.append("🖥️ ระบบปฏิบัติการ: " + platform.platform())
            info.append(f"⚙️ CPU คอร์: {psutil.cpu_count(logical=False)} | เธรด: {psutil.cpu_count(logical=True)}")
            info.append(f"💡 CPU ใช้งาน: {psutil.cpu_percent(interval=0.5):.1f}%")
            vm = psutil.virtual_memory()
            info.append(f"💾 RAM: {vm.used/1e9:.1f}GB / {vm.total/1e9:.1f}GB ({vm.percent:.1f}%)")
            d = psutil.disk_usage("C:\\" if platform.system()=="Windows" else "/")
            info.append(f"💿 ดิสก์: {d.used/1e9:.1f}GB / {d.total/1e9:.1f}GB ({d.percent:.1f}%)")
            net = psutil.net_io_counters()
            info.append(f"🌐 ส่ง: {net.bytes_sent/1e6:.1f}MB | รับ: {net.bytes_recv/1e6:.1f}MB")
            self.info_text.insert(tk.END, "\n".join(info))
        except Exception as e:
            self.info_text.insert(tk.END, f"อ่านข้อมูลไม่ได้: {e}")

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = ComputerCleaner()
    app.run()
"@ | Set-Content main.py -Encoding UTF8

# ตั้งค่า Git และ commit แรก
Write-Info "ตั้งค่า Git และ commit แรก"
git init | Out-Null
git add .
git commit -m "🎉 Initial commit: Computer Cleaner Tool (scan + clean + settings + system info)" | Out-Null

# สร้าง repo และ push ไป GitHub
if ($HasGh) {
  Write-Info "สร้าง GitHub repository ผ่าน gh (ต้อง gh auth login ก่อน)"
  try {
    gh repo create "$GitHubUser/$RepoName" --public --source=. --remote=origin --push
    Write-Ok "สร้างและ push ไปยัง GitHub แล้ว: $RepoUrl"
  } catch {
    Write-Warn "สร้างผ่าน gh ไม่สำเร็จ: $($_.Exception.Message)"
    Write-Warn "โปรดสร้าง repo เองที่ https://github.com/new ชื่อ $RepoName แล้วรัน:"
    Write-Host "  git remote add origin $RepoUrl"
    Write-Host "  git branch -M main"
    Write-Host "  git push -u origin main"
  }
} else {
  Write-Warn "ไม่พบ GitHub CLI (gh). แนะนำติดตั้งและรัน: gh auth login"
  Write-Warn "หรือสร้าง repo เองที่ https://github.com/new แล้วรัน:"
  Write-Host "  git remote add origin $RepoUrl"
  Write-Host "  git branch -M main"
  Write-Host "  git push -u origin main"
}

# ทดสอบการใช้งาน
Write-Info "ติดตั้ง dependencies และรันทดสอบ"
& $pythonCmd -m pip install -r requirements.txt
& $pythonCmd main.py

Write-Ok "เสร็จสิ้น!"