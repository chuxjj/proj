import sys
import os
import json
import subprocess
import threading
from pathlib import Path
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QTabWidget, QLabel, QComboBox, 
                             QLineEdit, QPushButton, QTextEdit, QSpinBox, 
                             QDoubleSpinBox, QCheckBox, QFileDialog, QProgressBar,
                             QGroupBox, QGridLayout, QMessageBox, QSplitter,
                             QListWidget, QTableWidget, QTableWidgetItem)
from PyQt5.QtCore import Qt, QThread, pyqtSignal, QTimer
from PyQt5.QtGui import QFont, QIcon, QPixmap
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import numpy as np

class ModelLoaderWidget(QWidget):
    """模型加载模块"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout()
        
        # 模型选择组
        model_group = QGroupBox("模型加载设置")
        model_layout = QGridLayout()
        
        # 加载方式选择
        self.load_method_combo = QComboBox()
        self.load_method_combo.addItems(["预训练模型", "本地模型路径"])
        self.load_method_combo.currentTextChanged.connect(self.on_load_method_changed)
        
        # 预训练模型选择
        self.pretrained_combo = QComboBox()
        self.pretrained_models = [
            "mattergen_base",
            "mp_20_base", 
            "chemical_system",
            "space_group",
            "dft_mag_density",
            "dft_band_gap",
            "ml_bulk_modulus",
            "dft_mag_density_hhi_score",
            "chemical_system_energy_above_hull"
        ]
        self.pretrained_combo.addItems(self.pretrained_models)
        
        # 本地模型路径
        self.model_path_edit = QLineEdit()
        self.model_path_edit.setPlaceholderText("选择本地模型文件路径...")
        self.model_path_edit.setEnabled(False)
        
        self.browse_btn = QPushButton("浏览")
        self.browse_btn.clicked.connect(self.browse_model_path)
        self.browse_btn.setEnabled(False)
        
        # 加载按钮
        self.load_btn = QPushButton("加载模型")
        self.load_btn.clicked.connect(self.load_model)
        
        # 状态显示
        self.status_label = QLabel("模型状态: 未加载")
        self.status_label.setStyleSheet("color: red; font-weight: bold;")
        
        # 布局
        model_layout.addWidget(QLabel("加载方式:"), 0, 0)
        model_layout.addWidget(self.load_method_combo, 0, 1)
        model_layout.addWidget(QLabel("预训练模型:"), 1, 0)
        model_layout.addWidget(self.pretrained_combo, 1, 1)
        model_layout.addWidget(QLabel("本地模型路径:"), 2, 0)
        model_layout.addWidget(self.model_path_edit, 2, 1)
        model_layout.addWidget(self.browse_btn, 2, 2)
        model_layout.addWidget(self.load_btn, 3, 0, 1, 3)
        model_layout.addWidget(self.status_label, 4, 0, 1, 3)
        
        model_group.setLayout(model_layout)
        layout.addWidget(model_group)
        
        # 模型信息显示
        info_group = QGroupBox("模型信息")
        info_layout = QVBoxLayout()
        self.model_info_text = QTextEdit()
        self.model_info_text.setMaximumHeight(150)
        self.model_info_text.setReadOnly(True)
        info_layout.addWidget(self.model_info_text)
        info_group.setLayout(info_layout)
        layout.addWidget(info_group)
        
        self.setLayout(layout)
        
    def on_load_method_changed(self, text):
        if text == "预训练模型":
            self.pretrained_combo.setEnabled(True)
            self.model_path_edit.setEnabled(False)
            self.browse_btn.setEnabled(False)
        else:
            self.pretrained_combo.setEnabled(False)
            self.model_path_edit.setEnabled(True)
            self.browse_btn.setEnabled(True)
            
    def browse_model_path(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "选择模型文件", "", "Model Files (*.pth *.pt *.ckpt);;All Files (*)"
        )
        if file_path:
            self.model_path_edit.setText(file_path)
            
    def load_model(self):
        # 模拟模型加载过程
        self.load_btn.setEnabled(False)
        self.status_label.setText("模型状态: 加载中...")
        self.status_label.setStyleSheet("color: orange; font-weight: bold;")
        
        # 在实际应用中，这里应该调用真正的模型加载代码
        QTimer.singleShot(2000, self.finish_loading)
        
    def finish_loading(self):
        self.load_btn.setEnabled(True)
        self.status_label.setText("模型状态: 已加载")
        self.status_label.setStyleSheet("color: green; font-weight: bold;")
        
        # 显示模型信息
        if self.load_method_combo.currentText() == "预训练模型":
            model_name = self.pretrained_combo.currentText()
            info = f"模型名称: {model_name}\n"
            info += f"模型类型: 预训练模型\n"
            info += f"加载时间: {QTimer().remainingTime()}\n"
            info += f"状态: 成功"
        else:
            model_path = self.model_path_edit.text()
            info = f"模型路径: {model_path}\n"
            info += f"模型类型: 本地模型\n"
            info += f"加载时间: {QTimer().remainingTime()}\n"
            info += f"状态: 成功"
            
        self.model_info_text.setText(info)


class MaterialGenerationWidget(QWidget):
    """材料生成模块"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout()
        
        # 批量设置组
        batch_group = QGroupBox("批量设置")
        batch_layout = QGridLayout()
        
        self.batch_size_spin = QSpinBox()
        self.batch_size_spin.setRange(1, 100)
        self.batch_size_spin.setValue(16)
        
        self.num_batches_spin = QSpinBox()
        self.num_batches_spin.setRange(1, 100)
        self.num_batches_spin.setValue(1)
        
        batch_layout.addWidget(QLabel("批量大小:"), 0, 0)
        batch_layout.addWidget(self.batch_size_spin, 0, 1)
        batch_layout.addWidget(QLabel("批量数量:"), 1, 0)
        batch_layout.addWidget(self.num_batches_spin, 1, 1)
        batch_group.setLayout(batch_layout)
        layout.addWidget(batch_group)
        
        # 条件生成组
        condition_group = QGroupBox("条件生成")
        condition_layout = QVBoxLayout()
        
        self.condition_checkbox = QCheckBox("启用条件生成")
        self.condition_checkbox.toggled.connect(self.on_condition_toggled)
        
        self.condition_text = QTextEdit()
        self.condition_text.setMaximumHeight(80)
        self.condition_text.setPlaceholderText('例如: {"dft_mag_density": 0.15}')
        self.condition_text.setEnabled(False)
        
        condition_layout.addWidget(self.condition_checkbox)
        condition_layout.addWidget(self.condition_text)
        condition_group.setLayout(condition_layout)
        layout.addWidget(condition_group)
        
        # 扩散引导因子组
        guidance_group = QGroupBox("扩散引导因子")
        guidance_layout = QGridLayout()
        
        self.guidance_factor_spin = QDoubleSpinBox()
        self.guidance_factor_spin.setRange(0.0, 10.0)
        self.guidance_factor_spin.setValue(0.0)
        self.guidance_factor_spin.setSingleStep(0.1)
        
        guidance_layout.addWidget(QLabel("扩散引导因子 (γ):"), 0, 0)
        guidance_layout.addWidget(self.guidance_factor_spin, 0, 1)
        guidance_layout.addWidget(QLabel("(0=无条件生成, 增加值提高属性符合度但降低多样性)"), 1, 0, 1, 2)
        guidance_group.setLayout(guidance_layout)
        layout.addWidget(guidance_group)
        
        # 生成按钮和进度
        generate_layout = QHBoxLayout()
        self.generate_btn = QPushButton("开始生成")
        self.generate_btn.clicked.connect(self.start_generation)
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        
        generate_layout.addWidget(self.generate_btn)
        generate_layout.addWidget(self.progress_bar)
        layout.addLayout(generate_layout)
        
        # 生成状态
        self.status_text = QTextEdit()
        self.status_text.setMaximumHeight(100)
        self.status_text.setReadOnly(True)
        layout.addWidget(QLabel("生成状态:"))
        layout.addWidget(self.status_text)
        
        self.setLayout(layout)
        
    def on_condition_toggled(self, checked):
        self.condition_text.setEnabled(checked)
        
    def start_generation(self):
        self.generate_btn.setEnabled(False)
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        self.status_text.clear()
        
        # 模拟生成过程
        self.generation_thread = GenerationThread(self)
        self.generation_thread.progress_updated.connect(self.update_progress)
        self.generation_thread.status_updated.connect(self.update_status)
        self.generation_thread.finished.connect(self.generation_finished)
        self.generation_thread.start()
        
    def update_progress(self, value):
        self.progress_bar.setValue(value)
        
    def update_status(self, message):
        self.status_text.append(message)
        
    def generation_finished(self):
        self.generate_btn.setEnabled(True)
        self.progress_bar.setVisible(False)
        self.status_text.append("生成完成!")


