import cv2
import mediapipe as mp

class HandDetector:
    def __init__(self):
        self.mp_hands = mp.solutions.hands # type: ignore
        self.mp_draw = mp.solutions.drawing_utils # type: ignore

        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )

    def process(self, frame):
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(rgb_frame)

        if not results.multi_hand_landmarks:
            return {
                "hand_present": False,
                "landmarks": None
            }

        hand_landmarks = results.multi_hand_landmarks[0]

        landmarks = [(lm.x, lm.y, lm.z) for lm in hand_landmarks.landmark]

        # draw
        self.mp_draw.draw_landmarks(
            frame,
            hand_landmarks,
            self.mp_hands.HAND_CONNECTIONS
        )

        cv2.imshow("Hand Tracking", frame)
        cv2.waitKey(1)

        return {
            "hand_present": True,
            "landmarks": landmarks
        }