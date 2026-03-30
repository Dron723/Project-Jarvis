import webbrowser
import time

class OpenYouTubeFeature:
    def __init__(self):
        self.last_trigger = 0
        self.cooldown = 3

    def trigger(self):
        now = time.time()

        if now - self.last_trigger < self.cooldown:
            return

        print("🎬 Opening YouTube...")

        webbrowser.open("https://www.youtube.com")

        self.last_trigger = now