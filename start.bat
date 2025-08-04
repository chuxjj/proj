@echo off
chcp 65001 >nul
echo ========================================
echo 晶体生成模型GUI启动器
echo ========================================
echo.

REM 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Python，请先安装Python 3.7+
    pause
    exit /b 1
)

echo Python版本检查通过
echo.

REM 检查依赖包
echo 检查依赖包...
python -c "import PyQt5, matplotlib, numpy" >nul 2>&1
if errorlevel 1 (
    echo 正在安装依赖包...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo 依赖包安装失败
        pause
        exit /b 1
    )
    echo 依赖包安装完成
) else (
    echo 依赖包检查通过
)

echo.
echo 启动应用程序...
python main.py

if errorlevel 1 (
    echo.
    echo 应用程序启动失败
    pause
) else (
    echo.
    echo 应用程序已退出
) 