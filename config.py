from app import resource_path

CLAP_THRESHOLD = 0.7
CLAP_GAP_MIN = 0.15
CLAP_GAP_MAX = 1.0
COOLDOWN_SECONDS = 5

MP3_FILE = resource_path("inputs/AC DC - Shoot To Thrill.mp3")
WELCOME_TEXT = "Welcome home, Bruce"

TRIGGER_WORDS = [
    "daddy home",
    "daddy's home",
    "wake up, daddys home",
    "daddys home",
    "otvori youtube",
    "open youtube",
]

VOSK_MODEL_PATH = resource_path("vosk-model-small-en-us-0.15")
TRAY_ICON_PATH = resource_path("assets/tray_icon.ico")