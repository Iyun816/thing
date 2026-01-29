@echo off
chcp 65001 >nul
title 图片格式转换工具

echo 正在检查Python环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误：未找到Python环境！
    echo 请先安装Python 3.6或更高版本
    pause
    exit /b 1
)

echo 正在检查依赖库...
python -c "import PIL" >nul 2>&1
if errorlevel 1 (
    echo 正在安装依赖库...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo 依赖库安装失败！
        pause
        exit /b 1
    )
)

echo 启动图片转换工具...
echo.
python image_converter.py

pause