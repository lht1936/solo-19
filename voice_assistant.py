import speech_recognition as sr
import subprocess
import pyautogui
import time
import re


class VoiceAssistant:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.pending_text = ""
        self.is_input_mode = False
        
        self.app_mapping = {
            '终端': ['Terminal', '终端', 'terminal'],
            '飞书': ['Lark', 'Feishu', '飞书'],
            '浏览器': ['Safari', 'Google Chrome', 'Chrome', '浏览器', 'Edge', 'Firefox'],
            '微信': ['WeChat', '微信'],
            'VSCode': ['Visual Studio Code', 'VSCode', 'vscode'],
            '备忘录': ['Notes', '备忘录'],
            '邮件': ['Mail', '邮件']
        }
        
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
        
        print("=" * 50)
        print("语音助手已启动")
        print("=" * 50)
        print("可用命令:")
        print("1. 切换到 [应用名] - 切换到指定应用")
        print("2. 输入 [文本] - 输入指定文本")
        print("3. 确认 - 按 Enter 键")
        print("4. 退出 - 退出程序")
        print("=" * 50)

    def listen(self):
        with self.microphone as source:
            print("\n正在听...")
            audio = self.recognizer.listen(source, timeout=10, phrase_time_limit=5)
        
        try:
            print("正在识别...")
            text = self.recognizer.recognize_google(audio, language='zh-CN')
            print(f"识别结果: {text}")
            return text
        except sr.WaitTimeoutError:
            print("监听超时，请重试")
            return None
        except sr.UnknownValueError:
            print("无法识别语音，请重试")
            return None
        except sr.RequestError as e:
            print(f"语音识别服务错误: {e}")
            return None

    def switch_app(self, app_name):
        matched_app = None
        
        for standard_name, aliases in self.app_mapping.items():
            for alias in aliases:
                if alias.lower() in app_name.lower() or app_name.lower() in alias.lower():
                    matched_app = alias
                    break
            if matched_app:
                break
        
        if not matched_app:
            matched_app = app_name
        
        apple_script = f'''
        tell application "{matched_app}"
            activate
        end tell
        '''
        
        try:
            subprocess.run(['osascript', '-e', apple_script], check=True)
            print(f"已切换到: {matched_app}")
            time.sleep(0.5)
            return True
        except subprocess.CalledProcessError:
            print(f"无法切换到应用: {matched_app}")
            return False

    def type_text(self, text):
        clean_text = text.strip()
        if clean_text:
            pyautogui.typewrite(clean_text)
            print(f"已输入: {clean_text}")
            return True
        return False

    def press_enter(self):
        pyautogui.press('enter')
        print("已按 Enter 键")
        return True

    def parse_command(self, text):
        if not text:
            return
        
        text = text.strip()
        
        switch_pattern = r'(切换到|打开|启动)(.+)'
        match = re.search(switch_pattern, text)
        if match:
            app_name = match.group(2).strip()
            self.switch_app(app_name)
            return
        
        input_pattern = r'(输入|打字|写入)(.+)'
        match = re.search(input_pattern, text)
        if match:
            input_text = match.group(2).strip()
            self.type_text(input_text)
            return
        
        if '确认' in text or '回车' in text or 'enter' in text.lower():
            self.press_enter()
            return
        
        print(f"未识别的命令: {text}")
        print("请说: 切换到 [应用名], 输入 [文本], 确认, 或 退出")

    def run(self):
        try:
            while True:
                command = self.listen()
                if command:
                    if '退出' in command or '关闭' in command or 'exit' in command.lower():
                        print("正在退出...")
                        break
                    self.parse_command(command)
                time.sleep(0.2)
        except KeyboardInterrupt:
            print("\n程序已停止")


if __name__ == "__main__":
    assistant = VoiceAssistant()
    assistant.run()
