#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🛠️ Computer Cleaner Tool - ฟังก์ชันช่วยเหลือ
"""

import os
import hashlib
import platform
import subprocess
import winreg
from pathlib import Path
import psutil

class SystemUtils:
    """ยูทิลิตี้สำหรับระบบ"""
    
    @staticmethod
    def get_system_info():
        """ดึงข้อมูลระบบ"""
        return {
            'system': platform.system(),
            'version': platform.version(),
            'release': platform.release(),
            'architecture': platform.architecture()[0],
            'machine': platform.machine(),
            'node': platform.node(),
            'processor': platform.processor()
        }
    
    @staticmethod
    def is_admin():
        """ตรวจสอบว่ามีสิทธิ์ admin หรือไม่"""
        try:
            if platform.system() == "Windows":
                import ctypes
                return ctypes.windll.shell32.IsUserAnAdmin()
            else:
                return os.geteuid() == 0
        except:
            return False
    
    @staticmethod
    def get_startup_programs():
        """ดึงรายการโปรแกรมที่เริ่มต้นอัตโนมัติ (Windows)"""
        startup_programs = []
        
        if platform.system() != "Windows":
            return startup_programs
        
        # Registry paths for startup programs
        paths = [
            (winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run"),
            (winreg.HKEY_LOCAL_MACHINE, r"Software\Microsoft\Windows\CurrentVersion\Run"),
            (winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\RunOnce"),
            (winreg.HKEY_LOCAL_MACHINE, r"Software\Microsoft\Windows\CurrentVersion\RunOnce"),
        ]
        
        for hive, path in paths:
            try:
                key = winreg.OpenKey(hive, path)
                i = 0
                while True:
                    try:
                        name, value, _ = winreg.EnumValue(key, i)
                        startup_programs.append({
                            'name': name,
                            'path': value,
                            'location': 'Registry',
                            'hive': 'HKCU' if hive == winreg.HKEY_CURRENT_USER else 'HKLM'
                        })
                        i += 1
                    except WindowsError:
                        break
                winreg.CloseKey(key)
            except FileNotFoundError:
                pass
            except Exception:
                pass
        
        return startup_programs
    
    @staticmethod
    def restart_explorer():
        """รีสตาร์ท Windows Explorer"""
        if platform.system() != "Windows":
            return False
        
        try:
            # ปิด Explorer
            subprocess.run(['taskkill', '/f', '/im', 'explorer.exe'], check=True)
            # เปิด Explorer ใหม่
            subprocess.Popen(['explorer.exe'])
            return True
        except:
            return False
    
    @staticmethod
    def clear_memory():
        """เคลียร์หน่วยความจำ"""
        try:
            if platform.system() == "Windows":
                # Windows memory cleanup
                subprocess.run(['sfc', '/scannow'], capture_output=True)
            else:
                # Linux memory cleanup
                os.system('sync && echo 3 > /proc/sys/vm/drop_caches')
            return True
        except:
            return False

class FileUtils:
    """ยูทิลิตี้สำหรับไฟล์"""
    
    @staticmethod
    def calculate_md5(file_path, chunk_size=8192):
        """คำนวณ MD5 hash ของไฟล์"""
        hash_md5 = hashlib.md5()
        try:
            with open(file_path, "rb") as f:
                while chunk := f.read(chunk_size):
                    hash_md5.update(chunk)
            return hash_md5.hexdigest()
        except:
            return None
    
    @staticmethod
    def find_duplicate_files(directory, min_size=1024):
        """ค้นหาไฟล์ซ้ำในไดเรกทอรี"""
        hashes = {}
        duplicates = []
        
        for root, _, files in os.walk(directory):
            for file in files:
                file_path = os.path.join(root, file)
                try:
                    if os.path.getsize(file_path) >= min_size:
                        file_hash = FileUtils.calculate_md5(file_path)
                        if file_hash:
                            if file_hash in hashes:
                                duplicates.append(file_path)
                            else:
                                hashes[file_hash] = file_path
                except:
                    continue
        
        return duplicates
    
    @staticmethod
    def find_empty_directories(directory):
        """ค้นหาไดเรกทอรีว่าง"""
        empty_dirs = []
        
        for root, dirs, files in os.walk(directory, topdown=False):
            if not dirs and not files:
                empty_dirs.append(root)
            elif not files and all(d in [os.path.basename(p) for p in empty_dirs] for d in dirs):
                empty_dirs.append(root)
        
        return empty_dirs
    
    @staticmethod
    def safe_delete(file_path):
        """ลบไฟล์อย่างปลอดภัย"""
        try:
            if os.path.isfile(file_path):
                os.remove(file_path)
                return True
            elif os.path.isdir(file_path):
                import shutil
                shutil.rmtree(file_path)
                return True
        except Exception:
            return False
        return False
    
    @staticmethod
    def get_folder_size(folder_path):
        """คำนวณขนาดโฟลเดอร์"""
        total_size = 0
        try:
            for dirpath, dirnames, filenames in os.walk(folder_path):
                for filename in filenames:
                    filepath = os.path.join(dirpath, filename)
                    try:
                        total_size += os.path.getsize(filepath)
                    except (OSError, IOError):
                        pass
        except (OSError, IOError):
            pass
        return total_size

class RegistryUtils:
    """ยูทิลิตี้สำหรับ Windows Registry"""
    
    @staticmethod
    def clean_registry():
        """ทำความสะอาด Registry (Windows เท่านั้น)"""
        if platform.system() != "Windows":
            return []
        
        try:
            cleaned_keys = []
            
            # ทำความสะอาด temporary registry entries
            temp_paths = [
                (winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Explorer\RecentDocs"),
                (winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Explorer\RunMRU"),
                (winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Explorer\TypedPaths"),
            ]
            
            for hive, path in temp_paths:
                try:
                    key = winreg.OpenKey(hive, path, 0, winreg.KEY_ALL_ACCESS)
                    
                    # ลบ values ทั้งหมด
                    while True:
                        try:
                            value_name, _, _ = winreg.EnumValue(key, 0)
                            winreg.DeleteValue(key, value_name)
                            cleaned_keys.append(f"{path}\\{value_name}")
                        except WindowsError:
                            break
                    
                    winreg.CloseKey(key)
                except Exception:
                    continue
            
            return cleaned_keys
        
        except ImportError:
            return []

class BrowserUtils:
    """ยูทิลิตี้สำหรับทำความสะอาดเบราว์เซอร์"""
    
    @staticmethod
    def get_browser_cache_paths():
        """ดึง path ของแคชเบราว์เซอร์"""
        cache_paths = {}
        
        if platform.system() == "Windows":
            user_profile = os.environ.get('USERPROFILE', '')
            
            browsers = {
                'Chrome': [
                    os.path.join(user_profile, 'AppData', 'Local', 'Google', 'Chrome', 'User Data', 'Default', 'Cache'),
                    os.path.join(user_profile, 'AppData', 'Local', 'Google', 'Chrome', 'User Data', 'Default', 'Code Cache'),
                ],
                'Edge': [
                    os.path.join(user_profile, 'AppData', 'Local', 'Microsoft', 'Edge', 'User Data', 'Default', 'Cache'),
                    os.path.join(user_profile, 'AppData', 'Local', 'Microsoft', 'Edge', 'User Data', 'Default', 'Code Cache'),
                ],
                'Firefox': [
                    os.path.join(user_profile, 'AppData', 'Local', 'Mozilla', 'Firefox', 'Profiles'),
                    os.path.join(user_profile, 'AppData', 'Roaming', 'Mozilla', 'Firefox', 'Profiles'),
                ],
            }
            
        else:  # Linux/macOS
            home = os.path.expanduser('~')
            
            browsers = {
                'Chrome': [
                    os.path.join(home, '.config', 'google-chrome', 'Default', 'Cache'),
                    os.path.join(home, '.cache', 'google-chrome'),
                ],
                'Firefox': [
                    os.path.join(home, '.mozilla', 'firefox'),
                    os.path.join(home, '.cache', 'mozilla'),
                ],
                'Chromium': [
                    os.path.join(home, '.config', 'chromium', 'Default', 'Cache'),
                    os.path.join(home, '.cache', 'chromium'),
                ],
            }
        
        # กรองเฉพาะ path ที่มีอยู่จริง
        for browser, paths in browsers.items():
            existing_paths = [path for path in paths if os.path.exists(path)]
            if existing_paths:
                cache_paths[browser] = existing_paths
        
        return cache_paths
    
    @staticmethod
    def get_browser_cache_size(browser_name):
        """คำนวณขนาดแคชของเบราว์เซอร์"""
        cache_paths = BrowserUtils.get_browser_cache_paths()
        
        if browser_name not in cache_paths:
            return 0
        
        total_size = 0
        for path in cache_paths[browser_name]:
            total_size += FileUtils.get_folder_size(path)
        
        return total_size

class PerformanceMonitor:
    """ติดตามประสิทธิภาพระบบ"""
    
    @staticmethod
    def get_cpu_usage():
        """ดึงข้อมูลการใช้งาน CPU"""
        return psutil.cpu_percent(interval=1)
    
    @staticmethod
    def get_memory_usage():
        """ดึงข้อมูลการใช้งานหน่วยความจำ"""
        memory = psutil.virtual_memory()
        return {
            'total': memory.total,
            'used': memory.used,
            'free': memory.available,
            'percent': memory.percent
        }
    
    @staticmethod
    def get_disk_usage(path="/"):
        """ดึงข้อมูลการใช้งานดิสก์"""
        if platform.system() == "Windows":
            path = "C:\\"
        
        usage = psutil.disk_usage(path)
        return {
            'total': usage.total,
            'used': usage.used,
            'free': usage.free,
            'percent': (usage.used / usage.total) * 100
        }
    
    @staticmethod
    def get_top_processes(limit=5):
        """ดึงกระบวนการที่ใช้ทรัพยากรมากที่สุด"""
        processes = []
        
        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
            try:
                proc_info = proc.info
                proc_info['cpu_percent'] = proc.cpu_percent()
                processes.append(proc_info)
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass
        
        # เรียงตาม CPU usage
        processes.sort(key=lambda x: x['cpu_percent'], reverse=True)
        return processes[:limit]
    
    @staticmethod
    def get_network_usage():
        """ดึงข้อมูลการใช้งานเครือข่าย"""
        net_io = psutil.net_io_counters()
        return {
            'bytes_sent': net_io.bytes_sent,
            'bytes_recv': net_io.bytes_recv,
            'packets_sent': net_io.packets_sent,
            'packets_recv': net_io.packets_recv
        }

def format_size(bytes_size):
    """แปลงขนาดไฟล์เป็นหน่วยที่อ่านง่าย"""
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if bytes_size < 1024.0:
            return f"{bytes_size:.2f} {unit}"
        bytes_size /= 1024.0
    return f"{bytes_size:.2f} PB"