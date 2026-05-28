"""Future plugin contracts.

Runtime plugin loading is intentionally deferred. These interfaces define a stable
extension seam so future plugin support can be added without refactoring core flow.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from rfinit.generators.base import Generator


class TemplateProvider(ABC):
    @abstractmethod
    def template_paths(self) -> list[str]:
        """Return additional template search paths."""


class GeneratorProvider(ABC):
    @abstractmethod
    def generators(self) -> list[Generator]:
        """Return additional generators to register."""


class QuestionProvider(ABC):
    @abstractmethod
    def questions(self) -> list[dict[str, object]]:
        """Return additional questionnaire definitions."""
