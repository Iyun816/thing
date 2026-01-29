@echo off
chcp 65001 >nul
title 图片格式转换工具 - GUI版本

echo 正在启动图形界面版本...
echo.

echo 检查Python环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误：未找到Python环境！
    echo 请先运行 install.bat 安装环境
    pause
    exit /b 1
)

echo 检查依赖库...
python -c "import PIL, tkinter" >nul 2>&1
if errorlevel 1 (
    echo 正在安装依赖库...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo 依赖库安装失败！
        pause
        exit /b 1
    )
)

echo 启动GUI界面...
python gui_converter.py

if errorlevel 1 (
    echo.
    echo GUI启动失败，可能是缺少tkinter支持
    echo 正在启动命令行版本...
    echo.
    python image_converter.py
)

pause