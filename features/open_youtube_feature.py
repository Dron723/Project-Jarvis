import webbrowser
import time
from features.base import BaseFeature
from core.models import FeatureContext

class OpenYouTubeFeature(BaseFeature):
    name = "open_youtube"
    description = "Opens YouTube in the browser"

    def __init__(self):
        self.last_trigger = 0
        self.cooldown = 3

    def trigger(self, context: FeatureContext | None = None):
        now = time.time()

        if now - self.last_trigger < self.cooldown:
            return

        print("🎬 Opening YouTube...")
        webbrowser.open("https://www.youtube.com")
        self.last_trigger = now