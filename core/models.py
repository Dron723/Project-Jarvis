from dataclasses import dataclass, field
from typing import Any

@dataclass
class Event:
    type: str
    source: str
    payload: dict[str, Any] = field(default_factory=dict)

@dataclass
class FeatureContext:
    services: Any
    event: Event | None = None
    metadata: dict[str, Any] = field(default_factory=dict)