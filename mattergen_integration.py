"""
MatterGen模型集成示例
展示如何将真正的MatterGen模型集成到GUI中
"""

import os
import json
import subprocess
import tempfile
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import numpy as np

class MatterGenIntegration:
    """MatterGen模型集成类"""
    
    def __init__(self):
        self.model_loaded = False
        self.current_model = None
        self.output_dir = None
        
    def load_model(self, model_name: str, model_path: Optional[str] = None) -> bool:
        """
        加载MatterGen模型
        
        Args:
            model_name: 模型名称
            model_path: 本地模型路径（可选）
            
        Returns:
            bool: 加载是否成功
        """
        try:
            if model_path:
                # 加载本地模型
                self.current_model = {
                    "type": "local",
                    "path": model_path,
                    "name": Path(model_path).stem
                }
            else:
                # 加载预训练模型
                self.current_model = {
                    "type": "pretrained",
                    "name": model_name
                }
            
            self.model_loaded = True
            return True
            
        except Exception as e:
            print(f"模型加载失败: {e}")
            return False
    
    def generate_materials(self, 
                          output_path: str,
                          batch_size: int = 16,
                          num_batches: int = 1,
                          properties_to_condition_on: Optional[Dict] = None,
                          diffusion_guidance_factor: float = 0.0) -> bool:
        """
        生成材料结构
        
        Args:
            output_path: 输出路径
            batch_size: 批量大小
            num_batches: 批量数量
            properties_to_condition_on: 条件属性
            diffusion_guidance_factor: 扩散引导因子
            
        Returns:
            bool: 生成是否成功
        """
        if not self.model_loaded:
            print("错误: 模型未加载")
            return False
        
        try:
            # 构建命令
            cmd = [
                "mattergen-generate",
                output_path,
                "--pretrained-name", self.current_model["name"],
                "--batch_size", str(batch_size),
                "--num_batches", str(num_batches)
            ]
            
            # 添加条件生成参数
            if properties_to_condition_on:
                cmd.extend([
                    "--properties_to_condition_on", 
                    json.dumps(properties_to_condition_on)
                ])
                
                if diffusion_guidance_factor > 0:
                    cmd.extend([
                        "--diffusion_guidance_factor", 
                        str(diffusion_guidance_factor)
                    ])
            
            # 执行命令
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                print("材料生成成功!")
                return True
            else:
                print(f"材料生成失败: {result.stderr}")
                return False
                
        except Exception as e:
            print(f"材料生成异常: {e}")
            return False
    
    def evaluate_structures(self,
                           structures_path: str,
                           relax: bool = True,
                           structure_matcher: str = "disordered",
                           energies_path: Optional[str] = None,
                           save_as: str = "metrics.json") -> bool:
        """
        评估结构
        
        Args:
            structures_path: 结构文件路径
            relax: 是否进行结构弛豫
            structure_matcher: 结构匹配器类型
            energies_path: 能量文件路径
            save_as: 保存文件名
            
        Returns:
            bool: 评估是否成功
        """
        try:
            # 构建命令
            cmd = [
                "mattergen-evaluate",
                "--structures_path", structures_path,
                "--relax", str(relax).lower(),
                "--structure_matcher", structure_matcher,
                "--save_as", save_as
            ]
            
            # 添加能量文件路径
            if energies_path:
                cmd.extend(["--energies_path", energies_path])
                cmd.extend(["--relax", "false"])
            
            # 执行命令
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                print("结构评估成功!")
                return True
            else:
                print(f"结构评估失败: {result.stderr}")
                return False
                
        except Exception as e:
            print(f"结构评估异常: {e}")
            return False
    
    def get_generation_progress(self) -> Tuple[int, str]:
        """
        获取生成进度
        
        Returns:
            Tuple[int, str]: (进度百分比, 状态消息)
        """
        # 这里应该实现真正的进度监控
        # 可以通过监控输出文件或日志来实现
        return 0, "准备中"
    
    def get_evaluation_results(self, metrics_file: str) -> Dict:
        """
        获取评估结果
        
        Args:
            metrics_file: 评估结果文件路径
            
        Returns:
            Dict: 评估结果
        """
        try:
            with open(metrics_file, 'r') as f:
                results = json.load(f)
            return results
        except Exception as e:
            print(f"读取评估结果失败: {e}")
            return {}
    
    def validate_condition_properties(self, properties: Dict) -> Tuple[bool, str]:
        """
        验证条件属性
        
        Args:
            properties: 条件属性字典
            
        Returns:
            Tuple[bool, str]: (是否有效, 错误消息)
        """
        valid_properties = [
            "dft_mag_density",
            "dft_band_gap", 
            "ml_bulk_modulus",
            "hhi_score",
            "energy_above_hull",
            "chemical_system",
            "space_group"
        ]
        
        for key in properties.keys():
            if key not in valid_properties:
                return False, f"不支持的条件属性: {key}"
        
        return True, "条件属性有效"
    
    def create_sample_structures(self, output_path: str, num_structures: int = 5) -> bool:
        """
        创建示例结构文件（用于演示）
        
        Args:
            output_path: 输出路径
            num_structures: 结构数量
            
        Returns:
            bool: 是否成功
        """
        try:
            os.makedirs(output_path, exist_ok=True)
            
            for i in range(num_structures):
                # 创建示例.xyz文件
                xyz_content = f"""3
Structure {i+1}
C 0.0 0.0 0.0
O 1.2 0.0 0.0
H 0.0 1.0 0.0
"""
                with open(os.path.join(output_path, f"structure_{i+1}.xyz"), 'w') as f:
                    f.write(xyz_content)
            
            print(f"创建了 {num_structures} 个示例结构文件")
            return True
            
        except Exception as e:
            print(f"创建示例结构失败: {e}")
            return False
    
    def visualize_structure(self, structure_file: str, output_image: str) -> bool:
        """
        可视化结构（示例实现）
        
        Args:
            structure_file: 结构文件路径
            output_image: 输出图像路径
            
        Returns:
            bool: 是否成功
        """
        try:
            # 这里应该使用真正的结构可视化库
            # 例如: ase, pymatgen, ovito等
            
            # 示例实现：创建简单的可视化
            import matplotlib.pyplot as plt
            from matplotlib.patches import Circle
            
            fig, ax = plt.subplots(figsize=(8, 6))
            
            # 模拟原子位置
            atoms = np.random.rand(10, 2) * 10
            
            for i, (x, y) in enumerate(atoms):
                color = plt.cm.viridis(i / len(atoms))
                circle = Circle((x, y), 0.3, color=color, alpha=0.7)
                ax.add_patch(circle)
                ax.text(x, y, f'Atom{i+1}', ha='center', va='center', fontsize=8)
            
            ax.set_xlim(0, 10)
            ax.set_ylim(0, 10)
            ax.set_aspect('equal')
            ax.set_title('Crystal Structure Visualization')
            ax.set_xlabel('X (Å)')
            ax.set_ylabel('Y (Å)')
            
            plt.savefig(output_image, dpi=300, bbox_inches='tight')
            plt.close()
            
            print(f"结构可视化已保存到: {output_image}")
            return True
            
        except Exception as e:
            print(f"结构可视化失败: {e}")
            return False


