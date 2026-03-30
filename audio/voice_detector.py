import json
import numpy as np
from vosk import Model, KaldiRecognizer
from config import VOSK_MODEL_PATH, TRIGGER_WORDS

class VoiceDetector:
    def __init__(self):
        self.model = Model(VOSK_MODEL_PATH)
        self.recognizer = KaldiRecognizer(self.model, 16000)

    def process(self, audio_data):
        data_int16 = (audio_data * 32767).astype(np.int16)

        if self.recognizer.AcceptWaveform(data_int16.tobytes()):
            result = json.loads(self.recognizer.Result())
            text = result.get("text", "").lower()

            if text:
                print("🗣 Heard:", text)

                if "youtube" in text:
                    return "open_youtube"

                if any(p in text for p in TRIGGER_WORDS):
                    return "startup"

        return None