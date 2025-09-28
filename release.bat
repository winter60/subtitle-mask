@echo off
setlocal enabledelayedexpansion

echo ===================================
echo    字幕遮罩工具 - 发布脚本
echo ===================================
echo.

REM 检查版本参数
if "%1"=="" (
    echo 请输入版本号，例如: release.bat v1.0.0
    exit /b 1
)

set VERSION=%1

echo 准备发布版本: %VERSION%
echo.

REM 清理旧的构建
echo [1/5] 清理旧文件...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist

REM 构建exe
echo [2/5] 构建可执行文件...
pyinstaller --onefile --windowed --name SubtitleMask --icon=icon.ico main.py
if errorlevel 1 (
    echo 构建失败！
    exit /b 1
)

REM 创建发布目录
echo [3/5] 创建发布包...
set RELEASE_DIR=subtitle-mask-%VERSION%
mkdir %RELEASE_DIR%

REM 复制文件
copy dist\SubtitleMask.exe %RELEASE_DIR%\
copy README.md %RELEASE_DIR%\
copy LICENSE %RELEASE_DIR%\

REM 创建便携版配置说明
echo # 便携版使用说明 > %RELEASE_DIR%\portable.txt
echo. >> %RELEASE_DIR%\portable.txt
echo 本程序为便携版，无需安装，直接运行 SubtitleMask.exe 即可。 >> %RELEASE_DIR%\portable.txt
echo 配置文件将保存在用户目录：~/.subtitle_mask/config.json >> %RELEASE_DIR%\portable.txt

REM 创建zip包
echo [4/5] 打包文件...
powershell Compress-Archive -Path %RELEASE_DIR%\* -DestinationPath subtitle-mask-%VERSION%-windows.zip -Force

REM 计算文件哈希
echo [5/5] 计算文件哈希...
certutil -hashfile subtitle-mask-%VERSION%-windows.zip SHA256 > hash.txt

echo.
echo ===================================
echo    发布包创建成功！
echo ===================================
echo.
echo 文件列表：
echo - subtitle-mask-%VERSION%-windows.zip （发布包）
echo - hash.txt （SHA256哈希值）
echo.
echo 下一步：
echo 1. git add .
echo 2. git commit -m "Release %VERSION%"
echo 3. git tag %VERSION%
echo 4. git push origin main --tags
echo 5. 在GitHub上创建Release并上传zip文件
echo.

pause