# 使用示例
def example_usage():
    """使用示例"""
    integration = MatterGenIntegration()
    
    # 1. 加载模型
    print("1. 加载模型...")
    success = integration.load_model("mattergen_base")
    if not success:
        print("模型加载失败")
        return
    
    # 2. 创建示例结构
    print("\n2. 创建示例结构...")
    temp_dir = tempfile.mkdtemp()
    integration.create_sample_structures(temp_dir, 3)
    
    # 3. 生成材料
    print("\n3. 生成材料...")
    output_dir = os.path.join(temp_dir, "generated")
    success = integration.generate_materials(
        output_dir,
        batch_size=4,
        num_batches=1,
        properties_to_condition_on={"dft_mag_density": 0.15},
        diffusion_guidance_factor=2.0
    )
    
    # 4. 评估结构
    print("\n4. 评估结构...")
    success = integration.evaluate_structures(
        temp_dir,
        relax=True,
        structure_matcher="disordered",
        save_as=os.path.join(temp_dir, "metrics.json")
    )
    
    # 5. 可视化结构
    print("\n5. 可视化结构...")
    structure_file = os.path.join(temp_dir, "structure_1.xyz")
    if os.path.exists(structure_file):
        integration.visualize_structure(
            structure_file,
            os.path.join(temp_dir, "visualization.png")
        )
    
    print(f"\n示例完成! 临时文件保存在: {temp_dir}")


if __name__ == "__main__":
    example_usage() 