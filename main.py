from controller import AppController
from tray_app import TrayApp
import pygame

pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)

def main():
    controller = AppController()
    controller.start_background()

    tray = TrayApp(controller)
    tray.run()

if __name__ == "__main__":
    main()