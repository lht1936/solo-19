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
echo "🐍 安装核心 Python 依赖（在线识别模式）..."
pip3 install -r requirements-base.txt

echo ""
echo "💡 可选：安装 Vosk 离线识别库（无需网络，响应更快）"
echo "   注意：Vosk 可能在某些系统上安装失败"
read -p "是否尝试安装 Vosk 离线识别库？(y/N) " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "正在安装 Vosk..."
    if pip3 install vosk numpy; then
        echo "✅ Vosk 安装成功！"
        echo ""
        echo "💡 是否下载中文离线模型？"
        read -p "下载模型？(y/N) " -n 1 -r
        echo ""
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            ./download_model.sh
        fi
    else
        echo "⚠️  Vosk 安装失败，将使用在线识别模式"
        echo "   但程序仍然可以正常使用！"
    fi
fi

echo ""
echo "=" * 60
echo "🎉 安装完成！"
echo "=" * 60
echo ""
echo "运行命令: python3 voice_assistant.py"
echo ""
echo "提示："
echo "  - 在线模式：需要网络，准确率高"
echo "  - 离线模式：无需网络，响应快（需要安装 Vosk 和模型）"


