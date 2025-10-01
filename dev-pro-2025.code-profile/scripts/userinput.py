#!/usr/bin/env python3
"""
Ultimate User Input Handler
Enhanced for Dev-Pro-2025 Profile
"""

import os
import sys
import json
import time
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Any
import asyncio
import logging
from dataclasses import dataclass
from enum import Enum

# Import rich for beautiful console output
try:
    from rich.console import Console
    from rich.prompt import Prompt, Confirm
    from rich.table import Table
    from rich.panel import Panel
    from rich.text import Text
    from rich.progress import Progress, SpinnerColumn, TextColumn
    from rich.live import Live
    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class InputType(Enum):
    TEXT = "text"
    NUMBER = "number"
    BOOLEAN = "boolean"
    CHOICE = "choice"
    FILE = "file"
    DIRECTORY = "directory"

@dataclass
class InputConfig:
    prompt: str
    input_type: InputType
    default: Optional[Any] = None
    choices: Optional[List[str]] = None
    validation_func: Optional[callable] = None
    help_text: Optional[str] = None

class UltimateUserInput:
    def __init__(self):
        self.console = Console() if RICH_AVAILABLE else None
        self.history = []
        self.config_file = Path("user_input_config.json")
        self.load_config()
        
    def load_config(self):
        """โหลดการกำหนดค่าจากไฟล์"""
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    self.config = json.load(f)
            except Exception as e:
                logger.warning(f"Failed to load config: {e}")
                self.config = {}
        else:
            self.config = {}
    
    def save_config(self):
        """บันทึกการกำหนดค่าลงไฟล์"""
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
        except Exception as e:
            logger.error(f"Failed to save config: {e}")
    
    def log_input(self, input_data: Dict[str, Any]):
        """บันทึกข้อมูลที่ป้อน"""
        entry = {
            "timestamp": datetime.now().isoformat(),
            "data": input_data
        }
        self.history.append(entry)
        
        # เก็บประวัติแค่ 100 รายการล่าสุด
        if len(self.history) > 100:
            self.history = self.history[-100:]
    
    def display_welcome(self):
        """แสดงข้อความต้อนรับ"""
        if self.console:
            self.console.print(Panel(
                Text("🚀 Dev-Pro-2025 User Input System", style="bold cyan"),
                subtitle="Professional Development Environment",
                style="bright_blue"
            ))
        else:
            print("🚀 Dev-Pro-2025 User Input System")
            print("Professional Development Environment")
            print("🚀 Ultimate User Input System")
            print("Powered by AMD Ryzen 9 9950X3D (16 cores, 64GB RAM)")
    
    def get_input(self, config: InputConfig) -> Any:
        """รับข้อมูลจากผู้ใช้ตามการกำหนดค่า"""
        if self.console:
            return self._get_rich_input(config)
        else:
            return self._get_basic_input(config)
    
    def _get_rich_input(self, config: InputConfig) -> Any:
        """รับข้อมูลด้วย Rich library"""
        if config.help_text:
            self.console.print(f"💡 {config.help_text}", style="dim")
        
        if config.input_type == InputType.TEXT:
            return Prompt.ask(config.prompt, default=config.default)
        
        elif config.input_type == InputType.NUMBER:
            while True:
                try:
                    value = Prompt.ask(config.prompt, default=str(config.default) if config.default else None)
                    return float(value) if '.' in value else int(value)
                except ValueError:
                    self.console.print("❌ Please enter a valid number", style="red")
        
        elif config.input_type == InputType.BOOLEAN:
            return Confirm.ask(config.prompt, default=config.default)
        
        elif config.input_type == InputType.CHOICE:
            if not config.choices:
                raise ValueError("Choices must be provided for CHOICE input type")
            
            table = Table(title="Available Options")
            table.add_column("Option", style="cyan")
            table.add_column("Value", style="magenta")
            
            for i, choice in enumerate(config.choices, 1):
                table.add_row(str(i), choice)
            
            self.console.print(table)
            
            while True:
                try:
                    choice_num = int(Prompt.ask(config.prompt, default="1"))
                    if 1 <= choice_num <= len(config.choices):
                        return config.choices[choice_num - 1]
                    else:
                        self.console.print("❌ Please select a valid option", style="red")
                except ValueError:
                    self.console.print("❌ Please enter a valid number", style="red")
        
        elif config.input_type == InputType.FILE:
            while True:
                file_path = Prompt.ask(config.prompt, default=config.default)
                if file_path and Path(file_path).exists():
                    return file_path
                else:
                    self.console.print("❌ File not found", style="red")
        
        elif config.input_type == InputType.DIRECTORY:
            while True:
                dir_path = Prompt.ask(config.prompt, default=config.default)
                if dir_path and Path(dir_path).is_dir():
                    return dir_path
                else:
                    self.console.print("❌ Directory not found", style="red")
    
    def _get_basic_input(self, config: InputConfig) -> Any:
        """รับข้อมูลแบบพื้นฐาน (fallback)"""
        if config.help_text:
            print(f"💡 {config.help_text}")
        
        prompt_text = config.prompt
        if config.default:
            prompt_text += f" (default: {config.default})"
        prompt_text += ": "
        
        if config.input_type == InputType.BOOLEAN:
            while True:
                value = input(prompt_text).lower()
                if value in ['y', 'yes', '1', 'true']:
                    return True
                elif value in ['n', 'no', '0', 'false']:
                    return False
                elif not value and config.default is not None:
                    return config.default
                else:
                    print("Please enter y/n")
        
        elif config.input_type == InputType.CHOICE:
            if not config.choices:
                raise ValueError("Choices must be provided for CHOICE input type")
            
            print("Available options:")
            for i, choice in enumerate(config.choices, 1):
                print(f"  {i}. {choice}")
            
            while True:
                try:
                    choice_num = int(input(prompt_text))
                    if 1 <= choice_num <= len(config.choices):
                        return config.choices[choice_num - 1]
                    else:
                        print("Please select a valid option")
                except ValueError:
                    print("Please enter a valid number")
        
        else:
            user_input = input(prompt_text)
            if not user_input and config.default is not None:
                return config.default
            
            if config.input_type == InputType.NUMBER:
                try:
                    return float(user_input) if '.' in user_input else int(user_input)
                except ValueError:
                    print("Invalid number, using default")
                    return config.default
            
            return user_input
    
    def run_interactive_session(self):
        """รันเซสชันแบบโต้ตอบ"""
        self.display_welcome()
        
        # ตัวอย่างการใช้งาน
        configs = [
            InputConfig(
                prompt="What's your name?",
                input_type=InputType.TEXT,
                default="Developer",
                help_text="Enter your name for personalized experience"
            ),
            InputConfig(
                prompt="What's your favorite programming language?",
                input_type=InputType.CHOICE,
                choices=["Python", "JavaScript", "TypeScript", "Rust", "Go", "C++"],
                help_text="Select your primary programming language"
            ),
            InputConfig(
                prompt="How many years of experience do you have?",
                input_type=InputType.NUMBER,
                default=1,
                help_text="Enter your years of programming experience"
            ),
            InputConfig(
                prompt="Do you want to enable GPU acceleration?",
                input_type=InputType.BOOLEAN,
                default=True,
                help_text="Enable RTX 4090 GPU acceleration for better performance"
            ),
            InputConfig(
                prompt="Enter your project directory path",
                input_type=InputType.DIRECTORY,
                default=str(Path.cwd()),
                help_text="Select the directory for your project"
            )
        ]
        
        results = {}
        
        for config in configs:
            try:
                result = self.get_input(config)
                results[config.prompt] = result
                
                if self.console:
                    self.console.print(f"✅ {config.prompt}: {result}", style="green")
                else:
                    print(f"✅ {config.prompt}: {result}")
                    
            except KeyboardInterrupt:
                if self.console:
                    self.console.print("\n❌ Session interrupted by user", style="red")
                else:
                    print("\n❌ Session interrupted by user")
                break
            except Exception as e:
                logger.error(f"Error getting input: {e}")
                if self.console:
                    self.console.print(f"❌ Error: {e}", style="red")
                else:
                    print(f"❌ Error: {e}")
        
        # บันทึกผลลัพธ์
        self.log_input(results)
        
        # แสดงสรุป
        if self.console:
            summary_table = Table(title="Session Summary")
            summary_table.add_column("Question", style="cyan")
            summary_table.add_column("Answer", style="magenta")
            
            for question, answer in results.items():
                summary_table.add_row(question, str(answer))
            
            self.console.print(summary_table)
        else:
            print("\n📋 Session Summary:")
            for question, answer in results.items():
                print(f"  {question}: {answer}")
        
        # บันทึกข้อมูลลงไฟล์
        output_file = Path("user_session_output.json")
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump({
                    "timestamp": datetime.now().isoformat(),
                    "results": results,
                    "system_info": {
                        "cpu": "AMD Ryzen 9 9950X3D",
                        "cores": 16,
                        "base_clock": "4.30 GHz",
                        "ram": "64GB",
                        "device_name": "DESKTOP-UID6QT2",
                        "os": "Windows 64-bit"
                    }
                }, f, indent=2, ensure_ascii=False)
            
            if self.console:
                self.console.print(f"💾 Session saved to: {output_file}", style="green")
            else:
                print(f"💾 Session saved to: {output_file}")
                
        except Exception as e:
            logger.error(f"Failed to save session: {e}")
        
        return results
    
    def eele_function(self):
        """ฟังก์ชัน eele สำหรับการทำงานพิเศษ"""
        if self.console:
            with self.console.status("[bold green]Running eele function..."):
                time.sleep(2)
                self.console.print("✨ eele function completed successfully!", style="bold green")
        else:
            print("✨ Running eele function...")
            time.sleep(2)
            print("✨ eele function completed successfully!")

def main():
    """ฟังก์ชันหลัก"""
    try:
        app = UltimateUserInput()
        app.run_interactive_session()
        app.eele_function()
        
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
    except Exception as e:
        logger.error(f"Application error: {e}")
        print(f"❌ Application error: {e}")

if __name__ == "__main__":
    main()