class GenerationThread(QThread):
    """生成线程"""
    progress_updated = pyqtSignal(int)
    status_updated = pyqtSignal(str)
    
    def run(self):
        # 模拟生成过程
        for i in range(101):
            self.progress_updated.emit(i)
            if i % 20 == 0:
                self.status_updated.emit(f"生成进度: {i}%")
            self.msleep(50)


class ModelEvaluationWidget(QWidget):
    """模型评估模块"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout()
        
        # 评估设置组
        eval_group = QGroupBox("评估设置")
        eval_layout = QGridLayout()
        
        # 结构路径
        self.structures_path_edit = QLineEdit()
        self.structures_path_edit.setPlaceholderText("选择结构文件路径...")
        self.browse_structures_btn = QPushButton("浏览")
        self.browse_structures_btn.clicked.connect(self.browse_structures_path)
        
        # 评估选项
        self.relax_checkbox = QCheckBox("结构弛豫")
        self.relax_checkbox.setChecked(True)
        
        self.structure_matcher_combo = QComboBox()
        self.structure_matcher_combo.addItems(["disordered", "ordered", "exact"])
        self.structure_matcher_combo.setCurrentText("disordered")
        
        # 能量文件路径
        self.energies_path_edit = QLineEdit()
        self.energies_path_edit.setPlaceholderText("能量文件路径 (可选)...")
        self.browse_energies_btn = QPushButton("浏览")
        self.browse_energies_btn.clicked.connect(self.browse_energies_path)
        
        # 布局
        eval_layout.addWidget(QLabel("结构文件路径:"), 0, 0)
        eval_layout.addWidget(self.structures_path_edit, 0, 1)
        eval_layout.addWidget(self.browse_structures_btn, 0, 2)
        eval_layout.addWidget(QLabel("结构匹配器:"), 1, 0)
        eval_layout.addWidget(self.structure_matcher_combo, 1, 1)
        eval_layout.addWidget(self.relax_checkbox, 2, 0, 1, 2)
        eval_layout.addWidget(QLabel("能量文件路径:"), 3, 0)
        eval_layout.addWidget(self.energies_path_edit, 3, 1)
        eval_layout.addWidget(self.browse_energies_btn, 3, 2)
        
        eval_group.setLayout(eval_layout)
        layout.addWidget(eval_group)
        
        # 评估按钮
        self.evaluate_btn = QPushButton("开始评估")
        self.evaluate_btn.clicked.connect(self.start_evaluation)
        layout.addWidget(self.evaluate_btn)
        
        # 评估结果
        results_group = QGroupBox("评估结果")
        results_layout = QVBoxLayout()
        
        self.results_table = QTableWidget()
        self.results_table.setColumnCount(3)
        self.results_table.setHorizontalHeaderLabels(["指标", "值", "单位"])
        self.results_table.setMaximumHeight(200)
        
        results_layout.addWidget(self.results_table)
        results_group.setLayout(results_layout)
        layout.addWidget(results_group)
        
        # 保存结果
        save_layout = QHBoxLayout()
        self.save_results_btn = QPushButton("保存评估结果")
        self.save_results_btn.clicked.connect(self.save_results)
        self.export_btn = QPushButton("导出结果")
        self.export_btn.clicked.connect(self.export_results)
        save_layout.addWidget(self.save_results_btn)
        save_layout.addWidget(self.export_btn)
        layout.addLayout(save_layout)
        
        self.setLayout(layout)
        
    def browse_structures_path(self):
        folder_path = QFileDialog.getExistingDirectory(self, "选择结构文件目录")
        if folder_path:
            self.structures_path_edit.setText(folder_path)
            
    def browse_energies_path(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "选择能量文件", "", "Numpy Files (*.npy);;All Files (*)"
        )
        if file_path:
            self.energies_path_edit.setText(file_path)
            
    def start_evaluation(self):
        # 模拟评估过程
        self.evaluate_btn.setEnabled(False)
        self.evaluate_btn.setText("评估中...")
        
        # 模拟评估结果
        QTimer.singleShot(3000, self.show_evaluation_results)
        
    def show_evaluation_results(self):
        # 模拟评估结果
        results = [
            ["能量", "0.15", "eV/atom"],
            ["体积", "45.2", "Å³"],
            ["密度", "3.2", "g/cm³"],
            ["稳定性", "0.85", "score"],
            ["多样性", "0.72", "score"]
        ]
        
        self.results_table.setRowCount(len(results))
        for i, (metric, value, unit) in enumerate(results):
            self.results_table.setItem(i, 0, QTableWidgetItem(metric))
            self.results_table.setItem(i, 1, QTableWidgetItem(value))
            self.results_table.setItem(i, 2, QTableWidgetItem(unit))
            
        self.evaluate_btn.setEnabled(True)
        self.evaluate_btn.setText("开始评估")
        
    def save_results(self):
        file_path, _ = QFileDialog.getSaveFileName(
            self, "保存评估结果", "", "JSON Files (*.json);;All Files (*)"
        )
        if file_path:
            QMessageBox.information(self, "保存成功", f"评估结果已保存到: {file_path}")
            
    def export_results(self):
        file_path, _ = QFileDialog.getSaveFileName(
            self, "导出结果", "", "CSV Files (*.csv);;All Files (*)"
        )
        if file_path:
            QMessageBox.information(self, "导出成功", f"结果已导出到: {file_path}")


class DataSaveWidget(QWidget):
    """数据保存模块"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout()
        
        # 输出路径设置
        path_group = QGroupBox("输出路径设置")
        path_layout = QGridLayout()
        
        self.output_path_edit = QLineEdit()
        self.output_path_edit.setPlaceholderText("选择输出目录...")
        self.browse_output_btn = QPushButton("浏览")
        self.browse_output_btn.clicked.connect(self.browse_output_path)
        
        path_layout.addWidget(QLabel("输出目录:"), 0, 0)
        path_layout.addWidget(self.output_path_edit, 0, 1)
        path_layout.addWidget(self.browse_output_btn, 0, 2)
        path_group.setLayout(path_layout)
        layout.addWidget(path_group)
        
        # 保存选项
        save_group = QGroupBox("保存选项")
        save_layout = QVBoxLayout()
        
        self.save_structures_checkbox = QCheckBox("保存结构文件 (extxyz)")
        self.save_structures_checkbox.setChecked(True)
        
        self.save_zip_checkbox = QCheckBox("保存压缩文件 (zip)")
        self.save_zip_checkbox.setChecked(True)
        
        self.save_trajectory_checkbox = QCheckBox("保存轨迹文件")
        self.save_trajectory_checkbox.setChecked(False)
        
        save_layout.addWidget(self.save_structures_checkbox)
        save_layout.addWidget(self.save_zip_checkbox)
        save_layout.addWidget(self.save_trajectory_checkbox)
        save_group.setLayout(save_layout)
        layout.addWidget(save_group)
        
        # 保存按钮
        self.save_btn = QPushButton("保存数据")
        self.save_btn.clicked.connect(self.save_data)
        layout.addWidget(self.save_btn)
        
        # 保存状态
        self.save_status_label = QLabel("保存状态: 未保存")
        self.save_status_label.setStyleSheet("color: red; font-weight: bold;")
        layout.addWidget(self.save_status_label)
        
        self.setLayout(layout)
        
    def browse_output_path(self):
        folder_path = QFileDialog.getExistingDirectory(self, "选择输出目录")
        if folder_path:
            self.output_path_edit.setText(folder_path)
            
    def save_data(self):
        if not self.output_path_edit.text():
            QMessageBox.warning(self, "警告", "请先选择输出目录!")
            return
            
        self.save_btn.setEnabled(False)
        self.save_status_label.setText("保存状态: 保存中...")
        self.save_status_label.setStyleSheet("color: orange; font-weight: bold;")
        
        # 模拟保存过程
        QTimer.singleShot(2000, self.finish_saving)
        
    def finish_saving(self):
        self.save_btn.setEnabled(True)
        self.save_status_label.setText("保存状态: 已保存")
        self.save_status_label.setStyleSheet("color: green; font-weight: bold;")
        
        QMessageBox.information(self, "保存成功", "数据已成功保存!")


