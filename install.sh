#!/bin/bash

echo "正在安装语音助手依赖..."

echo "检查 Homebrew..."
if ! command -v brew &> /dev/null; then
    echo "安装 Homebrew..."
    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
fi

echo "安装 portaudio..."
brew install portaudio

echo "安装 Python 依赖..."
pip3 install -r requirements.txt

echo ""
echo "安装完成！运行命令: python3 voice_assistant.py"
