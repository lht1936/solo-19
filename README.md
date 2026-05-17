# 语音助手工具

一个支持语音识别的电脑操作辅助工具，帮助你通过语音命令完成日常工作。

## 功能特性

- **语音识别**: 实时识别中文语音命令
- **程序切换**: 通过语音快速切换应用程序
- **键盘输入**: 语音转文字并自动输入
- **确认操作**: 语音命令触发 Enter 键

## 安装

### 方法一：自动安装

```bash
chmod +x install.sh
./install.sh
```

### 方法二：手动安装

1. 安装 Homebrew（如果未安装）:
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

2. 安装 portaudio:
```bash
brew install portaudio
```

3. 安装 Python 依赖:
```bash
pip3 install -r requirements.txt
```

## 使用方法

### 运行程序

```bash
python3 voice_assistant.py
```

### 语音命令

| 命令格式 | 示例 | 说明 |
|---------|------|------|
| `切换到 [应用名]` | "切换到终端" | 切换到指定应用 |
| `输入 [文本]` | "输入你好世界" | 输入指定文本 |
| `确认` 或 `回车` | "确认" | 按下 Enter 键 |
| `退出` | "退出" | 退出程序 |

### 支持的应用程序

- 终端 (Terminal)
- 飞书 (Lark/Feishu)
- 浏览器 (Safari, Chrome, Edge, Firefox)
- 微信 (WeChat)
- VSCode
- 备忘录 (Notes)
- 邮件 (Mail)

## 注意事项

1. **麦克风权限**: 首次运行时，请在系统设置中允许终端访问麦克风
2. **辅助功能权限**: 为了正常使用键盘输入功能，需要在「系统设置 → 隐私与安全性 → 辅助功能」中允许终端控制电脑
3. **网络连接**: 语音识别需要联网（使用 Google Speech Recognition API）
4. **环境噪音**: 在安静的环境下使用效果更佳

## 退出程序

说"退出"或按 `Ctrl + C` 停止程序。

