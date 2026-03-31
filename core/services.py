from dataclasses import dataclass
from services.tts_service import TTSService
from services.music_service import MusicService

@dataclass
class Services:
    tts: TTSService
    music: MusicService