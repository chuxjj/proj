#!/usr/bin/env python3
"""
晶体生成模型GUI演示脚本
展示GUI的主要功能和特性
"""

import sys
import os
import tempfile
from pathlib import Path
from PyQt5.QtWidgets import QApplication, QMessageBox
from PyQt5.QtCore import QTimer

from main import MainWindow
from config import APP_NAME, APP_VERSION, PRETRAINED_MODELS

def show_demo_info():
    """显示演示信息"""
    info = f"""
晶体生成模型GUI演示
====================

应用程序: {APP_NAME}
版本: {APP_VERSION}

功能模块:
1. 模型加载 - 支持9种预训练模型
2. 材料生成 - 批量生成和条件生成
3. 模型评估 - 结构评估和指标计算
4. 数据保存 - 多种格式保存支持
5. 结果可视化 - 3D结构可视化

预训练模型:
"""
    
    for model_name, model_info in PRETRAINED_MODELS.items():
        info += f"  - {model_name}: {model_info['description']}\n"
    
    info += "\n演示说明:\n"
    info += "- 所有操作都是模拟的，不会真正执行模型训练或生成\n"
    info += "- 界面响应和进度显示都是真实的\n"
    info += "- 可以体验完整的用户界面和交互流程\n"
    
    return info

def create_demo_structures():
    """创建演示用的结构文件"""
    demo_dir = Path.home() / "crystal_gui_demo"
    demo_dir.mkdir(exist_ok=True)
    
    # 创建示例.xyz文件
    xyz_content = """3
Carbon Dioxide Molecule
C 0.0 0.0 0.0
O 1.2 0.0 0.0
O -1.2 0.0 0.0
"""
    
    with open(demo_dir / "demo_structure.xyz", 'w') as f:
        f.write(xyz_content)
    
    return str(demo_dir)

def run_demo():
    """运行演示"""
    app = QApplication(sys.argv)
    
    # 显示演示信息
    info = show_demo_info()
    msg_box = QMessageBox()
    msg_box.setWindowTitle("演示信息")
    msg_box.setText(info)
    msg_box.setStandardButtons(QMessageBox.Ok)
    msg_box.exec_()
    
    # 创建主窗口
    window = MainWindow()
    window.setWindowTitle(f"{APP_NAME} - 演示模式")
    
    # 设置窗口位置和大小
    window.setGeometry(100, 100, 1400, 900)
    
    # 显示窗口
    window.show()
    
    # 创建演示目录
    demo_dir = create_demo_structures()
    
    # 显示演示提示
    QTimer.singleShot(1000, lambda: show_demo_tips(window, demo_dir))
    
    print("演示模式已启动!")
    print(f"演示文件保存在: {demo_dir}")
    print("请体验各个功能模块...")
    
    return app.exec_()

def show_demo_tips(window, demo_dir):
    """显示演示提示"""
    tips = f"""
演示提示
========

1. 模型加载模块:
   - 选择"预训练模型"加载方式
   - 尝试不同的预训练模型
   - 点击"加载模型"按钮

2. 材料生成模块:
   - 调整批量大小和批量数量
   - 启用条件生成并输入属性
   - 调整扩散引导因子
   - 点击"开始生成"按钮

3. 模型评估模块:
   - 在结构文件路径中输入: {demo_dir}
   - 选择不同的结构匹配器
   - 点击"开始评估"按钮

4. 数据保存模块:
   - 选择输出目录
   - 配置保存选项
   - 点击"保存数据"按钮

5. 结果可视化模块:
   - 在文件路径中输入: {demo_dir}/demo_structure.xyz
   - 配置可视化选项
   - 点击"生成可视化"按钮

注意: 所有操作都是模拟的，用于演示界面功能。
"""
    
    msg_box = QMessageBox()
    msg_box.setWindowTitle("演示提示")
    msg_box.setText(tips)
    msg_box.setStandardButtons(QMessageBox.Ok)
    msg_box.exec_()

def main():
    """主函数"""
    print("=" * 50)
    print("晶体生成模型GUI演示")
    print("=" * 50)
    
    try:
        sys.exit(run_demo())
    except KeyboardInterrupt:
        print("\n演示结束")
    except Exception as e:
        print(f"演示出错: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main() 