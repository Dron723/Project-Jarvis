import time

class StartupFeature:
    def __init__(self, tts_service, music_service):
        self.tts = tts_service
        self.music = music_service
        self.last_trigger = 0
        self.cooldown = 5

    def trigger(self, text):
        now = time.time()

        if now - self.last_trigger < self.cooldown:
            return

        print("🔥 Startup feature triggered")

        self.music.play_cinematic(self.tts.speak, text)

        self.last_trigger = now