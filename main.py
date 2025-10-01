#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🧹 Computer Cleaner Tool - เครื่องมือทำความสะอาดคอมพิวเตอร์
ทำให้คอมของคุณเร็วเหมือนเครื่องใหม่!
Author: Max Tantiwongkosrik
Version: 1.0.0
Date: 2025-10-01
"""

import os
import sys
import shutil
import tempfile
import subprocess
import platform
import threading
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog
from pathlib import Path
import json
from datetime import datetime, timedelta
import time
import webbrowser
import hashlib

try:
    import psutil
except ImportError:
    print("❌ กรุณาติดตั้ง psutil ด้วยคำสั่ง: pip install psutil")
    sys.exit(1)

class ComputerCleaner:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🧹 Computer Cleaner Tool v1.0.0 - เครื่องมือทำความสะอาดคอม")
        self.root.geometry("900x700")
        self.root.configure(bg='#f0f2f5')
        self.root.resizable(True, True)
        
        # สถานะการทำงาน
        self.is_cleaning = False
        self.is_scanning = False
        self.cleaned_files = 0
        self.freed_space = 0
        self.scanned_files = []
        self.total_scan_size = 0
        
        self.setup_gui()
        self.load_settings()
        self.auto_refresh_system_info()
    
    def setup_gui(self):
        """สร้าง GUI หลัก"""
        # หัวข้อหลัก
        self.create_header()
        
        # แท็บหลัก
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=15, pady=(0, 10))
        
        # สร้างแท็บต่างๆ
        self.create_cleaning_tab()
        self.create_system_info_tab()
        self.create_optimization_tab()
        self.create_settings_tab()
        self.create_about_tab()
        
        # สถานะด้านล่าง
        self.create_status_bar()
    
    def create_header(self):
        """สร้างหัวข้อหลัก"""
        header_frame = tk.Frame(self.root, bg='#2c3e50', height=100)
        header_frame.pack(fill='x', pady=(0, 15))
        header_frame.pack_propagate(False)
        
        # Title
        title_label = tk.Label(
            header_frame,
            text="🧹 Computer Cleaner Tool",
            font=('Arial', 24, 'bold'),
            fg='white',
            bg='#2c3e50'
        )
        title_label.pack(pady=(10, 0))
        
        # Subtitle
        subtitle_label = tk.Label(
            header_frame,
            text="ทำให้คอมของคุณเร็วเหมือนเครื่องใหม่! 🚀",
            font=('Arial', 14),
            fg='#ecf0f1',
            bg='#2c3e50'
        )
        subtitle_label.pack()
        
        # Version
        version_label = tk.Label(
            header_frame,
            text="Version 1.0.0 | By Max Tantiwongkosrik",
            font=('Arial', 10),
            fg='#bdc3c7',
            bg='#2c3e50'
        )
        version_label.pack(pady=(5, 10))
    
    def create_cleaning_tab(self):
        """สร้างแท็บทำความสะอาด"""
        cleaning_frame = ttk.Frame(self.notebook)
        self.notebook.add(cleaning_frame, text="🧹 ทำความสะอาด")
        
        # ตัวเลือกการทำความสะอาด
        options_frame = tk.LabelFrame(
            cleaning_frame, 
            text="เลือกสิ่งที่ต้องการทำความสะอาด", 
            font=('Arial', 11, 'bold'),
            bg='white',
            relief='groove'
        )
        options_frame.pack(fill='x', padx=15, pady=10)
        
        self.clean_options = {}
        options = [
            ("temp_files", "🗂️ ไฟล์ชั่วคราว (Temporary Files)", True, "ลบไฟล์ temp ที่ไม่จำเป็น"),
            ("browser_cache", "🌐 แคชเบราว์เซอร์ (Browser Cache)", True, "ล้างแคช Chrome, Edge, Firefox"),
            ("recycle_bin", "🗑️ ถังขยะ (Recycle Bin)", True, "เคลียร์ถังขยะให้สะอาด"),
            ("system_cache", "💾 แคชระบบ (System Cache)", True, "ลบแคชระบบที่เก่า"),
            ("log_files", "📄 ไฟล์ Log และรายงาน", False, "ทำความสะอาดไฟล์ log"),
            ("old_downloads", "📁 ไฟล์ดาวน์โหลดเก่า (30+ วัน)", False, "ลบไฟล์ดาวน์โหลดที่เก่า"),
            ("duplicate_files", "👥 ไฟล์ซ้ำ (Duplicate Files)", False, "ค้นหาและลบไฟล์ที่ซ้ำ"),
            ("empty_folders", "📂 โฟลเดอร์ว่าง", False, "ลบโฟลเดอร์ที่ไม่มีไฟล์")
        ]
        
        for i, (key, text, default, desc) in enumerate(options):
            var = tk.BooleanVar(value=default)
            self.clean_options[key] = var
            
            option_frame = tk.Frame(options_frame, bg='white')
            option_frame.grid(row=i//2, column=i%2, sticky='ew', padx=10, pady=5)
            
            cb = tk.Checkbutton(
                option_frame,
                text=text,
                variable=var,
                font=('Arial', 10),
                bg='white',
                anchor='w'
            )
            cb.pack(anchor='w')
            
            desc_label = tk.Label(
                option_frame,
                text=f"   {desc}",
                font=('Arial', 8),
                fg='#7f8c8d',
                bg='white',
                anchor='w'
            )
            desc_label.pack(anchor='w')
        
        # Configure grid weights
        options_frame.grid_columnconfigure(0, weight=1)
        options_frame.grid_columnconfigure(1, weight=1)
        
        # ปุ่มการทำงาน
        button_frame = tk.Frame(cleaning_frame, bg='#f0f2f5')
        button_frame.pack(fill='x', padx=15, pady=10)
        
        self.scan_btn = tk.Button(
            button_frame,
            text="🔍 สแกนหาไฟล์ขยะ",
            command=self.start_scan,
            bg='#3498db',
            fg='white',
            font=('Arial', 11, 'bold'),
            height=2,
            cursor='hand2',
            relief='flat'
        )
        self.scan_btn.pack(side='left', padx=(0, 10), fill='x', expand=True)
        
        self.clean_btn = tk.Button(
            button_frame,
            text="🧹 เริ่มทำความสะอาด",
            command=self.start_cleaning,
            bg='#e74c3c',
            fg='white',
            font=('Arial', 11, 'bold'),
            height=2,
            state='disabled',
            cursor='hand2',
            relief='flat'
        )
        self.clean_btn.pack(side='left', padx=(0, 10), fill='x', expand=True)
        
        self.export_btn = tk.Button(
            button_frame,
            text="📊 ส่งออกรายงาน",
            command=self.export_report,
            bg='#f39c12',
            fg='white',
            font=('Arial', 11, 'bold'),
            height=2,
            cursor='hand2',
            relief='flat'
        )
        self.export_btn.pack(side='left', fill='x', expand=True)
        
        # Progress และสถิติ
        progress_frame = tk.Frame(cleaning_frame, bg='#f0f2f5')
        progress_frame.pack(fill='x', padx=15, pady=5)
        
        self.progress_var = tk.DoubleVar()
        self.progress = ttk.Progressbar(
            progress_frame,
            variable=self.progress_var,
            maximum=100
        )
        self.progress.pack(fill='x', pady=(0, 5))
        
        # สถิติการสแกน
        stats_frame = tk.Frame(progress_frame, bg='#f0f2f5')
        stats_frame.pack(fill='x')
        
        self.stats_label = tk.Label(
            stats_frame,
            text="พร้อมสำหรับการสแกน",
            font=('Arial', 10),
            bg='#f0f2f5',
            fg='#2c3e50'
        )
        self.stats_label.pack(side='left')
        
        self.time_label = tk.Label(
            stats_frame,
            text="",
            font=('Arial', 10),
            bg='#f0f2f5',
            fg='#7f8c8d'
        )
        self.time_label.pack(side='right')
        
        # พื้นที่แสดงผล
        result_frame = tk.LabelFrame(
            cleaning_frame,
            text="ผลการทำงาน",
            font=('Arial', 11, 'bold'),
            bg='white'
        )
        result_frame.pack(fill='both', expand=True, padx=15, pady=10)
        
        self.result_text = scrolledtext.ScrolledText(
            result_frame,
            height=12,
            font=('Consolas', 9),
            bg='#fafafa',
            wrap=tk.WORD
        )
        self.result_text.pack(fill='both', expand=True, padx=5, pady=5)
        
        # เพิ่มข้อความต้อนรับ
        welcome_text = """🎉 ยินดีต้อนรับสู่ Computer Cleaner Tool!

