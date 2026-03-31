from dataclasses import dataclass, field
from typing import Any

"""
Idea behind registry
The registry should answer:

what features exist?
what phrases trigger them?
what non-voice events trigger them?
"""


@dataclass
class FeatureSpec:
    name: str
    feature: Any
    voice_phrases: list[str] = field(default_factory=list)
    trigger_events: list[str] = field(default_factory=list)
    description: str = ""

class FeatureRegistry:
    def __init__(self):
        self._features: dict[str, FeatureSpec] = {}
        self._event_map: dict[str, str] = {}
        self._phrase_map: dict[str, str] = {}

    def register(self, spec: FeatureSpec) -> None:
        self._features[spec.name] = spec

        for event_name in spec.trigger_events:
            self._event_map[event_name] = spec.name

        for phrase in spec.voice_phrases:
            self._phrase_map[phrase.lower()] = spec.name

    def get_feature(self, feature_name: str):
        spec = self._features.get(feature_name)
        return spec.feature if spec else None

    def resolve_event(self, event_name: str) -> str | None:
        return self._event_map.get(event_name)

    def resolve_phrase(self, text: str) -> str | None:
        text = text.lower()
        for phrase, feature_name in self._phrase_map.items():
            if phrase in text:
                return feature_name
        return None

    def list_features(self) -> list[str]:
        return list(self._features.keys())