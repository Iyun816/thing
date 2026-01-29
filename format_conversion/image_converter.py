#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
图片格式转换工具
支持批量转换img文件夹中的所有图片到指定格式
"""

import os
import sys
from datetime import datetime
from PIL import Image
import argparse

class ImageConverter:
    def __init__(self):
        # 支持的输入格式
        self.supported_input_formats = {
            '.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff', '.tif', 
            '.webp', '.ico', '.ppm', '.pgm', '.pbm', '.pnm'
        }
        
        # 支持的输出格式及其配置
        self.supported_output_formats = {
            'jpg': {'ext': '.jpg', 'mode': 'RGB', 'quality': 95},
            'jpeg': {'ext': '.jpeg', 'mode': 'RGB', 'quality': 95},
            'png': {'ext': '.png', 'mode': 'RGBA', 'quality': None},
            'webp': {'ext': '.webp', 'mode': 'RGB', 'quality': 90},
            'bmp': {'ext': '.bmp', 'mode': 'RGB', 'quality': None},
            'tiff': {'ext': '.tiff', 'mode': 'RGB', 'quality': None},
            'gif': {'ext': '.gif', 'mode': 'P', 'quality': None},
            'ico': {'ext': '.ico', 'mode': 'RGBA', 'quality': None}
        }
        
        self.input_dir = 'img'
        self.base_output_dirs = {
            'jpg': 'jpg',
            'jpeg': 'jpg', 
            'png': 'png',
            'webp': 'webp',
            'bmp': 'jpg',
            'tiff': 'jpg',
            'gif': 'png',
            'ico': 'png'
        }

    def get_image_files(self):
        """获取img文件夹中的所有图片文件"""
        if not os.path.exists(self.input_dir):
            print(f"错误：找不到 {self.input_dir} 文件夹")
            return []
        
        image_files = []
        for filename in os.listdir(self.input_dir):
            file_path = os.path.join(self.input_dir, filename)
            if os.path.isfile(file_path):
                _, ext = os.path.splitext(filename.lower())
                if ext in self.supported_input_formats:
                    image_files.append(filename)
        
        return image_files

    def create_timestamp_folder(self, base_dir):
        """创建带时间戳的输出文件夹"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_dir = os.path.join(base_dir, f"converted_{timestamp}")
        
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        return output_dir

    def convert_image(self, input_path, output_path, target_format):
        """转换单个图片"""
        try:
            with Image.open(input_path) as img:
                format_config = self.supported_output_formats[target_format.lower()]
                
                # 处理透明度
                if format_config['mode'] == 'RGB' and img.mode in ('RGBA', 'LA'):
                    # 创建白色背景
                    background = Image.new('RGB', img.size, (255, 255, 255))
                    if img.mode == 'RGBA':
                        background.paste(img, mask=img.split()[-1])
                    else:
                        background.paste(img, mask=img.split()[-1])
                    img = background
                elif format_config['mode'] == 'P' and img.mode != 'P':
                    # 转换为调色板模式（用于GIF）
                    img = img.convert('P', palette=Image.ADAPTIVE)
                elif format_config['mode'] != img.mode:
                    img = img.convert(format_config['mode'])
                
                # 保存图片
                save_kwargs = {}
                if format_config['quality'] is not None:
                    save_kwargs['quality'] = format_config['quality']
                    save_kwargs['optimize'] = True
                
                if target_format.lower() == 'png':
                    save_kwargs['optimize'] = True
                elif target_format.lower() == 'webp':
                    save_kwargs['method'] = 6  # 最佳压缩
                
                img.save(output_path, format=target_format.upper(), **save_kwargs)
                return True
                
        except Exception as e:
            print(f"转换失败 {input_path}: {str(e)}")
            return False

    def show_format_menu(self):
        """显示格式选择菜单"""
        print("\n" + "="*50)
        print("           图片格式转换工具")
        print("="*50)
        print("请选择要转换的目标格式：")
        print()
        
        formats = list(self.supported_output_formats.keys())
        for i, fmt in enumerate(formats, 1):
            description = {
                'jpg': 'JPEG格式 - 适合照片，文件小',
                'jpeg': 'JPEG格式 - 适合照片，文件小',
                'png': 'PNG格式 - 支持透明，无损压缩',
                'webp': 'WebP格式 - 现代格式，压缩率高',
                'bmp': 'BMP格式 - 无压缩，文件大',
                'tiff': 'TIFF格式 - 专业用途，支持多页',
                'gif': 'GIF格式 - 支持动画，256色',
                'ico': 'ICO格式 - 图标文件'
            }
            print(f"{i:2d}. {fmt.upper():4s} - {description.get(fmt, '')}")
        
        print()
        while True:
            try:
                choice = input("请输入选项编号 (1-{}): ".format(len(formats)))
                choice_num = int(choice)
                if 1 <= choice_num <= len(formats):
                    return formats[choice_num - 1]
                else:
                    print("无效选择，请重新输入！")
            except ValueError:
                print("请输入有效的数字！")

    def run(self):
        """运行转换程序"""
        print("正在扫描图片文件...")
        image_files = self.get_image_files()
        
        if not image_files:
            print("在img文件夹中没有找到支持的图片文件！")
            print(f"支持的格式：{', '.join(self.supported_input_formats)}")
            return
        
        print(f"找到 {len(image_files)} 个图片文件")
        
        # 显示找到的文件
        print("\n找到的图片文件：")
        for i, filename in enumerate(image_files[:10], 1):  # 只显示前10个
            print(f"  {i}. {filename}")
        if len(image_files) > 10:
            print(f"  ... 还有 {len(image_files) - 10} 个文件")
        
        # 选择目标格式
        target_format = self.show_format_menu()
        
        # 创建输出文件夹
        base_output_dir = self.base_output_dirs[target_format]
        output_dir = self.create_timestamp_folder(base_output_dir)
        
        print(f"\n开始转换为 {target_format.upper()} 格式...")
        print(f"输出文件夹：{output_dir}")
        print("-" * 50)
        
        # 批量转换
        success_count = 0
        failed_count = 0
        
        for i, filename in enumerate(image_files, 1):
            input_path = os.path.join(self.input_dir, filename)
            name_without_ext = os.path.splitext(filename)[0]
            output_filename = f"{name_without_ext}{self.supported_output_formats[target_format]['ext']}"
            output_path = os.path.join(output_dir, output_filename)
            
            print(f"[{i:3d}/{len(image_files)}] 转换 {filename} -> {output_filename}", end=" ... ")
            
            if self.convert_image(input_path, output_path, target_format):
                print("成功")
                success_count += 1
            else:
                print("失败")
                failed_count += 1
        
        # 显示结果
        print("-" * 50)
        print(f"转换完成！")
        print(f"成功：{success_count} 个文件")
        print(f"失败：{failed_count} 个文件")
        print(f"输出位置：{output_dir}")
        
        if success_count > 0:
            print(f"\n所有转换后的图片已保存到：{os.path.abspath(output_dir)}")

def main():
    """主函数"""
    try:
        converter = ImageConverter()
        converter.run()
    except KeyboardInterrupt:
        print("\n\n程序被用户中断")
    except Exception as e:
        print(f"\n程序运行出错：{str(e)}")
    finally:
        input("\n按回车键退出...")

if __name__ == "__main__":
    main()