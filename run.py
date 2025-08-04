#!/usr/bin/env python3
"""
晶体生成模型GUI启动脚本
包含依赖检查、错误处理和应用程序启动
"""

import sys
import os
import subprocess
import importlib
from pathlib import Path

def check_python_version():
    """检查Python版本"""
    if sys.version_info < (3, 7):
        print("错误: 需要Python 3.7或更高版本")
        print(f"当前版本: {sys.version}")
        return False
    return True

def check_dependencies():
    """检查依赖包"""
    required_packages = [
        'PyQt5',
        'matplotlib', 
        'numpy',
        'pandas',
        'scipy'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            importlib.import_module(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("错误: 缺少以下依赖包:")
        for package in missing_packages:
            print(f"  - {package}")
        print("\n请运行以下命令安装依赖:")
        print("pip install -r requirements.txt")
        return False
    
    return True

def install_dependencies():
    """安装依赖包"""
    print("正在安装依赖包...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("依赖包安装完成!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"依赖包安装失败: {e}")
        return False

def create_directories():
    """创建必要的目录"""
    from config import ensure_directories
    ensure_directories()
    print("目录创建完成!")

def main():
    """主函数"""
    print("=" * 50)
    print("晶体生成模型GUI启动器")
    print("=" * 50)
    
    # 检查Python版本
    if not check_python_version():
        sys.exit(1)
    
    # 检查依赖
    if not check_dependencies():
        print("\n是否要自动安装依赖包? (y/n): ", end="")
        choice = input().lower().strip()
        if choice in ['y', 'yes', '是']:
            if not install_dependencies():
                sys.exit(1)
        else:
            sys.exit(1)
    
    # 创建必要目录
    create_directories()
    
    # 启动应用程序
    print("\n启动应用程序...")
    try:
        from main import main as app_main
        app_main()
    except ImportError as e:
        print(f"导入错误: {e}")
        print("请确保main.py文件存在且格式正确")
        sys.exit(1)
    except Exception as e:
        print(f"应用程序启动失败: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main() 