📋 วิธีการใช้งาน:
1. เลือกประเภทไฟล์ที่ต้องการทำความสะอาด
2. คลิก "🔍 สแกนหาไฟล์ขยะ" เพื่อค้นหาไฟล์ที่สามารถลบได้
3. ตรวจสอบรายการไฟล์ที่จะลบ
4. คลิก "🧹 เริ่มทำความสะอาด" เพื่อลบไฟล์

⚠️ คำแนะนำ: 
• เปิดใช้งานการสำรองข้อมูลในแท็บการตั้งค่า
• ปิดโปรแกรมอื่นๆ ก่อนทำความสะอาด
• สแกนก่อนทำความสะอาดเสมอ

🚀 พร้อมเริ่มต้นแล้ว!
"""
        self.result_text.insert(tk.END, welcome_text)
    
    def create_system_info_tab(self):
        """สร้างแท็บข้อมูลระบบ"""
        info_frame = ttk.Frame(self.notebook)
        self.notebook.add(info_frame, text="📊 ข้อมูลระบบ")
        
        # ปุ่มและตัวเลือก
        control_frame = tk.Frame(info_frame, bg='#f0f2f5')
        control_frame.pack(fill='x', padx=15, pady=10)
        
        refresh_btn = tk.Button(
            control_frame,
            text="🔄 รีเฟรชข้อมูล",
            command=self.refresh_system_info,
            bg='#27ae60',
            fg='white',
            font=('Arial', 10, 'bold'),
            cursor='hand2',
            relief='flat'
        )
        refresh_btn.pack(side='left', padx=(0, 10))
        
        self.auto_refresh_var = tk.BooleanVar(value=True)
        auto_cb = tk.Checkbutton(
            control_frame,
            text="รีเฟรชอัตโนมัติทุก 5 วินาที",
            variable=self.auto_refresh_var,
            font=('Arial', 9),
            bg='#f0f2f5'
        )
        auto_cb.pack(side='left')
        
        # ข้อมูลระบบ
        self.system_info_text = scrolledtext.ScrolledText(
            info_frame,
            font=('Consolas', 10),
            bg='#fafafa',
            wrap=tk.WORD
        )
        self.system_info_text.pack(fill='both', expand=True, padx=15, pady=(0, 15))
        
        self.refresh_system_info()
    
    def create_optimization_tab(self):
        """สร้างแท็บเพิ่มประสิทธิภาพ"""
        opt_frame = ttk.Frame(self.notebook)
        self.notebook.add(opt_frame, text="⚡ เพิ่มประสิทธิภาพ")
        
        # Quick optimization
        quick_frame = tk.LabelFrame(
            opt_frame,
            text="การเพิ่มประสิทธิภาพด่วน",
            font=('Arial', 11, 'bold'),
            bg='white'
        )
        quick_frame.pack(fill='x', padx=15, pady=10)
        
        quick_buttons = [
            ("🚀 เพิ่มประสิทธิภาพทั้งหมด", self.optimize_all, '#e74c3c'),
            ("💾 เคลียร์หน่วยความจำ", self.clear_memory, '#3498db'),
            ("🔄 รีสตาร์ท Explorer", self.restart_explorer, '#f39c12'),
            ("🧹 ทำความสะอาดด่วน", self.quick_clean, '#27ae60')
        ]
        
        for i, (text, command, color) in enumerate(quick_buttons):
            btn = tk.Button(
                quick_frame,
                text=text,
                command=command,
                bg=color,
                fg='white',
                font=('Arial', 10, 'bold'),
                height=2,
                cursor='hand2',
                relief='flat'
            )
            btn.grid(row=i//2, column=i%2, padx=10, pady=10, sticky='ew')
        
        quick_frame.grid_columnconfigure(0, weight=1)
        quick_frame.grid_columnconfigure(1, weight=1)
        
        # Performance monitor
        monitor_frame = tk.LabelFrame(
            opt_frame,
            text="การติดตามประสิทธิภาพ",
            font=('Arial', 11, 'bold'),
            bg='white'
        )
        monitor_frame.pack(fill='both', expand=True, padx=15, pady=10)
        
        self.performance_text = scrolledtext.ScrolledText(
            monitor_frame,
            font=('Consolas', 9),
            bg='#fafafa',
            height=15
        )
        self.performance_text.pack(fill='both', expand=True, padx=10, pady=10)
        
        self.update_performance_monitor()
    
    def create_settings_tab(self):
        """สร้างแท็บการตั้งค่า"""
        settings_frame = ttk.Frame(self.notebook)
        self.notebook.add(settings_frame, text="⚙️ การตั้งค่า")
        
        # การตั้งค่าทั่วไป
        general_frame = tk.LabelFrame(
            settings_frame,
            text="การตั้งค่าทั่วไป",
            font=('Arial', 11, 'bold'),
            bg='white'
        )
        general_frame.pack(fill='x', padx=15, pady=10)
        
        # การสำรองข้อมูล
        self.backup_enabled = tk.BooleanVar(value=True)
        backup_cb = tk.Checkbutton(
            general_frame,
            text="💾 สร้างไฟล์สำรองก่อนลบ (แนะนำ)",
            variable=self.backup_enabled,
            font=('Arial', 10),
            bg='white'
        )
        backup_cb.pack(anchor='w', padx=15, pady=10)
        
        # ลบไฟล์เก่ากว่า
        days_frame = tk.Frame(general_frame, bg='white')
        days_frame.pack(anchor='w', padx=15, pady=5)
        
        tk.Label(
            days_frame,
            text="📅 ลบไฟล์ที่เก่ากว่า:",
            font=('Arial', 10),
            bg='white'
        ).pack(side='left')
        
        self.days_var = tk.IntVar(value=30)
        days_spinbox = tk.Spinbox(
            days_frame,
            from_=1,
            to=365,
            width=10,
            textvariable=self.days_var,
            font=('Arial', 10)
        )
        days_spinbox.pack(side='left', padx=(10, 5))
        
        tk.Label(
            days_frame,
            text="วัน",
            font=('Arial', 10),
            bg='white'
        ).pack(side='left')
        
        # ความปลอดภัย
        security_frame = tk.LabelFrame(
            settings_frame,
            text="การตั้งค่าความปลอดภัย",
            font=('Arial', 11, 'bold'),
            bg='white'
        )
        security_frame.pack(fill='x', padx=15, pady=10)
        
        self.confirm_delete = tk.BooleanVar(value=True)
        confirm_cb = tk.Checkbutton(
            security_frame,
            text="⚠️ ยืนยันก่อนลบไฟล์",
            variable=self.confirm_delete,
            font=('Arial', 10),
            bg='white'
        )
        confirm_cb.pack(anchor='w', padx=15, pady=5)
        
        self.safe_mode = tk.BooleanVar(value=True)
        safe_cb = tk.Checkbutton(
            security_frame,
            text="🛡️ โหมดปลอดภัย (ไม่ลบไฟล์ระบบ)",
            variable=self.safe_mode,
            font=('Arial', 10),
            bg='white'
        )
        safe_cb.pack(anchor='w', padx=15, pady=5)
        
        # ปุ่มบันทึกและรีเซ็ต
        button_frame = tk.Frame(settings_frame, bg='#f0f2f5')
        button_frame.pack(fill='x', padx=15, pady=15)
        
        save_btn = tk.Button(
            button_frame,
            text="💾 บันทึกการตั้งค่า",
            command=self.save_settings,
            bg='#27ae60',
            fg='white',
            font=('Arial', 10, 'bold'),
            cursor='hand2',
            relief='flat'
        )
        save_btn.pack(side='left', padx=(0, 10))
        
        reset_btn = tk.Button(
            button_frame,
            text="🔄 รีเซ็ตเป็นค่าเริ่มต้น",
            command=self.reset_settings,
            bg='#e74c3c',
            fg='white',
            font=('Arial', 10, 'bold'),
            cursor='hand2',
            relief='flat'
        )
        reset_btn.pack(side='left')
        
        # แสดงที่อยู่ไฟล์การตั้งค่า
        settings_path = os.path.join(os.path.expanduser('~'), 'computer_cleaner_settings.json')
        path_label = tk.Label(
            settings_frame,
            text=f"📁 ไฟล์การตั้งค่า: {settings_path}",
            font=('Arial', 8),
            fg='#7f8c8d',
            bg='#f0f2f5'
        )
        path_label.pack(anchor='w', padx=15)
    
    def create_about_tab(self):
        """สร้างแท็บเกี่ยวกับ"""
        about_frame = ttk.Frame(self.notebook)
        self.notebook.add(about_frame, text="ℹ️ เกี่ยวกับ")
        
        # ข้อมูลแอป
        info_text = """🧹 Computer Cleaner Tool
