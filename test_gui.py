#!/usr/bin/env python3
"""
GUI测试脚本
用于验证晶体生成模型GUI的各个功能模块
"""

import sys
import os
import tempfile
import unittest
from pathlib import Path
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import QTimer
from PyQt5.QtTest import QTest
from PyQt5.QtCore import Qt

# 导入GUI模块
from main import (
    ModelLoaderWidget,
    MaterialGenerationWidget, 
    ModelEvaluationWidget,
    DataSaveWidget,
    VisualizationWidget,
    MainWindow
)

class TestModelLoader(unittest.TestCase):
    """测试模型加载模块"""
    
    def setUp(self):
        self.app = QApplication.instance()
        if self.app is None:
            self.app = QApplication(sys.argv)
        self.widget = ModelLoaderWidget()
        
    def test_load_method_selection(self):
        """测试加载方式选择"""
        # 测试预训练模型选择
        self.widget.load_method_combo.setCurrentText("预训练模型")
        self.assertTrue(self.widget.pretrained_combo.isEnabled())
        self.assertFalse(self.widget.model_path_edit.isEnabled())
        
        # 测试本地模型选择
        self.widget.load_method_combo.setCurrentText("本地模型路径")
        self.assertFalse(self.widget.pretrained_combo.isEnabled())
        self.assertTrue(self.widget.model_path_edit.isEnabled())
        
    def test_model_selection(self):
        """测试模型选择"""
        # 检查预训练模型列表
        expected_models = [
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
        
        for i, model in enumerate(expected_models):
            self.widget.pretrained_combo.setCurrentIndex(i)
            self.assertEqual(self.widget.pretrained_combo.currentText(), model)
            
    def test_model_loading(self):
        """测试模型加载"""
        # 模拟模型加载
        self.widget.load_model()
        
        # 检查按钮状态
        self.assertFalse(self.widget.load_btn.isEnabled())
        
        # 等待加载完成
        QTimer.singleShot(2500, self.check_loading_complete)
        
    def check_loading_complete(self):
        """检查加载完成状态"""
        self.assertTrue(self.widget.load_btn.isEnabled())
        self.assertIn("已加载", self.widget.status_label.text())


class TestMaterialGeneration(unittest.TestCase):
    """测试材料生成模块"""
    
    def setUp(self):
        self.app = QApplication.instance()
        if self.app is None:
            self.app = QApplication(sys.argv)
        self.widget = MaterialGenerationWidget()
        
    def test_batch_settings(self):
        """测试批量设置"""
        # 测试批量大小
        self.widget.batch_size_spin.setValue(32)
        self.assertEqual(self.widget.batch_size_spin.value(), 32)
        
        # 测试批量数量
        self.widget.num_batches_spin.setValue(5)
        self.assertEqual(self.widget.num_batches_spin.value(), 5)
        
    def test_condition_generation(self):
        """测试条件生成"""
        # 启用条件生成
        self.widget.condition_checkbox.setChecked(True)
        self.assertTrue(self.widget.condition_text.isEnabled())
        
        # 输入条件
        test_condition = '{"dft_mag_density": 0.15}'
        self.widget.condition_text.setPlainText(test_condition)
        self.assertEqual(self.widget.condition_text.toPlainText(), test_condition)
        
    def test_guidance_factor(self):
        """测试扩散引导因子"""
        # 设置扩散引导因子
        self.widget.guidance_factor_spin.setValue(2.5)
        self.assertEqual(self.widget.guidance_factor_spin.value(), 2.5)
        
    def test_generation_process(self):
        """测试生成过程"""
        # 开始生成
        self.widget.start_generation()
        
        # 检查按钮状态
        self.assertFalse(self.widget.generate_btn.isEnabled())
        self.assertTrue(self.widget.progress_bar.isVisible())
        
        # 等待生成完成
        QTimer.singleShot(6000, self.check_generation_complete)
        
    def check_generation_complete(self):
        """检查生成完成状态"""
        self.assertTrue(self.widget.generate_btn.isEnabled())
        self.assertFalse(self.widget.progress_bar.isVisible())


class TestModelEvaluation(unittest.TestCase):
    """测试模型评估模块"""
    
    def setUp(self):
        self.app = QApplication.instance()
        if self.app is None:
            self.app = QApplication(sys.argv)
        self.widget = ModelEvaluationWidget()
        
    def test_evaluation_settings(self):
        """测试评估设置"""
        # 测试结构匹配器
        self.widget.structure_matcher_combo.setCurrentText("ordered")
        self.assertEqual(self.widget.structure_matcher_combo.currentText(), "ordered")
        
        # 测试结构弛豫
        self.widget.relax_checkbox.setChecked(False)
        self.assertFalse(self.widget.relax_checkbox.isChecked())
        
    def test_evaluation_process(self):
        """测试评估过程"""
        # 开始评估
        self.widget.start_evaluation()
        
        # 检查按钮状态
        self.assertFalse(self.widget.evaluate_btn.isEnabled())
        self.assertEqual(self.widget.evaluate_btn.text(), "评估中...")
        
        # 等待评估完成
        QTimer.singleShot(3500, self.check_evaluation_complete)
        
    def check_evaluation_complete(self):
        """检查评估完成状态"""
        self.assertTrue(self.widget.evaluate_btn.isEnabled())
        self.assertEqual(self.widget.evaluate_btn.text(), "开始评估")
        
        # 检查结果表格
        self.assertGreater(self.widget.results_table.rowCount(), 0)


class TestDataSave(unittest.TestCase):
    """测试数据保存模块"""
    
    def setUp(self):
        self.app = QApplication.instance()
        if self.app is None:
            self.app = QApplication(sys.argv)
        self.widget = DataSaveWidget()
        
    def test_save_options(self):
        """测试保存选项"""
        # 测试保存选项
        self.widget.save_structures_checkbox.setChecked(False)
        self.assertFalse(self.widget.save_structures_checkbox.isChecked())
        
        self.widget.save_zip_checkbox.setChecked(True)
        self.assertTrue(self.widget.save_zip_checkbox.isChecked())
        
        self.widget.save_trajectory_checkbox.setChecked(True)
        self.assertTrue(self.widget.save_trajectory_checkbox.isChecked())
        
    def test_save_process(self):
        """测试保存过程"""
        # 设置输出路径
        self.widget.output_path_edit.setText("/tmp/test_output")
        
        # 开始保存
        self.widget.save_data()
        
        # 检查按钮状态
        self.assertFalse(self.widget.save_btn.isEnabled())
        self.assertIn("保存中", self.widget.save_status_label.text())
        
        # 等待保存完成
        QTimer.singleShot(2500, self.check_save_complete)
        
    def check_save_complete(self):
        """检查保存完成状态"""
        self.assertTrue(self.widget.save_btn.isEnabled())
        self.assertIn("已保存", self.widget.save_status_label.text())


class TestVisualization(unittest.TestCase):
    """测试可视化模块"""
    
    def setUp(self):
        self.app = QApplication.instance()
        if self.app is None:
            self.app = QApplication(sys.argv)
        self.widget = VisualizationWidget()
        
    def test_visualization_options(self):
        """测试可视化选项"""
        # 测试可视化选项
        self.widget.show_atoms_checkbox.setChecked(False)
        self.assertFalse(self.widget.show_atoms_checkbox.isChecked())
        
        self.widget.show_bonds_checkbox.setChecked(True)
        self.assertTrue(self.widget.show_bonds_checkbox.isChecked())
        
        self.widget.show_unit_cell_checkbox.setChecked(False)
        self.assertFalse(self.widget.show_unit_cell_checkbox.isChecked())
        
        self.widget.color_by_element_checkbox.setChecked(True)
        self.assertTrue(self.widget.color_by_element_checkbox.isChecked())
        
    def test_visualization_process(self):
        """测试可视化过程"""
        # 设置文件路径
        self.widget.file_path_edit.setText("/tmp/test_structure.xyz")
        
        # 生成可视化
        self.widget.generate_visualization()
        
        # 检查图形是否生成
        self.assertIsNotNone(self.widget.figure)
        self.assertIsNotNone(self.widget.canvas)


class TestMainWindow(unittest.TestCase):
    """测试主窗口"""
    
    def setUp(self):
        self.app = QApplication.instance()
        if self.app is None:
            self.app = QApplication(sys.argv)
        self.window = MainWindow()
        
    def test_window_properties(self):
        """测试窗口属性"""
        self.assertEqual(self.window.windowTitle(), "晶体生成模型GUI")
        self.assertEqual(self.window.geometry().width(), 1200)
        self.assertEqual(self.window.geometry().height(), 800)
        
    def test_tab_widget(self):
        """测试标签页"""
        # 检查标签页数量
        self.assertEqual(self.window.tab_widget.count(), 5)
        
        # 检查标签页标题
        expected_tabs = ["模型加载", "材料生成", "模型评估", "数据保存", "结果可视化"]
        for i, expected_title in enumerate(expected_tabs):
            self.assertEqual(self.window.tab_widget.tabText(i), expected_title)
            
    def test_status_bar(self):
        """测试状态栏"""
        self.assertEqual(self.window.statusBar().currentMessage(), "就绪")


def run_tests():
    """运行所有测试"""
    # 创建测试套件
    test_suite = unittest.TestSuite()
    
    # 添加测试类
    test_classes = [
        TestModelLoader,
        TestMaterialGeneration,
        TestModelEvaluation,
        TestDataSave,
        TestVisualization,
        TestMainWindow
    ]
    
    for test_class in test_classes:
        tests = unittest.TestLoader().loadTestsFromTestCase(test_class)
        test_suite.addTests(tests)
    
    # 运行测试
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(test_suite)
    
    return result.wasSuccessful()


def interactive_test():
    """交互式测试"""
    app = QApplication(sys.argv)
    
    # 创建主窗口
    window = MainWindow()
    window.show()
    
    print("GUI测试模式已启动")
    print("请手动测试各个功能模块")
    print("按Ctrl+C退出")
    
    try:
        sys.exit(app.exec_())
    except KeyboardInterrupt:
        print("\n测试结束")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--interactive":
        interactive_test()
    else:
        print("运行GUI测试...")
        success = run_tests()
        if success:
            print("\n所有测试通过!")
        else:
            print("\n部分测试失败!")
            sys.exit(1) 