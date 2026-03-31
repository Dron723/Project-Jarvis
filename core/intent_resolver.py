from pygame import event

from core.models import Event

"""
IntentReoslve is a between layer between them and execution. 
It takes an event and tries to find a matching feature to trigger based on the registry
This is where intelligence lives.
"""

class IntentResolver:
    def __init__(self, registry):
        self.registry = registry

    def resolve(self, event: Event) -> Event | None:

        # 🎤 SPEECH
        if event.type == "speech":
            text = event.payload.get("text", "")
            feature_name = self.registry.resolve_phrase(text)

            if feature_name:
                return Event(
                    type="feature_trigger",
                    source="intent_resolver",
                    payload={
                        "feature_name": feature_name,
                        "source_event": event,
                        "text": text,
                    }
                )

        if event.type == "gesture":
            gesture = event.payload.get("gesture")

            if gesture == "hand_detected":
                return Event(
                    type="feature_trigger",
                    source="intent_resolver",
                    payload={
                        "feature_name": "open_video",
                        "source_event": event,
                        "gesture": gesture,
                    }
                )

        feature_name = self.registry.resolve_event(event.type)

        if feature_name:
            return Event(
                type="feature_trigger",
                source="intent_resolver",
                payload={
                    "feature_name": feature_name,
                    "source_event": event,
                }
            )

        return None