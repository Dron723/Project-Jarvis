import threading
import time

# Listeners
from audio.input_listener import InputListener
from video.video_listener import VideoListener

from services.tts_service import TTSService
from services.music_service import MusicService
from config import MP3_FILE, WELCOME_TEXT

from core.services import Services
from core.bootstrap import build_registry
from core.intent_resolver import IntentResolver
from core.models import FeatureContext

class AppController:
    def __init__(self):
        self.running = True

        self.services = Services(
            tts=TTSService(),
            music=MusicService(MP3_FILE)
        )

        self.registry = build_registry(self.services, WELCOME_TEXT)
        self.resolver = IntentResolver(self.registry)

        self.listener = InputListener(self.handle_event)

        self.video_listener = VideoListener(self.handle_event)

    def handle_event(self, raw_event):
        print("⚡ Raw event:", raw_event)

        resolved_event = self.resolver.resolve(raw_event)
        if not resolved_event:
            return

        feature_name = resolved_event.payload.get("feature_name")

        if not isinstance(feature_name, str):
            print("⚠ Invalid feature name:", feature_name)
            return

        feature = self.registry.get_feature(feature_name)

        context = FeatureContext(
            services=self.services,
            event=resolved_event,
            metadata=resolved_event.payload
        )

        threading.Thread(
            target=self._safe_trigger,
            args=(feature, context),
            daemon=True
        ).start()

    def _safe_trigger(self, feature, context):
        try:
            feature.trigger(context)
        except Exception as e:
            print(f"❌ Feature '{feature.name}' failed: {e}")

    def start_background(self):
        # audio
        threading.Thread(target=self.listener.start, daemon=True).start()

        # video
        threading.Thread(target=self.video_listener.start, daemon=True).start()

    def stop(self):
        self.running = False

        self.listener.stop()
        self.video_listener.stop()
        
        time.sleep(0.5)