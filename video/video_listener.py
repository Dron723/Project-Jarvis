import cv2
import threading
import time

from core.models import Event
from video.hand_detector import HandDetector
from video.gesture_detector import GestureDetector


class VideoListener:
    def __init__(self, on_event_callback):
        self.on_event = on_event_callback
        self.running = False
        self.capture = None

        self.hand_detector = HandDetector()
        self.gesture_detector = GestureDetector()

    def start(self):
        self.running = True
        self.capture = cv2.VideoCapture(0)

        while self.running:
            ok, frame = self.capture.read()
            if not ok:
                continue


            hand_data = self.hand_detector.process(frame)
            gesture = self.gesture_detector.process(hand_data)

            if gesture:
                event = Event(
                    type="gesture",
                    source="video",
                    payload={"gesture": gesture}
                )
                self.on_event(event)

            time.sleep(0.03)  # ~30 FPS

        self.capture.release()

    def stop(self):
        self.running = False