#!/bin/bash

echo "========================================"
echo "晶体生成模型GUI启动器"
echo "========================================"
echo

# 检查Python是否安装
if ! command -v python3 &> /dev/null; then
    echo "错误: 未找到Python3，请先安装Python 3.7+"
    exit 1
fi

echo "Python版本检查通过"
echo

# 检查依赖包
echo "检查依赖包..."
python3 -c "import PyQt5, matplotlib, numpy" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "正在安装依赖包..."
    pip3 install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "依赖包安装失败"
        exit 1
    fi
    echo "依赖包安装完成"
else
    echo "依赖包检查通过"
fi

echo
echo "启动应用程序..."
python3 main.py

if [ $? -ne 0 ]; then
    echo
    echo "应用程序启动失败"
else
    echo
    echo "应用程序已退出"
fi 