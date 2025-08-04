"""
配置文件 - 晶体生成模型GUI
包含应用程序的设置、常量和默认值
"""

import os
from pathlib import Path

# 应用程序基本信息
APP_NAME = "晶体生成模型GUI"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = "材料科学AI助手 - 晶体生成模型图形用户界面"

# 默认路径设置
DEFAULT_OUTPUT_DIR = str(Path.home() / "crystal_generation_output")
DEFAULT_MODEL_DIR = str(Path.home() / "crystal_models")

# 预训练模型配置
PRETRAINED_MODELS = {
    "mattergen_base": {
        "name": "mattergen_base",
        "description": "无条件基础模型 (Alex-MP-20)",
        "type": "unconditional",
        "dataset": "Alex-MP-20"
    },
    "mp_20_base": {
        "name": "mp_20_base", 
        "description": "无条件基础模型 (MP-20)",
        "type": "unconditional",
        "dataset": "MP-20"
    },
    "chemical_system": {
        "name": "chemical_system",
        "description": "化学系统条件微调模型",
        "type": "conditional",
        "condition": "chemical_system"
    },
    "space_group": {
        "name": "space_group",
        "description": "空间群条件微调模型", 
        "type": "conditional",
        "condition": "space_group"
    },
    "dft_mag_density": {
        "name": "dft_mag_density",
        "description": "DFT磁密度条件微调模型",
        "type": "conditional", 
        "condition": "dft_mag_density"
    },
    "dft_band_gap": {
        "name": "dft_band_gap",
        "description": "DFT带隙条件微调模型",
        "type": "conditional",
        "condition": "dft_band_gap"
    },
    "ml_bulk_modulus": {
        "name": "ml_bulk_modulus", 
        "description": "ML体模量条件微调模型",
        "type": "conditional",
        "condition": "ml_bulk_modulus"
    },
    "dft_mag_density_hhi_score": {
        "name": "dft_mag_density_hhi_score",
        "description": "DFT磁密度和HHI分数联合条件模型",
        "type": "conditional",
        "condition": ["dft_mag_density", "hhi_score"]
    },
    "chemical_system_energy_above_hull": {
        "name": "chemical_system_energy_above_hull",
        "description": "化学系统和能量条件联合模型",
        "type": "conditional", 
        "condition": ["chemical_system", "energy_above_hull"]
    }
}

# 生成参数默认值
DEFAULT_GENERATION_PARAMS = {
    "batch_size": 16,
    "num_batches": 1,
    "diffusion_guidance_factor": 0.0,
    "properties_to_condition_on": {},
    "save_trajectory": False
}

# 评估参数默认值
DEFAULT_EVALUATION_PARAMS = {
    "relax": True,
    "structure_matcher": "disordered",
    "save_as": "metrics.json",
    "potential_load_path": None
}

# 可视化参数默认值
DEFAULT_VISUALIZATION_PARAMS = {
    "show_atoms": True,
    "show_bonds": True, 
    "show_unit_cell": True,
    "color_by_element": True,
    "atom_size": 100,
    "bond_width": 2.0
}

# 文件格式支持
SUPPORTED_STRUCTURE_FORMATS = [".cif", ".xyz", ".extxyz"]
SUPPORTED_MODEL_FORMATS = [".pth", ".pt", ".ckpt"]
SUPPORTED_ENERGY_FORMATS = [".npy", ".txt", ".csv"]

# UI设置
UI_SETTINGS = {
    "window_width": 1200,
    "window_height": 800,
    "min_window_width": 800,
    "min_window_height": 600,
    "tab_height": 30,
    "button_height": 35,
    "input_height": 30
}

# 颜色主题
COLORS = {
    "primary": "#3498db",
    "secondary": "#2c3e50", 
    "success": "#27ae60",
    "warning": "#f39c12",
    "danger": "#e74c3c",
    "light": "#ecf0f1",
    "dark": "#2c3e50",
    "background": "#f5f5f5",
    "surface": "#ffffff"
}

