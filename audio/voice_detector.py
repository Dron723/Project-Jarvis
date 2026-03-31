import json
import numpy as np
from vosk import Model, KaldiRecognizer
from config import VOSK_MODEL_PATH
from core.models import Event

"""
VoiceDetector more reusable while the detector stays untouched
"""

class VoiceDetector:
    def __init__(self):
        self.model = Model(VOSK_MODEL_PATH)
        self.recognizer = KaldiRecognizer(self.model, 16000)

    def process(self, audio_data):
        data_int16 = (audio_data * 32767).astype(np.int16)

        if self.recognizer.AcceptWaveform(data_int16.tobytes()):
            result = json.loads(self.recognizer.Result())
            text = result.get("text", "").lower().strip()

            if text:
                print("🗣 Heard:", text)
                return Event(
                    type="speech",
                    source="voice",
                    payload={"text": text}
                )

        return None