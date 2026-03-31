import sounddevice as sd
import queue
import threading

from audio.clap_detector import ClapDetector
from audio.voice_detector import VoiceDetector

class InputListener:
    def __init__(self, on_event_callback):
        self.queue = queue.Queue()
        self.clap = ClapDetector()
        self.voice = VoiceDetector()
        self.on_event = on_event_callback
        self.running = False
        self.stream = None

    def audio_callback(self, indata, frames, time_info, status):
        if not self.running:
            return

        event = self.clap.process(indata)
        if event:
            self.on_event(event)

        self.queue.put(indata.copy())

    def voice_worker(self):
        while self.running:
            try:
                data = self.queue.get(timeout=0.5)
            except queue.Empty:
                continue

            event = self.voice.process(data)
            if event:
                self.on_event(event)

    def start(self):
        self.running = True

        threading.Thread(target=self.voice_worker, daemon=True).start()

        self.stream = sd.InputStream(
            samplerate=16000,
            channels=1,
            dtype="float32",
            callback=self.audio_callback
        )
        self.stream.start()

        while self.running:
            sd.sleep(100)

        self.stream.stop()
        self.stream.close()

    def stop(self):
        self.running = False