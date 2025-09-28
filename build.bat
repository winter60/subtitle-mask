@echo off
echo 正在构建字幕遮罩程序...

REM 安装依赖
echo 安装依赖包...
pip install PyQt5 pyinstaller

REM 清理之前的构建
echo 清理旧文件...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
if exist __pycache__ rmdir /s /q __pycache__

REM 使用PyInstaller打包
echo 开始打包...
pyinstaller --onefile --windowed --name SubtitleMask main.py

echo.
echo 构建完成！程序位于 dist\SubtitleMask.exe
echo.
pause