#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🔧 Computer Cleaner Tool - ตัวติดตั้ง
"""

import subprocess
import sys
import os
import platform

def install_requirements():
    """ติดตั้งไลบรารีที่จำเป็น"""
    try:
        print("🔧 กำลังติดตั้งไลบรารีที่จำเป็น...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "psutil"])
        print("✅ ติดตั้ง psutil เสร็จสิ้น!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ ไม่สามารถติดตั้งไลบรารีได้: {e}")
        return False

def create_desktop_shortcut():
    """สร้างทางลัดบนเดสก์ทอป (Windows)"""
    if platform.system() != "Windows":
        return
    
    try:
        import winshell
        from win32com.client import Dispatch
        
        desktop = winshell.desktop()
        path = os.path.join(desktop, "Computer Cleaner Tool.lnk")
        target = os.path.join(os.getcwd(), "main.py")
        
        shell = Dispatch('WScript.Shell')
        shortcut = shell.CreateShortCut(path)
        shortcut.Targetpath = sys.executable
        shortcut.Arguments = f'"{target}"'
        shortcut.WorkingDirectory = os.getcwd()
        shortcut.IconLocation = sys.executable
        shortcut.save()
        
        print("✅ สร้างทางลัดบนเดสก์ทอปแล้ว!")
    except Exception as e:
        print(f"⚠️ ไม่สามารถสร้างทางลัดได้: {str(e)}")

def check_python_version():
    """ตรวจสอบเวอร์ชัน Python"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print("❌ ต้องการ Python 3.7 หรือใหม่กว่า!")
        print(f"เวอร์ชันปัจจุบัน: Python {version.major}.{version.minor}.{version.micro}")
        return False
    return True

def main():
    print("🧹 Computer Cleaner Tool - ตัวติดตั้ง")
    print("=" * 50)
    
    # ตรวจสอบเวอร์ชัน Python
    if not check_python_version():
        input("กด Enter เพื่อออก...")
        return
    
    # ติดตั้ง requirements
    if install_requirements():
        print("\n🎉 ติดตั้งเสร็จสิ้น!")
        
        # สร้างทางลัดสำหรับ Windows
        if platform.system() == "Windows":
            create_desktop_shortcut()
        
        print("\n🚀 เริ่มใช้งาน Computer Cleaner Tool...")
        
        # รันโปรแกรม
        try:
            import main
            app = main.ComputerCleaner()
            app.run()
        except FileNotFoundError:
            print("❌ ไม่พบไฟล์ main.py")
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาด: {e}")
    else:
        print("❌ การติดตั้งล้มเหลว")
    
    input("\nกด Enter เพื่อออก...")

if __name__ == "__main__":
    main()