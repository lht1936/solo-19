#!/bin/bash

echo "=" * 60
echo "📦 正在安装语音助手依赖 (优化版)"
echo "=" * 60

echo ""
echo "🔍 检查 Homebrew..."
if ! command -v brew &> /dev/null; then
    echo "安装 Homebrew..."
    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
fi

echo ""
echo "🔊 安装 portaudio..."
brew install portaudio 2>/dev/null || echo "portaudio 已安装或安装失败"

echo ""
echo "🐍 安装 Python 依赖..."
pip3 install -r requirements.txt

echo ""
echo "=" * 60
echo "✅ 基础依赖安装完成！"
echo "=" * 60
echo ""
echo "💡 可选：下载离线语音模型（无需网络，响应更快）"
read -p "是否现在下载离线模型？(y/N) " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    ./download_model.sh
fi

echo ""
echo "🎉 安装完成！"
echo "运行命令: python3 voice_assistant.py"