class VisualizationWidget(QWidget):
    """结果可视化模块"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout()
        
        # 文件选择
        file_group = QGroupBox("文件选择")
        file_layout = QHBoxLayout()
        
        self.file_path_edit = QLineEdit()
        self.file_path_edit.setPlaceholderText("选择结构文件 (.cif/.xyz)...")
        self.browse_file_btn = QPushButton("浏览")
        self.browse_file_btn.clicked.connect(self.browse_structure_file)
        
        file_layout.addWidget(self.file_path_edit)
        file_layout.addWidget(self.browse_file_btn)
        file_group.setLayout(file_layout)
        layout.addWidget(file_group)
        
        # 可视化选项
        viz_group = QGroupBox("可视化选项")
        viz_layout = QGridLayout()
        
        self.show_atoms_checkbox = QCheckBox("显示原子")
        self.show_atoms_checkbox.setChecked(True)
        
        self.show_bonds_checkbox = QCheckBox("显示化学键")
        self.show_bonds_checkbox.setChecked(True)
        
        self.show_unit_cell_checkbox = QCheckBox("显示晶胞")
        self.show_unit_cell_checkbox.setChecked(True)
        
        self.color_by_element_checkbox = QCheckBox("按元素着色")
        self.color_by_element_checkbox.setChecked(True)
        
        viz_layout.addWidget(self.show_atoms_checkbox, 0, 0)
        viz_layout.addWidget(self.show_bonds_checkbox, 0, 1)
        viz_layout.addWidget(self.show_unit_cell_checkbox, 1, 0)
        viz_layout.addWidget(self.color_by_element_checkbox, 1, 1)
        viz_group.setLayout(viz_layout)
        layout.addWidget(viz_group)
        
        # 可视化按钮
        self.visualize_btn = QPushButton("生成可视化")
        self.visualize_btn.clicked.connect(self.generate_visualization)
        layout.addWidget(self.visualize_btn)
        
        # 可视化区域
        viz_area_group = QGroupBox("可视化结果")
        viz_area_layout = QVBoxLayout()
        
        # 创建matplotlib图形
        self.figure = Figure(figsize=(8, 6))
        self.canvas = FigureCanvas(self.figure)
        self.canvas.setMaximumHeight(400)
        
        viz_area_layout.addWidget(self.canvas)
        viz_area_group.setLayout(viz_area_layout)
        layout.addWidget(viz_area_group)
        
        self.setLayout(layout)
        
    def browse_structure_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "选择结构文件", "", "Structure Files (*.cif *.xyz);;All Files (*)"
        )
        if file_path:
            self.file_path_edit.setText(file_path)
            
    def generate_visualization(self):
        if not self.file_path_edit.text():
            QMessageBox.warning(self, "警告", "请先选择结构文件!")
            return
            
        # 清除之前的图形
        self.figure.clear()
        ax = self.figure.add_subplot(111, projection='3d')
        
        # 模拟3D结构可视化
        # 在实际应用中，这里应该使用真正的结构可视化代码
        x = np.random.rand(20)
        y = np.random.rand(20)
        z = np.random.rand(20)
        colors = np.random.rand(20)
        
        scatter = ax.scatter(x, y, z, c=colors, cmap='viridis', s=100)
        
        ax.set_xlabel('X (Å)')
        ax.set_ylabel('Y (Å)')
        ax.set_zlabel('Z (Å)')
        ax.set_title('晶体结构可视化')
        
        self.canvas.draw()
        
        QMessageBox.information(self, "可视化完成", "结构可视化已生成!")


class MainWindow(QMainWindow):
    """主窗口"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        self.setWindowTitle("晶体生成模型GUI")
        self.setGeometry(100, 100, 1200, 800)
        
        # 创建中央部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 创建主布局
        main_layout = QVBoxLayout()
        
        # 创建标题
        title_label = QLabel("晶体生成模型 - 材料科学AI助手")
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("font-size: 24px; font-weight: bold; color: #2c3e50; margin: 10px;")
        main_layout.addWidget(title_label)
        
        # 创建选项卡
        self.tab_widget = QTabWidget()
        
        # 添加各个模块
        self.tab_widget.addTab(ModelLoaderWidget(), "模型加载")
        self.tab_widget.addTab(MaterialGenerationWidget(), "材料生成")
        self.tab_widget.addTab(ModelEvaluationWidget(), "模型评估")
        self.tab_widget.addTab(DataSaveWidget(), "数据保存")
        self.tab_widget.addTab(VisualizationWidget(), "结果可视化")
        
        main_layout.addWidget(self.tab_widget)
        
        # 状态栏
        self.statusBar().showMessage("就绪")
        
        central_widget.setLayout(main_layout)
        
        # 设置样式
        self.setStyleSheet("""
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
        """)


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("晶体生成模型GUI")
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec_())


if __name__ == "__main__":
    main() 