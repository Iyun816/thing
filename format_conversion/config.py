#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
图片转换工具配置文件
用户可以在这里修改默认设置
"""

# 输入文件夹路径
INPUT_FOLDER = 'img'

# 输出文件夹映射（格式 -> 文件夹名）
OUTPUT_FOLDERS = {
    'jpg': 'jpg',
    'jpeg': 'jpg', 
    'png': 'png',
    'webp': 'webp',
    'bmp': 'jpg',
    'tiff': 'jpg',
    'gif': 'png',
    'ico': 'png'
}

# 图片质量设置
QUALITY_SETTINGS = {
    'jpg': 95,      # JPG质量 (1-100)
    'jpeg': 95,     # JPEG质量 (1-100)
    'webp': 90,     # WebP质量 (1-100)
}

# 是否显示详细转换信息
VERBOSE_OUTPUT = True

# 是否在转换完成后自动打开输出文件夹
AUTO_OPEN_FOLDER = False

# 支持的输入格式（可以添加更多格式）
SUPPORTED_INPUT_FORMATS = {
    '.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff', '.tif', 
    '.webp', '.ico', '.ppm', '.pgm', '.pbm', '.pnm'
}

# 时间戳格式
TIMESTAMP_FORMAT = "%Y%m%d_%H%M%S"

# 输出文件夹前缀
OUTPUT_FOLDER_PREFIX = "converted_"