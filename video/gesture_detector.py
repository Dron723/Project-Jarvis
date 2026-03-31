import time
from collections import deque


class GestureDetector:
    def __init__(self):
        self.last_trigger = 0
        self.cooldown = 1.5
        self.positions = deque(maxlen=5)
        self.presence_history = deque(maxlen=5)
        self.hand_was_present = False

    def process(self, hand_data):
        import time
        now = time.time()

        if not hand_data["hand_present"]:
            self.hand_was_present = False
            return None

        landmarks = hand_data["landmarks"]

        if not landmarks:
            return None

        # 👉 ONLY trigger when fingers are close
        if self.fingers_close(landmarks):
            if not self.hand_was_present:
                self.hand_was_present = True
                print("🤏 FINGERS CLOSE DETECTED")
                return "hand_detected"

        else:
            self.hand_was_present = False

        return None
    
    def fingers_close(self, landmarks):
        import math

        def dist(a, b):
            return math.sqrt(
                (a[0] - b[0])**2 +
                (a[1] - b[1])**2
            )

        # fingertip indices
        tips = [4, 8, 12, 16, 20]

        # compute distances between neighbors
        distances = [
            dist(landmarks[4], landmarks[8]),   # thumb-index
            dist(landmarks[8], landmarks[12]),  # index-middle
            dist(landmarks[12], landmarks[16]), # middle-ring
            dist(landmarks[16], landmarks[20])  # ring-pinky
        ]

        # threshold (tune this!)
        threshold = 0.08

        return all(d < threshold for d in distances)