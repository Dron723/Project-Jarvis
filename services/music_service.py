import pygame
import time
import numpy as np

class MusicService:
    def __init__(self, file_path):
        self.file_path = file_path

    def play_cinematic(self, speak_callback, text):
        pygame.mixer.music.load(self.file_path)

        # start quiet
        pygame.mixer.music.set_volume(0.2)
        pygame.mixer.music.play()

        time.sleep(0.5)

        # speak
        speak_callback(text)

        # fade in
        for v in np.linspace(0.2, 1.0, 30):
            pygame.mixer.music.set_volume(v)
            time.sleep(0.1)

        # stop after 20s
        time.sleep(20)
        pygame.mixer.music.stop()