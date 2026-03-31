from abc import ABC, abstractmethod
from core.models import FeatureContext

class BaseFeature(ABC):
    name: str = ""
    description: str = ""

    @abstractmethod
    def trigger(self, context: FeatureContext | None = None) -> None:
        ...