import pyttsx3
import threading

class TTSService:
    def __init__(self):
        self.engine = pyttsx3.init()
        self.engine.setProperty("rate", 150)
        self.engine.setProperty("volume", 1.0)

        # optional: pick a better voice
        voices = self.engine.getProperty('voices')

        if voices:
            self.engine.setProperty('voice', voices[1].id)

        self.lock = threading.Lock()

    def speak(self, text):
        def _run():
            with self.lock:
                self.engine.say(text)
                self.engine.runAndWait()

        threading.Thread(target=_run, daemon=True).start()