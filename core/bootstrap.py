from core.registry import FeatureRegistry, FeatureSpec
from features.startup_feature import StartupFeature
from features.open_youtube_feature import OpenYouTubeFeature

from features.open_video_feature import OpenVideoFeature
from config import YOUTUBE_VIDEO_URL

def build_registry(services, welcome_text: str) -> FeatureRegistry:
    registry = FeatureRegistry()

    startup_feature = StartupFeature(
        tts_service=services.tts,
        music_service=services.music,
        welcome_text=welcome_text,
    )

    youtube_feature = OpenYouTubeFeature()

    registry.register(FeatureSpec(
        name="startup",
        feature=startup_feature,
        voice_phrases=[
            "daddy home",
            "daddy's home",
            "wake up daddys home",
            "daddys home",
        ],
        trigger_events=["double_clap"],
        description="Plays startup cinematic greeting"
    ))

    registry.register(FeatureSpec(
        name="open_youtube",
        feature=youtube_feature,
        voice_phrases=[
            "open youtube",
            "otvori youtube",
            "youtube",
        ],
        description="Opens YouTube in browser"
    ))


    registry.register(FeatureSpec(
        name="open_video",
        feature=OpenVideoFeature(YOUTUBE_VIDEO_URL)
    ))

    return registry