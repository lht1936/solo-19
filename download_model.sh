#!/bin/bash

echo "=" * 60
echo "📥 Vosk 中文离线模型下载工具"
echo "=" * 60

MODEL_URL="https://alphacephei.com/vosk/models/vosk-model-small-cn-0.22.zip"
MODEL_DIR="vosk-model-small-cn-0.22"

if [ -d "$MODEL_DIR" ]; then
    echo "✅ 模型已存在，无需下载"
    exit 0
fi

echo ""
echo "正在下载中文语音模型..."
echo "URL: $MODEL_URL"
echo ""

if command -v wget &> /dev/null; then
    wget "$MODEL_URL" -O model.zip
elif command -v curl &> /dev/null; then
    curl -L "$MODEL_URL" -o model.zip
else
    echo "❌ 未找到 wget 或 curl，请手动下载:"
    echo "   $MODEL_URL"
    echo "   解压后将文件夹命名为 $MODEL_DIR 放在当前目录"
    exit 1
fi

echo ""
echo "正在解压模型..."
unzip -q model.zip
rm model.zip

if [ -d "$MODEL_DIR" ]; then
    echo ""
    echo "✅ 模型下载完成！"
    echo "   现在可以运行: python3 voice_assistant.py"
else
    echo "❌ 解压失败，请检查"
fi
