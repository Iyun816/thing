@echo off
chcp 65001 >nul
title 图片格式转换工具 - 安装脚本

echo.
echo ================================================
echo           图片格式转换工具 - 安装向导
echo ================================================
echo.

echo [1/4] 检查Python环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo ✗ 未找到Python环境！
    echo.
    echo 请先安装Python 3.6或更高版本：
    echo 1. 访问 https://www.python.org/downloads/
    echo 2. 下载并安装最新版本的Python
    echo 3. 安装时记得勾选 "Add Python to PATH"
    echo.
    pause
    exit /b 1
) else (
    for /f "tokens=2" %%i in ('python --version 2^>^&1') do echo ✓ Python版本: %%i
)

echo.
echo [2/4] 检查pip工具...
pip --version >nul 2>&1
if errorlevel 1 (
    echo ✗ 未找到pip工具！
    echo 请重新安装Python并确保包含pip
    pause
    exit /b 1
) else (
    echo ✓ pip工具正常
)

echo.
echo [3/4] 安装依赖库...
echo 正在安装Pillow库，请稍候...
pip install -r requirements.txt
if errorlevel 1 (
    echo ✗ 依赖库安装失败！
    echo 请检查网络连接或尝试使用国内镜像：
    echo pip install -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements.txt
    pause
    exit /b 1
) else (
    echo ✓ 依赖库安装成功
)

echo.
echo [4/4] 创建必要文件夹...
if not exist "img" (
    mkdir img
    echo ✓ 创建img文件夹
) else (
    echo ✓ img文件夹已存在
)

if not exist "jpg" mkdir jpg
if not exist "png" mkdir png  
if not exist "webp" mkdir webp

echo ✓ 输出文件夹准备完成

echo.
echo ================================================
echo                安装完成！
echo ================================================
echo.
echo 使用方法：
echo 1. 将要转换的图片放入 img 文件夹
echo 2. 双击运行 run_converter.bat
echo 3. 按提示选择转换格式
echo.
echo 或者运行 test_converter.py 进行功能测试
echo.

pause