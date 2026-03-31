import webbrowser
import time


class OpenVideoFeature:
    def __init__(self, url):
        self.url = url
        self.last_trigger = 0
        self.cooldown = 5

        self.name = "open_video"

    def trigger(self, context):
        now = time.time()

        if now - self.last_trigger < self.cooldown:
            return

        print("🎬 Opening video...")

        webbrowser.open(self.url)

        self.last_trigger = now