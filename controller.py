import threading
import time

from audio.input_listener import InputListener
from features.startup_feature import StartupFeature
from features.open_youtube_feature import OpenYouTubeFeature
from services.tts_service import TTSService
from services.music_service import MusicService
from config import MP3_FILE, WELCOME_TEXT

class AppController:
    def __init__(self):
        self.running = True

        self.tts = TTSService()
        self.music = MusicService(MP3_FILE)

        self.startup = StartupFeature(self.tts, self.music)
        self.youtube = OpenYouTubeFeature()

        self.listener = InputListener(self.handle_event)

    def handle_event(self, event):
        print("⚡ Event:", event)

        if event in ["double_clap", "startup"]:
            threading.Thread(
                target=self.startup.trigger,
                args=(WELCOME_TEXT,),
                daemon=True
            ).start()

        elif event == "open_youtube":
            threading.Thread(
                target=self.youtube.trigger,
                daemon=True
            ).start()

    def start_background(self):
        threading.Thread(target=self.listener.start, daemon=True).start()

    def stop(self):
        self.running = False
        self.listener.stop()
        time.sleep(0.5)