#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
一体化繁体转简体汉化脚本
功能：Game.locres(繁体) -> Game.locres(简体)
流程：locres -> csv -> 繁简转换 -> locres
"""

import os
import subprocess
import pandas as pd
from datetime import datetime
import sys

try:
    import opencc
except ImportError:
    print("错误：未安装 opencc-python-reimplemented")
    print("请运行：pip install opencc-python-reimplemented")
    sys.exit(1)

# 配置路径
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# 工具路径（使用NEW_DATA目录内的工具）
UNREAL_LOCRES_EXE = os.path.join(SCRIPT_DIR, "UnrealLocres-master", "UnrealLocres.exe")

# 输入输出路径
INPUT_LOCRES = os.path.join(SCRIPT_DIR, "TL", "Content", "Localization", "Game", "zh-Hant", "Game.locres")  # 繁体locres文件

# 生成带时间戳的输出文件名
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
OUTPUT_LOCRES = os.path.join(SCRIPT_DIR, "Content", "Localization", "Game", "zh-Hant", f"Game_{timestamp}.locres")  # 简体locres文件

# 临时文件路径
TEMP_DIR = os.path.join(SCRIPT_DIR, "temp")
TEMP_CSV_TRADITIONAL = os.path.join(TEMP_DIR, f"traditional_{timestamp}.csv")
TEMP_CSV_SIMPLIFIED = os.path.join(TEMP_DIR, f"simplified_{timestamp}.csv")

def ensure_directories():
    """确保必要的目录存在"""
    dirs = [
        os.path.join(SCRIPT_DIR, "Content", "Localization", "Game", "zh-Hant"),
        TEMP_DIR
    ]
    for dir_path in dirs:
        os.makedirs(dir_path, exist_ok=True)

def step1_locres_to_csv():
    """步骤1：将繁体locres转换为csv"""
    print("步骤1：导出 locres -> csv")

    if not os.path.exists(INPUT_LOCRES):
        print(f"错误：找不到输入文件 {INPUT_LOCRES}")
        print("请将繁体中文的 Game.locres 文件放到 NEW_DATA/TL/Content/Localization/Game/zh-Hant/ 目录下")
        return False

    if not os.path.exists(UNREAL_LOCRES_EXE):
        print(f"错误：找不到 UnrealLocres.exe: {UNREAL_LOCRES_EXE}")
        return False

    # 构建导出命令
    command = [UNREAL_LOCRES_EXE, "export", INPUT_LOCRES, "-o", TEMP_CSV_TRADITIONAL]

    try:
        subprocess.run(command, check=True, capture_output=True, text=True)
        print(f"✓ 成功导出到: {TEMP_CSV_TRADITIONAL}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ 导出失败: {e}")
        return False

def step2_traditional_to_simplified():
    """步骤2：繁体csv转简体csv"""
    print("步骤2：繁体转简体")

    if not os.path.exists(TEMP_CSV_TRADITIONAL):
        print(f"错误：找不到临时CSV文件: {TEMP_CSV_TRADITIONAL}")
        return False

    try:
        # 初始化繁简转换器
        converter = opencc.OpenCC('t2s')  # 繁体转简体

        # 读取CSV文件
        df = pd.read_csv(TEMP_CSV_TRADITIONAL, encoding='utf-8')
        print(f"✓ 读取CSV文件，共 {len(df)} 行")

        # 检查必要的列
        if 'source' not in df.columns:
            print("错误：CSV文件中没有找到 'source' 列")
            return False
        if 'target' not in df.columns:
            print("错误：CSV文件中没有找到 'target' 列")
            return False

        # 将source列的繁体文本转换为简体，写入target列
        print("正在进行繁简转换...")
        def convert_text(x):
            # 如果是空值或NaN，返回空字符串
            if pd.isna(x) or x == '' or str(x).strip() == '':
                return ''
            # 转换繁体文本为简体
            return converter.convert(str(x))

        df['target'] = df['source'].apply(convert_text)

        # 保存简体CSV
        df.to_csv(TEMP_CSV_SIMPLIFIED, index=False, encoding='utf-8')
        print(f"✓ 繁简转换完成，保存到: {TEMP_CSV_SIMPLIFIED}")
        return True

    except Exception as e:
        print(f"✗ 繁简转换失败: {e}")
        return False

def step3_csv_to_locres():
    """步骤3：将简体csv转换回locres"""
    print("步骤3：导入 csv -> locres")

    if not os.path.exists(TEMP_CSV_SIMPLIFIED):
        print(f"错误：找不到简体CSV文件: {TEMP_CSV_SIMPLIFIED}")
        return False

    # 构建导入命令
    command = [
        UNREAL_LOCRES_EXE, "import",
        INPUT_LOCRES,  # 原始locres作为模板
        TEMP_CSV_SIMPLIFIED,  # 简体翻译文件
        "-f", "csv",
        "-o", OUTPUT_LOCRES
    ]

    try:
        subprocess.run(command, check=True, capture_output=True, text=True)
        print(f"✓ 成功生成简体locres: {OUTPUT_LOCRES}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ 导入失败: {e}")
        return False

def show_temp_files():
    """显示临时文件位置"""
    print("临时文件保存位置：")
    if os.path.exists(TEMP_CSV_TRADITIONAL):
        print(f"  繁体CSV: {TEMP_CSV_TRADITIONAL}")
    if os.path.exists(TEMP_CSV_SIMPLIFIED):
        print(f"  简体CSV: {TEMP_CSV_SIMPLIFIED}")
    print("  (临时文件已保留，可用于调试检查)")

def main():
    """主函数"""
    print("="*60)
    print("繁体转简体游戏本地化自动化工具")
    print("="*60)
    print(f"输入: {INPUT_LOCRES}")
    print(f"输出: {OUTPUT_LOCRES}")
    print("-"*60)

    # 确保目录存在
    ensure_directories()

    # 执行三个步骤
    success = True
    success &= step1_locres_to_csv()
    if success:
        success &= step2_traditional_to_simplified()
    if success:
        success &= step3_csv_to_locres()

    # 显示临时文件位置
    if success:
        print("-"*60)
        print("🎉 转换完成！")
        print(f"简体中文locres文件已生成: {OUTPUT_LOCRES}")
        print("-"*60)
        show_temp_files()
    else:
        print("-"*60)
        print("❌ 转换失败，请检查错误信息")
        print("-"*60)
        show_temp_files()

    print("="*60)

if __name__ == "__main__":
    main()