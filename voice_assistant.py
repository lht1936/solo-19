import speech_recognition as sr
import subprocess
import pyautogui
import time
import re
import os
import json
from difflib import SequenceMatcher

VOSK_AVAILABLE = False
try:
    from vosk import Model, KaldiRecognizer
    import pyaudio
    VOSK_AVAILABLE = True
except ImportError:
    pass


class VoiceAssistant:
    def __init__(self, prefer_offline=True):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.use_offline = False
        self.vosk_model = None
        self.pending_text = ""
        
        self.app_mapping = {
            '终端': ['Terminal', '终端', 'terminal', 'iTerm', 'iterm'],
            '飞书': ['Lark', 'Feishu', '飞书', 'lark', 'feishu'],
            '浏览器': ['Safari', 'Google Chrome', 'Chrome', '浏览器', 'Edge', 'Firefox', 'chrome', 'safari'],
            '微信': ['WeChat', '微信', 'wechat'],
            'VSCode': ['Visual Studio Code', 'VSCode', 'vscode', 'Vscode'],
            '备忘录': ['Notes', '备忘录', 'notes'],
            '邮件': ['Mail', '邮件', 'mail'],
            'QQ': ['QQ', 'qq'],
            '钉钉': ['DingTalk', '钉钉', 'dingtalk'],
            'Slack': ['Slack', 'slack']
        }
        
        self._setup_recognizer()
        
        if prefer_offline and VOSK_AVAILABLE:
            self._load_vosk_model()
        
        print("=" * 60)
        print("🎤 语音助手已启动 (优化版)")
        if self.use_offline:
            print("✅ 识别模式: 离线 (Vosk)")
        else:
            print("🌐 识别模式: 在线 (Google Speech)")
        print("=" * 60)
        print("可用命令:")
        print("  1. 切换到 [应用名] - 切换到指定应用")
        print("  2. 输入 [文本] - 输入指定文本")
        print("  3. 确认 / 回车 - 按 Enter 键")
        print("  4. 退出 / 关闭 - 退出程序")
        print("=" * 60)

    def _setup_recognizer(self):
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
        
        self.recognizer.energy_threshold = 300
        self.recognizer.dynamic_energy_threshold = True
        self.recognizer.dynamic_energy_adjustment_damping = 0.15
        self.recognizer.dynamic_energy_ratio = 1.5
        self.recognizer.pause_threshold = 0.5
        self.recognizer.phrase_threshold = 0.1
        self.recognizer.non_speaking_duration = 0.2

    def _load_vosk_model(self):
        if not VOSK_AVAILABLE:
            print("💡 Vosk 离线识别库未安装，使用在线模式")
            print("   如需离线识别，可运行: pip3 install vosk")
            self.use_offline = False
            return
        
        try:
            model_path = "vosk-model-small-cn-0.22"
            
            if not os.path.exists(model_path):
                print(f"📥 未找到离线模型 {model_path}")
                print(f"   可运行 ./download_model.sh 下载模型")
                print(f"   或手动下载: https://alphacephei.com/vosk/models")
                print("   现在使用在线识别模式...")
                self.use_offline = False
                return
            
            self.vosk_model = Model(model_path)
            self.use_offline = True
            print("✅ 离线语音模型加载成功")
        except Exception as e:
            print(f"⚠️  离线模型加载失败: {e}")
            print("   使用在线识别模式...")
            self.use_offline = False

    def _similarity(self, a, b):
        return SequenceMatcher(None, a.lower(), b.lower()).ratio()

    def _fuzzy_match(self, text, keywords, threshold=0.6):
        for keyword in keywords:
            if self._similarity(text, keyword) > threshold:
                return True
            if keyword.lower() in text.lower():
                return True
        return False

    def listen_offline(self):
        if not VOSK_AVAILABLE or not self.vosk_model:
            print("⚠️  离线识别不可用，切换到在线模式")
            return self.listen_online()
        
        try:
            p = pyaudio.PyAudio()
            stream = p.open(format=pyaudio.paInt16,
                          channels=1,
                          rate=16000,
                          input=True,
                          frames_per_buffer=4096)
            stream.start_stream()
            
            rec = KaldiRecognizer(self.vosk_model, 16000)
            rec.SetWords(True)
            
            print("\n🎙️  正在听...")
            result_text = ""
            silence_count = 0
            max_silence = 30
            
            while True:
                data = stream.read(4096, exception_on_overflow=False)
                if rec.AcceptWaveform(data):
                    result = json.loads(rec.Result())
                    result_text = result.get('text', '')
                    if result_text:
                        break
                else:
                    partial = json.loads(rec.PartialResult())
                    partial_text = partial.get('partial', '')
                    if partial_text:
                        silence_count = 0
                    else:
                        silence_count += 1
                        if silence_count > max_silence and result_text:
                            break
            
            stream.stop_stream()
            stream.close()
            p.terminate()
            
            result_text = result_text.strip()
            if result_text:
                print(f"✅ 识别结果: {result_text}")
                return result_text
            else:
                print("❌ 未检测到语音")
                return None
                
        except Exception as e:
            print(f"❌ 离线识别错误: {e}")
            print("   切换到在线模式...")
            return self.listen_online()

    def listen_online(self):
        with self.microphone as source:
            print("\n🎙️  正在听...")
            try:
                audio = self.recognizer.listen(
                    source, 
                    timeout=5, 
                    phrase_time_limit=8,
                    snowboy_configuration=None
                )
            except sr.WaitTimeoutError:
                print("⏱️  监听超时，请重试")
                return None
        
        try:
            print("🔍 正在识别...")
            text = self.recognizer.recognize_google(
                audio, 
                language='zh-CN',
                show_all=False
            )
            print(f"✅ 识别结果: {text}")
            return text
        except sr.UnknownValueError:
            print("❓ 无法识别语音，请重试")
            return None
        except sr.RequestError as e:
            print(f"🌐 语音识别服务错误: {e}")
            return None

    def listen(self):
        if self.use_offline and self.vosk_model:
            return self.listen_offline()
        else:
            return self.listen_online()

    def switch_app(self, app_name):
        matched_app = None
        best_score = 0
        
        for standard_name, aliases in self.app_mapping.items():
            for alias in aliases:
                score = self._similarity(app_name, alias)
                if score > best_score and score > 0.4:
                    best_score = score
                    matched_app = alias
        
        if not matched_app:
            matched_app = app_name
        
        apple_script = f'''
        tell application "{matched_app}"
            activate
        end tell
        '''
        
        try:
            subprocess.run(['osascript', '-e', apple_script], check=True, capture_output=True)
            print(f"✅ 已切换到: {matched_app}")
            time.sleep(0.3)
            return True
        except subprocess.CalledProcessError:
            print(f"❌ 无法切换到应用: {matched_app}")
            return False

    def type_text(self, text):
        clean_text = text.strip()
        if clean_text:
            pyautogui.PAUSE = 0.05
            pyautogui.typewrite(clean_text, interval=0.01)
            print(f"✅ 已输入: {clean_text}")
            return True
        return False

    def press_enter(self):
        pyautogui.press('enter')
        print("✅ 已按 Enter 键")
        return True

    def parse_command(self, text):
        if not text:
            return
        
        text = text.strip()
        
        if self._fuzzy_match(text, ['退出', '关闭', 'exit', 'quit', '停止']):
            print("👋 正在退出...")
            return 'exit'
        
        if self._fuzzy_match(text, ['确认', '回车', 'enter', 'return', '确定']):
            self.press_enter()
            return True
        
        switch_keywords = ['切换到', '打开', '启动', '切到', '转到', 'switch to', 'open']
        for keyword in switch_keywords:
            if keyword in text:
                parts = text.split(keyword, 1)
                if len(parts) > 1:
                    app_name = parts[1].strip()
                    if app_name:
                        self.switch_app(app_name)
                        return True
        
        input_keywords = ['输入', '打字', '写入', 'type', '输入']
        for keyword in input_keywords:
            if keyword in text:
                parts = text.split(keyword, 1)
                if len(parts) > 1:
                    input_text = parts[1].strip()
                    if input_text:
                        self.type_text(input_text)
                        return True
        
        if len(text) > 1:
            print(f"💡 未匹配命令，尝试直接输入: {text}")
            self.type_text(text)
            return True
        
        print(f"❓ 未识别的命令: {text}")
        return False

    def run(self):
        try:
            while True:
                command = self.listen()
                if command:
                    result = self.parse_command(command)
                    if result == 'exit':
                        break
                time.sleep(0.1)
        except KeyboardInterrupt:
            print("\n👋 程序已停止")


if __name__ == "__main__":
    assistant = VoiceAssistant(prefer_offline=True)
    assistant.run()
