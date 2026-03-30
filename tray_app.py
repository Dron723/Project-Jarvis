import threading
from PIL import Image
import pystray

from config import TRAY_ICON_PATH

class TrayApp:
    def __init__(self, app_controller):
        self.app_controller = app_controller
        self.icon = None

    def _on_exit(self, icon, item):
        self.app_controller.stop()
        icon.stop()

    def create_icon(self):
        image = Image.open(TRAY_ICON_PATH)

        menu = pystray.Menu(
            pystray.MenuItem("Running", lambda icon, item: None, enabled=False),
            pystray.MenuItem("Exit", self._on_exit)
        )

        self.icon = pystray.Icon(
            "jarvis_demo",
            image,
            title="Jarvis Demo",
            menu=menu
        )

    def run(self):
        self.create_icon()
        self.icon.run()