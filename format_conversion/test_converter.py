#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
图片转换工具测试脚本
用于验证程序功能是否正常
"""

import os
import sys
from PIL import Image
import tempfile
import shutil

def create_test_images():
    """创建测试图片"""
    print("正在创建测试图片...")
    
    # 确保img文件夹存在
    if not os.path.exists('img'):
        os.makedirs('img')
    
    # 创建不同格式的测试图片
    test_images = [
        ('test_rgb.png', 'RGB', (255, 0, 0)),      # 红色PNG
        ('test_rgba.png', 'RGBA', (0, 255, 0, 128)), # 半透明绿色PNG
        ('test_jpg.jpg', 'RGB', (0, 0, 255)),      # 蓝色JPG
        ('test_bmp.bmp', 'RGB', (255, 255, 0)),    # 黄色BMP
    ]
    
    for filename, mode, color in test_images:
        img_path = os.path.join('img', filename)
        
        # 创建100x100的测试图片
        if mode == 'RGBA':
            img = Image.new(mode, (100, 100), color)
        else:
            img = Image.new(mode, (100, 100), color)
        
        img.save(img_path)
        print(f"  创建: {filename}")
    
    print(f"测试图片已创建在 img 文件夹中")

def check_dependencies():
    """检查依赖库"""
    print("检查依赖库...")
    
    try:
        import PIL
        print(f"  ✓ Pillow 版本: {PIL.__version__}")
        return True
    except ImportError:
        print("  ✗ 未找到 Pillow 库")
        print("  请运行: pip install -r requirements.txt")
        return False

def check_folders():
    """检查文件夹结构"""
    print("检查文件夹结构...")
    
    required_files = ['image_converter.py', 'requirements.txt', 'config.py']
    missing_files = []
    
    for file in required_files:
        if os.path.exists(file):
            print(f"  ✓ {file}")
        else:
            print(f"  ✗ {file}")
            missing_files.append(file)
    
    if missing_files:
        print(f"缺少文件: {', '.join(missing_files)}")
        return False
    
    return True

def run_basic_test():
    """运行基本功能测试"""
    print("运行基本功能测试...")
    
    try:
        # 导入主程序
        from image_converter import ImageConverter
        
        converter = ImageConverter()
        
        # 测试获取图片文件
        image_files = converter.get_image_files()
        print(f"  找到 {len(image_files)} 个图片文件")
        
        if image_files:
            print("  图片文件列表:")
            for img in image_files:
                print(f"    - {img}")
        
        # 测试支持的格式
        print(f"  支持的输入格式: {len(converter.supported_input_formats)} 种")
        print(f"  支持的输出格式: {len(converter.supported_output_formats)} 种")
        
        return True
        
    except Exception as e:
        print(f"  ✗ 测试失败: {str(e)}")
        return False

def main():
    """主测试函数"""
    print("=" * 50)
    print("         图片转换工具 - 测试脚本")
    print("=" * 50)
    print()
    
    # 检查依赖
    if not check_dependencies():
        return False
    
    print()
    
    # 检查文件
    if not check_folders():
        return False
    
    print()
    
    # 询问是否创建测试图片
    create_test = input("是否创建测试图片？(y/n): ").lower().strip()
    if create_test in ['y', 'yes', '是', '']:
        create_test_images()
        print()
    
    # 运行基本测试
    if run_basic_test():
        print()
        print("✓ 所有测试通过！")
        print("你现在可以运行 run_converter.bat 或 python image_converter.py")
        return True
    else:
        print()
        print("✗ 测试失败，请检查错误信息")
        return False

if __name__ == "__main__":
    try:
        success = main()
        if not success:
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n测试被用户中断")
    except Exception as e:
        print(f"\n测试过程中出现错误: {str(e)}")
    finally:
        input("\n按回车键退出...")