import numpy as np
import time
from config import CLAP_THRESHOLD, CLAP_GAP_MIN, CLAP_GAP_MAX
from core.models import Event

"""
ClapDetector listens to audio input and detects claps and returns an event
"""

class ClapDetector:
    def __init__(self):
        self.last_clap_time = 0
        self.clap_count = 0

    def process(self, indata):
        now = time.time()
        peak = np.max(np.abs(indata[:, 0]))

        if peak > CLAP_THRESHOLD:
            print(f"👏 Clap detected | peak={peak:.2f}")

            if now - self.last_clap_time >= CLAP_GAP_MIN:
                if now - self.last_clap_time <= CLAP_GAP_MAX:
                    self.clap_count += 1
                else:
                    self.clap_count = 1

                print(f"👉 Clap count: {self.clap_count}")
                self.last_clap_time = now

                if self.clap_count >= 2:
                    print("🔥 DOUBLE CLAP TRIGGERED")
                    self.clap_count = 0
                    return Event(
                        type="double_clap",
                        source="clap",
                        payload={"peak": float(peak)}
                    )

        return None