import time
from features.base import BaseFeature
from core.models import FeatureContext

class StartupFeature(BaseFeature):
    name = "startup"
    description = "Plays the startup cinematic greeting"

    def __init__(self, tts_service, music_service, welcome_text: str):
        self.tts = tts_service
        self.music = music_service
        self.welcome_text = welcome_text
        self.last_trigger = 0
        self.cooldown = 5

    def trigger(self, context: FeatureContext | None = None):
        now = time.time()

        if now - self.last_trigger < self.cooldown:
            return

        print("🔥 Startup feature triggered")
        self.music.play_cinematic(self.tts.speak, self.welcome_text)
        self.last_trigger = now