# 样式表
STYLE_SHEET = """
QMainWindow {
    background-color: #f5f5f5;
}
QTabWidget::pane {
    border: 1px solid #c0c0c0;
    background-color: white;
}
QTabBar::tab {
    background-color: #e1e1e1;
    padding: 8px 16px;
    margin-right: 2px;
}
QTabBar::tab:selected {
    background-color: white;
}
QGroupBox {
    font-weight: bold;
    border: 2px solid #c0c0c0;
    border-radius: 5px;
    margin-top: 1ex;
    padding-top: 10px;
}
QGroupBox::title {
    subcontrol-origin: margin;
    left: 10px;
    padding: 0 5px 0 5px;
}
QPushButton {
    background-color: #3498db;
    color: white;
    border: none;
    padding: 8px 16px;
    border-radius: 4px;
    font-weight: bold;
}
QPushButton:hover {
    background-color: #2980b9;
}
QPushButton:disabled {
    background-color: #bdc3c7;
}
QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox {
    padding: 5px;
    border: 1px solid #bdc3c7;
    border-radius: 3px;
}
QTextEdit {
    border: 1px solid #bdc3c7;
    border-radius: 3px;
}
QProgressBar {
    border: 1px solid #bdc3c7;
    border-radius: 3px;
    text-align: center;
}
QProgressBar::chunk {
    background-color: #3498db;
    border-radius: 2px;
}
QTableWidget {
    gridline-color: #bdc3c7;
    selection-background-color: #3498db;
}
QTableWidget::item {
    padding: 5px;
}
QHeaderView::section {
    background-color: #ecf0f1;
    padding: 5px;
    border: 1px solid #bdc3c7;
    font-weight: bold;
}
"""

# 日志设置
LOG_CONFIG = {
    "level": "INFO",
    "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    "file": "crystal_gui.log",
    "max_size": 10 * 1024 * 1024,  # 10MB
    "backup_count": 5
}

# 错误消息
ERROR_MESSAGES = {
    "model_load_failed": "模型加载失败，请检查模型文件路径和格式",
    "generation_failed": "材料生成失败，请检查参数设置",
    "evaluation_failed": "模型评估失败，请检查输入文件",
    "save_failed": "数据保存失败，请检查输出路径权限",
    "visualization_failed": "可视化生成失败，请检查文件格式",
    "invalid_input": "输入参数无效，请检查输入值",
    "file_not_found": "文件未找到，请检查文件路径",
    "permission_denied": "权限不足，请检查文件权限"
}

# 成功消息
SUCCESS_MESSAGES = {
    "model_loaded": "模型加载成功",
    "generation_complete": "材料生成完成",
    "evaluation_complete": "模型评估完成", 
    "save_complete": "数据保存完成",
    "visualization_complete": "可视化生成完成"
}

# 提示消息
INFO_MESSAGES = {
    "loading_model": "正在加载模型，请稍候...",
    "generating_materials": "正在生成材料，请稍候...",
    "evaluating_model": "正在评估模型，请稍候...",
    "saving_data": "正在保存数据，请稍候...",
    "generating_visualization": "正在生成可视化，请稍候..."
}

def ensure_directories():
    """确保必要的目录存在"""
    directories = [DEFAULT_OUTPUT_DIR, DEFAULT_MODEL_DIR]
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)

def get_model_info(model_name):
    """获取模型信息"""
    return PRETRAINED_MODELS.get(model_name, {})

def validate_file_path(file_path, supported_formats=None):
    """验证文件路径"""
    if not file_path:
        return False, "文件路径不能为空"
    
    if not os.path.exists(file_path):
        return False, "文件不存在"
    
    if supported_formats:
        file_ext = Path(file_path).suffix.lower()
        if file_ext not in supported_formats:
            return False, f"不支持的文件格式: {file_ext}"
    
    return True, "文件路径有效"

def get_default_output_path():
    """获取默认输出路径"""
    return DEFAULT_OUTPUT_DIR

def get_default_model_path():
    """获取默认模型路径"""
    return DEFAULT_MODEL_DIR 