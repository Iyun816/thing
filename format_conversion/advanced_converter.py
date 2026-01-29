#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
高级图片格式转换工具
支持更多自定义选项和批量处理功能
"""

import os
import sys
import json
from datetime import datetime
from PIL import Image, ImageEnhance
import argparse
from config import *

class AdvancedImageConverter:
    def __init__(self):
        self.supported_input_formats = SUPPORTED_INPUT_FORMATS
        self.output_folders = OUTPUT_FOLDERS
        self.quality_settings = QUALITY_SETTINGS
        self.verbose = VERBOSE_OUTPUT
        
        # 高级功能配置
        self.resize_options = None
        self.enhance_options = None
        self.watermark_options = None
        
        # 统计信息
        self.stats = {
            'total_files': 0,
            'success_count': 0,
            'failed_count': 0,
            'skipped_count': 0,
            'total_size_before': 0,
            'total_size_after': 0
        }

    def get_file_size(self, filepath):
        """获取文件大小（字节）"""
        try:
            return os.path.getsize(filepath)
        except:
            return 0

    def format_size(self, size_bytes):
        """格式化文件大小显示"""
        if size_bytes < 1024:
            return f"{size_bytes} B"
        elif size_bytes < 1024 * 1024:
            return f"{size_bytes / 1024:.1f} KB"
        else:
            return f"{size_bytes / (1024 * 1024):.1f} MB"

    def setup_resize_options(self):
        """设置图片缩放选项"""
        print("\n是否需要调整图片尺寸？")
        print("1. 不调整")
        print("2. 按比例缩放")
        print("3. 固定尺寸")
        print("4. 限制最大尺寸")
        
        choice = input("请选择 (1-4): ").strip()
        
        if choice == '2':
            scale = float(input("请输入缩放比例 (如 0.5 表示缩小一半): "))
            self.resize_options = {'type': 'scale', 'value': scale}
        elif choice == '3':
            width = int(input("请输入宽度: "))
            height = int(input("请输入高度: "))
            self.resize_options = {'type': 'fixed', 'width': width, 'height': height}
        elif choice == '4':
            max_size = int(input("请输入最大边长: "))
            self.resize_options = {'type': 'max', 'value': max_size}

    def setup_enhance_options(self):
        """设置图片增强选项"""
        print("\n是否需要调整图片效果？")
        enhance = input("是否调整亮度/对比度/饱和度？(y/n): ").lower().strip()
        
        if enhance in ['y', 'yes', '是']:
            brightness = float(input("亮度调整 (1.0=不变, >1.0=变亮, <1.0=变暗): ") or "1.0")
            contrast = float(input("对比度调整 (1.0=不变, >1.0=增强, <1.0=减弱): ") or "1.0")
            saturation = float(input("饱和度调整 (1.0=不变, >1.0=增强, <1.0=减弱): ") or "1.0")
            
            self.enhance_options = {
                'brightness': brightness,
                'contrast': contrast,
                'saturation': saturation
            }

    def apply_resize(self, img):
        """应用图片缩放"""
        if not self.resize_options:
            return img
        
        if self.resize_options['type'] == 'scale':
            new_width = int(img.width * self.resize_options['value'])
            new_height = int(img.height * self.resize_options['value'])
            return img.resize((new_width, new_height), Image.Resampling.LANCZOS)
        
        elif self.resize_options['type'] == 'fixed':
            return img.resize((self.resize_options['width'], self.resize_options['height']), Image.Resampling.LANCZOS)
        
        elif self.resize_options['type'] == 'max':
            max_size = self.resize_options['value']
            if max(img.width, img.height) > max_size:
                if img.width > img.height:
                    new_width = max_size
                    new_height = int(img.height * max_size / img.width)
                else:
                    new_height = max_size
                    new_width = int(img.width * max_size / img.height)
                return img.resize((new_width, new_height), Image.Resampling.LANCZOS)
        
        return img

    def apply_enhance(self, img):
        """应用图片增强"""
        if not self.enhance_options:
            return img
        
        # 亮度调整
        if self.enhance_options['brightness'] != 1.0:
            enhancer = ImageEnhance.Brightness(img)
            img = enhancer.enhance(self.enhance_options['brightness'])
        
        # 对比度调整
        if self.enhance_options['contrast'] != 1.0:
            enhancer = ImageEnhance.Contrast(img)
            img = enhancer.enhance(self.enhance_options['contrast'])
        
        # 饱和度调整
        if self.enhance_options['saturation'] != 1.0:
            enhancer = ImageEnhance.Color(img)
            img = enhancer.enhance(self.enhance_options['saturation'])
        
        return img

    def convert_image_advanced(self, input_path, output_path, target_format):
        """高级图片转换"""
        try:
            # 记录原始文件大小
            original_size = self.get_file_size(input_path)
            self.stats['total_size_before'] += original_size
            
            with Image.open(input_path) as img:
                # 应用缩放
                img = self.apply_resize(img)
                
                # 应用增强
                img = self.apply_enhance(img)
                
                # 处理颜色模式
                if target_format.lower() in ['jpg', 'jpeg'] and img.mode in ('RGBA', 'LA'):
                    background = Image.new('RGB', img.size, (255, 255, 255))
                    if img.mode == 'RGBA':
                        background.paste(img, mask=img.split()[-1])
                    else:
                        background.paste(img, mask=img.split()[-1])
                    img = background
                elif target_format.lower() == 'gif' and img.mode != 'P':
                    img = img.convert('P', palette=Image.ADAPTIVE)
                elif target_format.lower() in ['png', 'ico'] and img.mode not in ['RGBA', 'RGB']:
                    img = img.convert('RGBA')
                
                # 保存设置
                save_kwargs = {}
                if target_format.lower() in self.quality_settings:
                    save_kwargs['quality'] = self.quality_settings[target_format.lower()]
                    save_kwargs['optimize'] = True
                
                if target_format.lower() == 'png':
                    save_kwargs['optimize'] = True
                elif target_format.lower() == 'webp':
                    save_kwargs['method'] = 6
                
                # 保存图片
                img.save(output_path, format=target_format.upper(), **save_kwargs)
                
                # 记录转换后文件大小
                new_size = self.get_file_size(output_path)
                self.stats['total_size_after'] += new_size
                
                if self.verbose:
                    compression_ratio = (1 - new_size / original_size) * 100 if original_size > 0 else 0
                    size_info = f"({self.format_size(original_size)} -> {self.format_size(new_size)}, "
                    size_info += f"压缩率: {compression_ratio:.1f}%)"
                    return True, size_info
                
                return True, ""
                
        except Exception as e:
            return False, str(e)

    def show_advanced_menu(self):
        """显示高级选项菜单"""
        print("\n" + "="*60)
        print("              高级图片格式转换工具")
        print("="*60)
        
        # 显示当前设置
        print("当前设置：")
        print(f"  输入文件夹: {INPUT_FOLDER}")
        print(f"  详细输出: {'开启' if self.verbose else '关闭'}")
        
        # 高级选项设置
        print("\n高级选项设置：")
        self.setup_resize_options()
        self.setup_enhance_options()
        
        # 选择输出格式
        formats = ['jpg', 'png', 'webp', 'bmp', 'tiff', 'gif', 'ico']
        print(f"\n请选择目标格式：")
        for i, fmt in enumerate(formats, 1):
            print(f"{i}. {fmt.upper()}")
        
        while True:
            try:
                choice = int(input(f"请输入选项编号 (1-{len(formats)}): "))
                if 1 <= choice <= len(formats):
                    return formats[choice - 1]
                else:
                    print("无效选择，请重新输入！")
            except ValueError:
                print("请输入有效的数字！")

    def create_timestamp_folder(self, base_dir):
        """创建时间戳文件夹"""
        timestamp = datetime.now().strftime(TIMESTAMP_FORMAT)
        output_dir = os.path.join(base_dir, f"{OUTPUT_FOLDER_PREFIX}{timestamp}")
        
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        return output_dir

    def save_conversion_log(self, output_dir, target_format):
        """保存转换日志"""
        log_data = {
            'conversion_time': datetime.now().isoformat(),
            'target_format': target_format,
            'settings': {
                'resize_options': self.resize_options,
                'enhance_options': self.enhance_options,
                'quality_settings': self.quality_settings
            },
            'statistics': self.stats
        }
        
        log_file = os.path.join(output_dir, 'conversion_log.json')
        with open(log_file, 'w', encoding='utf-8') as f:
            json.dump(log_data, f, ensure_ascii=False, indent=2)

    def run_advanced(self):
        """运行高级转换"""
        # 获取图片文件
        if not os.path.exists(INPUT_FOLDER):
            print(f"错误：找不到 {INPUT_FOLDER} 文件夹")
            return
        
        image_files = []
        for filename in os.listdir(INPUT_FOLDER):
            file_path = os.path.join(INPUT_FOLDER, filename)
            if os.path.isfile(file_path):
                _, ext = os.path.splitext(filename.lower())
                if ext in self.supported_input_formats:
                    image_files.append(filename)
        
        if not image_files:
            print(f"在 {INPUT_FOLDER} 文件夹中没有找到支持的图片文件！")
            return
        
        self.stats['total_files'] = len(image_files)
        print(f"找到 {len(image_files)} 个图片文件")
        
        # 显示高级菜单并获取设置
        target_format = self.show_advanced_menu()
        
        # 创建输出文件夹
        base_output_dir = self.output_folders.get(target_format, target_format)
        output_dir = self.create_timestamp_folder(base_output_dir)
        
        print(f"\n开始高级转换...")
        print(f"目标格式: {target_format.upper()}")
        print(f"输出文件夹: {output_dir}")
        print("-" * 60)
        
        # 批量转换
        for i, filename in enumerate(image_files, 1):
            input_path = os.path.join(INPUT_FOLDER, filename)
            name_without_ext = os.path.splitext(filename)[0]
            output_filename = f"{name_without_ext}.{target_format}"
            output_path = os.path.join(output_dir, output_filename)
            
            print(f"[{i:3d}/{len(image_files)}] {filename} -> {output_filename}", end=" ... ")
            
            success, info = self.convert_image_advanced(input_path, output_path, target_format)
            
            if success:
                print(f"成功 {info}")
                self.stats['success_count'] += 1
            else:
                print(f"失败: {info}")
                self.stats['failed_count'] += 1
        
        # 保存转换日志
        self.save_conversion_log(output_dir, target_format)
        
        # 显示统计结果
        self.show_statistics(output_dir)

    def show_statistics(self, output_dir):
        """显示转换统计"""
        print("-" * 60)
        print("转换完成！统计信息：")
        print(f"  总文件数: {self.stats['total_files']}")
        print(f"  成功转换: {self.stats['success_count']}")
        print(f"  转换失败: {self.stats['failed_count']}")
        
        if self.stats['total_size_before'] > 0:
            compression_ratio = (1 - self.stats['total_size_after'] / self.stats['total_size_before']) * 100
            print(f"  原始总大小: {self.format_size(self.stats['total_size_before'])}")
            print(f"  转换后总大小: {self.format_size(self.stats['total_size_after'])}")
            print(f"  整体压缩率: {compression_ratio:.1f}%")
        
        print(f"  输出位置: {os.path.abspath(output_dir)}")
        print(f"  转换日志: {os.path.join(output_dir, 'conversion_log.json')}")

def main():
    """主函数"""
    try:
        converter = AdvancedImageConverter()
        converter.run_advanced()
    except KeyboardInterrupt:
        print("\n\n程序被用户中断")
    except Exception as e:
        print(f"\n程序运行出错：{str(e)}")
    finally:
        input("\n按回车键退出...")

if __name__ == "__main__":
    main()