เครื่องมือทำความสะอาดคอมพิวเตอร์ที่ทำให้คอมเร็วเหมือนเครื่องใหม่!

📋 ฟีเจอร์หลัก:
• ทำความสะอาดไฟล์ชั่วคราวและแคช
• เพิ่มประสิทธิภาพระบบ
• แสดงข้อมูลระบบแบบเรียลไทม์
• สำรองข้อมูลก่อนลบ
• รายงานผลการทำงาน

👨‍💻 ผู้พัฒนา: Max Tantiwongkosrik
📅 วันที่: 2025-10-01
🔖 เวอร์ชัน: 1.0.0
🛠️ เทคโนโลยี: Python, tkinter, psutil

🌟 GitHub: https://github.com/tantiwongkosrik-max/computer-cleaner-tool

📄 สัญญาอนุญาต: MIT License
ใช้งานได้อย่างอิสระ

⚠️ ข้อแนะนำ:
• สำรองข้อมูลสำคัญก่อนใช้งาน
• ไม่แนะนำให้ปิดการสำรองข้อมูล
• อ่านรายการไฟล์ที่จะลบอย่างละเอียด

🙏 ขอบคุณที่ใช้ Computer Cleaner Tool!
หากพบปัญหาหรือต้องการฟีเจอร์เพิ่มเติม
สามารถแจ้งได้ที่ GitHub Issues
"""
        
        about_text = tk.Text(
            about_frame,
            font=('Arial', 11),
            bg='#fafafa',
            wrap=tk.WORD,
            state='normal'
        )
        about_text.pack(fill='both', expand=True, padx=15, pady=15)
        about_text.insert(tk.END, info_text)
        about_text.config(state='disabled')
        
        # ปุ่มลิงก์
        link_frame = tk.Frame(about_frame, bg='#f0f2f5')
        link_frame.pack(fill='x', padx=15, pady=(0, 15))
        
        github_btn = tk.Button(
            link_frame,
            text="🌟 เปิด GitHub Repository",
            command=lambda: webbrowser.open('https://github.com/tantiwongkosrik-max/computer-cleaner-tool'),
            bg='#2c3e50',
            fg='white',
            font=('Arial', 10, 'bold'),
            cursor='hand2',
            relief='flat'
        )
        github_btn.pack(side='left', padx=(0, 10))
        
        license_btn = tk.Button(
            link_frame,
            text="📄 อ่านสัญญาอนุญาต",
            command=self.show_license,
            bg='#7f8c8d',
            fg='white',
            font=('Arial', 10, 'bold'),
            cursor='hand2',
            relief='flat'
        )
        license_btn.pack(side='left')
    
    def create_status_bar(self):
        """สร้างแถบสถานะ"""
        self.status_bar = tk.Frame(self.root, relief='sunken', bd=1, bg='#ecf0f1')
        self.status_bar.pack(side='bottom', fill='x')
        
        self.status_label = tk.Label(
            self.status_bar,
            text="พร้อมใช้งาน | ยินดีต้อนรับสู่ Computer Cleaner Tool! 🎉",
            anchor='w',
            bg='#ecf0f1',
            fg='#2c3e50',
            font=('Arial', 9)
        )
        self.status_label.pack(side='left', padx=10, pady=2)
        
        # แสดงเวลา
        self.time_status = tk.Label(
            self.status_bar,
            text="",
            anchor='e',
            bg='#ecf0f1',
            fg='#7f8c8d',
            font=('Arial', 9)
        )
        self.time_status.pack(side='right', padx=10, pady=2)
        
        # แสดงพื้นที่ดิสก์
        self.disk_label = tk.Label(
            self.status_bar,
            text="",
            anchor='e',
            bg='#ecf0f1',
            fg='#7f8c8d',
            font=('Arial', 9)
        )
        self.disk_label.pack(side='right', padx=10, pady=2)
        
        self.update_disk_info()
        self.update_time()
    
    def update_status(self, message):
        """อัปเดตสถานะ"""
        self.status_label.config(text=message)
        self.root.update_idletasks()
    
    def update_time(self):
        """อัปเดตเวลา"""
        current_time = datetime.now().strftime("%H:%M:%S | %d/%m/%Y")
        self.time_status.config(text=current_time)
        self.root.after(1000, self.update_time)
    
    def update_disk_info(self):
        """อัปเดตข้อมูลพื้นที่ดิสก์"""
        try:
            if platform.system() == "Windows":
                drive = "C:\\"
            else:
                drive = "/"
            
            usage = shutil.disk_usage(drive)
            total = usage.total / (1024**3)  # GB
            used = usage.used / (1024**3)    # GB
            free = usage.free / (1024**3)    # GB
            
            self.disk_label.config(
                text=f"💿 ดิสก์: {used:.1f}GB/{total:.1f}GB (เหลือ {free:.1f}GB)"
            )
        except Exception:
            self.disk_label.config(text="💿 ไม่สามารถอ่านข้อมูลดิสก์ได้")
    
    # Scanning methods
    def start_scan(self):
        """เริ่มสแกนหาไฟล์ขยะ"""
        if self.is_scanning or self.is_cleaning:
            return
        
        self.is_scanning = True
        self.result_text.delete(1.0, tk.END)
        self.update_status("🔍 กำลังสแกนหาไฟล์ขยะ...")
        self.scan_btn.config(state='disabled', text="⏳ กำลังสแกน...")
        self.progress_var.set(0)
        
        # รันในเธรดแยก
        self.scan_start_time = time.time()
        thread = threading.Thread(target=self.scan_files, daemon=True)
        thread.start()
    
    def scan_files(self):
        """สแกนหาไฟล์ที่จะลบ"""
        try:
            self.scanned_files = []
            self.total_scan_size = 0
            scan_results = {}
            
            self.log_message("🔍 เริ่มสแกนไฟล์ขยะ...")
            self.log_message("=" * 60)
            
            scan_tasks = []
            if self.clean_options["temp_files"].get():
                scan_tasks.append(("temp_files", "📁 ไฟล์ชั่วคราว", self.scan_temp_files))
            if self.clean_options["browser_cache"].get():
                scan_tasks.append(("browser_cache", "🌐 แคชเบราว์เซอร์", self.scan_browser_cache))
            if self.clean_options["recycle_bin"].get():
                scan_tasks.append(("recycle_bin", "🗑️ ถังขยะ", self.scan_recycle_bin))
            if self.clean_options["system_cache"].get():
                scan_tasks.append(("system_cache", "💾 แคชระบบ", self.scan_system_cache))
            if self.clean_options["log_files"].get():
                scan_tasks.append(("log_files", "📄 ไฟล์ Log", self.scan_log_files))
            if self.clean_options["old_downloads"].get():
                scan_tasks.append(("old_downloads", "📁 ไฟล์ดาวน์โหลดเก่า", self.scan_old_downloads))
            if self.clean_options["duplicate_files"].get():
                scan_tasks.append(("duplicate_files", "👥 ไฟล์ซ้ำ", self.scan_duplicate_files))
            if self.clean_options["empty_folders"].get():
                scan_tasks.append(("empty_folders", "📂 โฟลเดอร์ว่าง", self.scan_empty_folders))
            
            total_tasks = len(scan_tasks)
            
            for i, (key, name, scan_func) in enumerate(scan_tasks):
                self.log_message(f"\n{name}...")
                try:
                    files, size = scan_func()
                    scan_results[key] = {'files': files, 'size': size}
                    self.scanned_files.extend(files)
                    self.total_scan_size += size
                    
                    self.log_message(f"   ✅ พบ {len(files):,} รายการ ({self.format_size(size)})")
                except Exception as e:
                    self.log_message(f"   ❌ เกิดข้อผิดพลาด: {str(e)}")
                    scan_results[key] = {'files': [], 'size': 0}
                
                # อัปเดต progress
                progress = (i + 1) / total_tasks * 100
                self.progress_var.set(progress)
                self.root.update_idletasks()
            
            # สรุปผลการสแกน
            scan_time = time.time() - self.scan_start_time
            self.log_message("\n" + "=" * 60)
            self.log_message("📊 สรุปผลการสแกน:")
            self.log_message(f"   🗂️ รวมไฟล์ทั้งหมด: {len(self.scanned_files):,} รายการ")
            self.log_message(f"   📏 ขนาดรวม: {self.format_size(self.total_scan_size)}")
            self.log_message(f"   ⏱️ เวลาที่ใช้: {scan_time:.2f} วินาที")
            self.log_message(f"   🚀 พื้นที่ที่จะได้คืน: {self.format_size(self.total_scan_size)}")
            
            # เปิดใช้งานปุ่มทำความสะอาด
            if self.scanned_files:
                self.clean_btn.config(state='normal')
                self.stats_label.config(
                    text=f"📊 พบ {len(self.scanned_files):,} รายการ | {self.format_size(self.total_scan_size)}"
                )
                self.update_status(f"✅ สแกนเสร็จสิ้น - พบ {len(self.scanned_files):,} รายการที่สามารถลบได้")
            else:
                self.log_message("\n🎉 ไม่พบไฟล์ขยะ! คอมของคุณสะอาดแล้ว")
                self.stats_label.config(text="🎉 คอมสะอาดแล้ว!")
                self.update_status("🎉 ไม่พบไฟล์ขยะ - คอมของคุณสะอาดแล้ว!")
            
        except Exception as e:
            self.log_message(f"\n❌ เกิดข้อผิดพลาดในการสแกน: {str(e)}")
            self.update_status("❌ เกิดข้อผิดพลาดในการสแกน")
        finally:
            self.is_scanning = False
            self.scan_btn.config(state='normal', text="🔍 สแกนหาไฟล์ขยะ")
            self.progress_var.set(0)
            
            scan_time = time.time() - self.scan_start_time
            self.time_label.config(text=f"⏱️ {scan_time:.2f}s")
    
    # Individual scan methods
    def scan_temp_files(self):
        """สแกนไฟล์ชั่วคราว"""
        temp_files = []
        total_size = 0
        
        temp_dirs = []
        
        if platform.system() == "Windows":
            temp_dirs = [
                os.environ.get('TEMP', ''),
                os.environ.get('TMP', ''),
                os.path.join(os.environ.get('USERPROFILE', ''), 'AppData', 'Local', 'Temp'),
                'C:\\Windows\\Temp',
                'C:\\Windows\\Prefetch'
            ]
        else:
            temp_dirs = ['/tmp', '/var/tmp', os.path.expanduser('~/.cache')]
        
        for temp_dir in temp_dirs:
            if temp_dir and os.path.exists(temp_dir):
                try:
                    for root, dirs, files in os.walk(temp_dir):
                        for file in files:
                            file_path = os.path.join(root, file)
                            try:
                                if os.path.exists(file_path):
                                    file_size = os.path.getsize(file_path)
                                    # ตรวจสอบอายุไฟล์
                                    file_age = datetime.now().timestamp() - os.path.getmtime(file_path)
                                    if file_age > 3600:  # เก่ากว่า 1 ชั่วโมง
                                        temp_files.append(file_path)
                                        total_size += file_size
                            except (OSError, IOError):
                                continue
                except (OSError, IOError):
                    continue
        
        return temp_files, total_size
    
    def scan_browser_cache(self):
        """สแกนแคชเบราว์เซอร์"""
        cache_files = []
        total_size = 0
        
        if platform.system() == "Windows":
            user_profile = os.environ.get('USERPROFILE', '')
            cache_dirs = [
                os.path.join(user_profile, 'AppData', 'Local', 'Google', 'Chrome', 'User Data', 'Default', 'Cache'),
                os.path.join(user_profile, 'AppData', 'Local', 'Microsoft', 'Edge', 'User Data', 'Default', 'Cache'),
                os.path.join(user_profile, 'AppData', 'Local', 'Mozilla', 'Firefox', 'Profiles'),
            ]
        else:
            home = os.path.expanduser('~')
            cache_dirs = [
                os.path.join(home, '.cache', 'google-chrome'),
                os.path.join(home, '.cache', 'mozilla', 'firefox'),
                os.path.join(home, '.cache', 'chromium'),
            ]
        
        for cache_dir in cache_dirs:
            if os.path.exists(cache_dir):
                try:
                    for root, dirs, files in os.walk(cache_dir):
                        for file in files:
                            file_path = os.path.join(root, file)
                            try:
                                if os.path.exists(file_path) and 'cache' in file_path.lower():
                                    file_size = os.path.getsize(file_path)
                                    cache_files.append(file_path)
                                    total_size += file_size
                            except (OSError, IOError):
                                continue
                except (OSError, IOError):
                    continue
        
        return cache_files, total_size
    
    def scan_recycle_bin(self):
        """สแกนถังขยะ"""
        recycle_files = []
        total_size = 0
        
        if platform.system() == "Windows":
            # Windows Recycle Bin
            drives = ['C:\\', 'D:\\', 'E:\\', 'F:\\']
            for drive in drives:
                if os.path.exists(drive):
                    recycle_dir = os.path.join(drive, '$Recycle.Bin')
                    if os.path.exists(recycle_dir):
                        try:
                            for root, dirs, files in os.walk(recycle_dir):
                                for file in files:
                                    file_path = os.path.join(root, file)
                                    try:
                                        if os.path.exists(file_path):
                                            file_size = os.path.getsize(file_path)
                                            recycle_files.append(file_path)
                                            total_size += file_size
                                    except (OSError, IOError):
                                        continue
                        except (OSError, IOError):
                            continue
        else:
            # Linux Trash
            trash_dir = os.path.expanduser('~/.local/share/Trash/files')
            if os.path.exists(trash_dir):
                try:
                    for root, dirs, files in os.walk(trash_dir):
                        for file in files:
                            file_path = os.path.join(root, file)
                            try:
                                if os.path.exists(file_path):
                                    file_size = os.path.getsize(file_path)
                                    recycle_files.append(file_path)
                                    total_size += file_size
                            except (OSError, IOError):
                                continue
                except (OSError, IOError):
                    pass
        
        return recycle_files, total_size
    
    def scan_system_cache(self):
        """สแกนแคชระบบ"""
        cache_files = []
        total_size = 0
        
        if platform.system() == "Windows":
            cache_dirs = [
                'C:\\Windows\\SoftwareDistribution\\Download',
                'C:\\Windows\\System32\\config\\systemprofile\\AppData\\Local\\Microsoft\\Windows\\INetCache',
            ]
        else:
            cache_dirs = [
                '/var/cache',
                '/var/log',
                os.path.expanduser('~/.cache'),
            ]
        
        for cache_dir in cache_dirs:
            if os.path.exists(cache_dir):
                try:
                    for root, dirs, files in os.walk(cache_dir):
                        for file in files:
                            file_path = os.path.join(root, file)
                            try:
                                if os.path.exists(file_path):
                                    # ตรวจสอบอายุไฟล์
                                    file_age = datetime.now().timestamp() - os.path.getmtime(file_path)
                                    if file_age > (self.days_var.get() * 24 * 3600):  # เก่ากว่าที่กำหนด
                                        file_size = os.path.getsize(file_path)
                                        cache_files.append(file_path)
                                        total_size += file_size
                            except (OSError, IOError):
                                continue
                except (OSError, IOError):
                    continue
        
        return cache_files, total_size
    
    def scan_log_files(self):
        """สแกนไฟล์ Log"""
        log_files = []
        total_size = 0
        
        if platform.system() == "Windows":
            log_dirs = [
                'C:\\Windows\\Logs',
                'C:\\ProgramData\\Logs',
                os.path.join(os.environ.get('USERPROFILE', ''), 'AppData', 'Local', 'Logs'),
            ]
        else:
            log_dirs = ['/var/log', '/var/log/syslog*', '/tmp/*.log']
        
        for log_dir in log_dirs:
            if os.path.exists(log_dir):
                try:
                    for root, dirs, files in os.walk(log_dir):
                        for file in files:
                            if file.lower().endswith(('.log', '.txt')):
                                file_path = os.path.join(root, file)
                                try:
                                    if os.path.exists(file_path):
                                        file_size = os.path.getsize(file_path)
                                        if file_size > 1024:  # ไฟล์ใหญ่กว่า 1KB
                                            log_files.append(file_path)
                                            total_size += file_size
                                except (OSError, IOError):
                                    continue
                except (OSError, IOError):
                    continue
        
        return log_files, total_size
    
    def scan_old_downloads(self):
        """สแกนไฟล์ดาวน์โหลดเก่า"""
        old_files = []
        total_size = 0
        
        downloads_dir = os.path.join(os.path.expanduser('~'), 'Downloads')
        
        if os.path.exists(downloads_dir):
            try:
                cutoff_date = datetime.now() - timedelta(days=self.days_var.get())
                
                for root, dirs, files in os.walk(downloads_dir):
                    for file in files:
                        file_path = os.path.join(root, file)
                        try:
                            if os.path.exists(file_path):
                                file_mtime = datetime.fromtimestamp(os.path.getmtime(file_path))
                                if file_mtime < cutoff_date:
                                    file_size = os.path.getsize(file_path)
                                    old_files.append(file_path)
                                    total_size += file_size
                        except (OSError, IOError):
                            continue
            except (OSError, IOError):
                pass
        
        return old_files, total_size
    
    def scan_duplicate_files(self):
        """สแกนไฟล์ซ้ำ"""
        duplicate_files = []
        total_size = 0
        
        # สแกนในโฟลเดอร์สำคัญ
        scan_dirs = [
            os.path.join(os.path.expanduser('~'), 'Documents'),
            os.path.join(os.path.expanduser('~'), 'Downloads'),
            os.path.join(os.path.expanduser('~'), 'Pictures'),
        ]
        
        file_hashes = {}
        
        for scan_dir in scan_dirs:
            if os.path.exists(scan_dir):
                try:
                    for root, dirs, files in os.walk(scan_dir):
                        for file in files:
                            file_path = os.path.join(root, file)
                            try:
                                if os.path.exists(file_path) and os.path.getsize(file_path) > 1024:  # ไฟล์ > 1KB
                                    file_hash = self.calculate_file_hash(file_path)
                                    if file_hash:
                                        if file_hash in file_hashes:
                                            # ไฟล์ซ้ำ
                                            file_size = os.path.getsize(file_path)
                                            duplicate_files.append(file_path)
                                            total_size += file_size
                                        else:
                                            file_hashes[file_hash] = file_path
                            except (OSError, IOError):
                                continue
                except (OSError, IOError):
                    continue
        
        return duplicate_files, total_size
    
    def scan_empty_folders(self):
        """สแกนโฟลเดอร์ว่าง"""
        empty_folders = []
        total_size = 0
        
        # สแกนในโฟลเดอร์สำคัญ
        scan_dirs = [
            os.path.join(os.path.expanduser('~'), 'Documents'),
            os.path.join(os.path.expanduser('~'), 'Downloads'),
            os.path.join(os.path.expanduser('~'), 'Pictures'),
        ]
        
        for scan_dir in scan_dirs:
            if os.path.exists(scan_dir):
                try:
                    for root, dirs, files in os.walk(scan_dir, topdown=False):
                        for dir_name in dirs:
                            dir_path = os.path.join(root, dir_name)
                            try:
                                if os.path.exists(dir_path) and not os.listdir(dir_path):
                                    empty_folders.append(dir_path)
                                    # โฟลเดอร์ว่างไม่มีขนาด
                            except (OSError, IOError):
                                continue
                except (OSError, IOError):
                    continue
        
        return empty_folders, total_size
    
    def calculate_file_hash(self, file_path):
        """คำนวณ hash ของไฟล์"""
        try:
            hash_md5 = hashlib.md5()
            with open(file_path, "rb") as f:
                # อ่านเฉพาะส่วนแรกของไฟล์เพื่อความเร็ว
                chunk = f.read(8192)
                if chunk:
                    hash_md5.update(chunk)
            return hash_md5.hexdigest()
        except:
            return None
    
    # Cleaning methods
    def start_cleaning(self):
        """เริ่มทำความสะอาด"""
        if self.is_cleaning or self.is_scanning:
            return
        
        if not hasattr(self, 'scanned_files') or not self.scanned_files:
            messagebox.showwarning("คำเตือน", "กรุณาสแกนไฟล์ก่อนทำความสะอาด!")
            return
        
        # ยืนยันการลบ
        if self.confirm_delete.get():
            result = messagebox.askyesno(
                "ยืนยันการทำความสะอาด",
                f"คุณต้องการลบ {len(self.scanned_files):,} รายการหรือไม่?\n\n"
                f"📏 ขนาดรวม: {self.format_size(self.total_scan_size)}\n"
                f"💾 การสำรองข้อมูล: {'เปิด' if self.backup_enabled.get() else 'ปิด'}\n\n"
                "⚠️ การกระทำนี้ไม่สามารถยกเลิกได้หากไม่มีการสำรอง!"
            )
            
            if not result:
                return
        
        self.is_cleaning = True
        self.clean_btn.config(state='disabled', text="⏳ กำลังทำความสะอาด...")
        self.scan_btn.config(state='disabled')
        self.cleaned_files = 0
        self.freed_space = 0
        
        self.update_status("🧹 กำลังทำความสะอาด...")
        
        # รันในเธรดแยก
        self.clean_start_time = time.time()
        thread = threading.Thread(target=self.clean_files, daemon=True)
        thread.start()
    
    def clean_files(self):
        """ทำความสะอาดไฟล์"""
        try:
            total_files = len(self.scanned_files)
            
            self.log_message("\n" + "=" * 60)
            self.log_message("🧹 เริ่มทำความสะอาด...")
            self.log_message("=" * 60)
            
            # สร้างโฟลเดอร์สำรองถ้าเปิดใช้งาน
            backup_dir = None
            if self.backup_enabled.get():
                backup_dir = os.path.join(os.path.expanduser('~'), 'ComputerCleaner_Backup', 
                                        datetime.now().strftime("%Y%m%d_%H%M%S"))
                try:
                    os.makedirs(backup_dir, exist_ok=True)
                    self.log_message(f"💾 สร้างโฟลเดอร์สำรอง: {backup_dir}")
                except Exception as e:
                    self.log_message(f"⚠️ ไม่สามารถสร้างโฟลเดอร์สำรองได้: {str(e)}")
                    backup_dir = None
            
            # ลบไฟล์ทีละไฟล์
            failed_files = []
            
            for i, file_path in enumerate(self.scanned_files):
                try:
                    if not os.path.exists(file_path):
                        continue
                    
                    # คำนวณขนาดไฟล์ก่อนลบ
                    file_size = 0
                    if os.path.isfile(file_path):
                        file_size = os.path.getsize(file_path)
                    elif os.path.isdir(file_path):
                        file_size = self.get_folder_size(file_path)
                    
                    # สำรองไฟล์ถ้าเปิดใช้งาน
                    if backup_dir and file_size < 100 * 1024 * 1024:  # สำรองเฉพาะไฟล์ < 100MB
                        try:
                            self.backup_file(file_path, backup_dir)
                        except Exception as e:
                            self.log_message(f"⚠️ ไม่สามารถสำรองไฟล์ {os.path.basename(file_path)}: {str(e)}")
                    
                    # ลบไฟล์
                    if os.path.isfile(file_path):
                        os.remove(file_path)
                    elif os.path.isdir(file_path):
                        shutil.rmtree(file_path, ignore_errors=True)
                    
                    self.cleaned_files += 1
                    self.freed_space += file_size
                    
                    # อัปเดต progress
                    progress = (i + 1) / total_files * 100
                    self.progress_var.set(progress)
                    
                    # แสดงความคืบหน้า
                    if i % 50 == 0 or i == total_files - 1:
                        self.log_message(f"🗑️ ลบแล้ว {self.cleaned_files:,}/{total_files:,} รายการ...")
                        self.root.update_idletasks()
                
                except Exception as e:
                    failed_files.append((file_path, str(e)))
                    continue
            
            # สรุปผล
            clean_time = time.time() - self.clean_start_time
            self.log_message("\n" + "=" * 60)
            self.log_message("✅ ทำความสะอาดเสร็จสิ้น!")
            self.log_message("=" * 60)
            self.log_message(f"🗑️ ลบไฟล์สำเร็จ: {self.cleaned_files:,} รายการ")
            self.log_message(f"💾 พื้นที่ที่ได้คืน: {self.format_size(self.freed_space)}")
            self.log_message(f"⏱️ เวลาที่ใช้: {clean_time:.2f} วินาที")
            
            if failed_files:
                self.log_message(f"⚠️ ไฟล์ที่ลบไม่ได้: {len(failed_files)} รายการ")
                for file_path, error in failed_files[:5]:  # แสดงเฉพาะ 5 ไฟล์แรก
                    self.log_message(f"   • {os.path.basename(file_path)}: {error}")
                if len(failed_files) > 5:
                    self.log_message(f"   • และอีก {len(failed_files) - 5} รายการ...")
            
            if backup_dir and os.path.exists(backup_dir):
                self.log_message(f"💾 ไฟล์สำรอง: {backup_dir}")
            
            self.log_message("\n🚀 คอมพิวเตอร์ของคุณเร็วขึ้นแล้ว!")
            self.log_message("💡 แนะนำ: รีสตาร์ทคอมเพื่อประสิทธิภาพที่ดีที่สุด")
            
            # อัปเดตสถิติ
            self.stats_label.config(
                text=f"✅ ลบแล้ว {self.cleaned_files:,} รายการ | คืน {self.format_size(self.freed_space)}"
            )
            
            # อัปเดตข้อมูลดิสก์
            self.update_disk_info()
            
            self.update_status(f"✅ ทำความสะอาดเสร็จสิ้น - ลบ {self.cleaned_files:,} รายการ")
            
            # แสดงข้อความแจ้งเตือน
            messagebox.showinfo(
                "ทำความสะอาดเสร็จสิ้น! 🎉",
                f"ทำความสะอาดเสร็จสิ้น!\n\n"
                f"🗑️ ลบไฟล์: {self.cleaned_files:,} รายการ\n"
                f"💾 พื้นที่ที่ได้คืน: {self.format_size(self.freed_space)}\n"
                f"⏱️ เวลาที่ใช้: {clean_time:.2f} วินาที\n\n"
                f"🚀 คอมพิวเตอร์ของคุณเร็วขึ้นแล้ว!\n"
                f"💡 แนะนำให้รีสตาร์ทคอมเพื่อประสิทธิภาพที่ดีที่สุด"
            )
            
        except Exception as e:
            self.log_message(f"\n❌ เกิดข้อผิดพลาดในการทำความสะอาด: {str(e)}")
            self.update_status("❌ เกิดข้อผิดพลาดในการทำความสะอาด")
        finally:
            self.is_cleaning = False
            self.clean_btn.config(state='normal', text="🧹 เริ่มทำความสะอาด")
            self.scan_btn.config(state='normal')
            self.progress_var.set(0)
            
            clean_time = time.time() - self.clean_start_time
            self.time_label.config(text=f"⏱️ {clean_time:.2f}s")
    
    # Utility methods
    def backup_file(self, file_path, backup_dir):
        """สำรองไฟล์ก่อนลบ"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_name = f"{os.path.basename(file_path)}_{timestamp}.backup"
            backup_path = os.path.join(backup_dir, backup_name)
            
            if os.path.isfile(file_path):
                shutil.copy2(file_path, backup_path)
            else