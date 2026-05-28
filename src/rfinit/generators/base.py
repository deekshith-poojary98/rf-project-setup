"""Generator contracts."""

from __future__ import annotations

from abc import ABC, abstractmethod

from rfinit.core.context import GenerationContext
from rfinit.core.manifest import ManifestItem


class Generator(ABC):
    id: str
    order: int

    @abstractmethod
    def supports(self, context: GenerationContext) -> bool:
        raise NotImplementedError

    @abstractmethod
    def plan(self, context: GenerationContext) -> list[ManifestItem]:
        raise NotImplementedError

    def post_generate(self, context: GenerationContext) -> None:
        return None
