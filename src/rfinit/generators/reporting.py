"""Reporting setup generator."""

from __future__ import annotations

from rfinit.core.context import GenerationContext
from rfinit.core.manifest import ManifestItem
from rfinit.generators.base import Generator
from rfinit.models.options import ReportingType


class ReportingGenerator(Generator):
    id = "reporting"
    order = 50

    def supports(self, context: GenerationContext) -> bool:
        return context.config.reporting.mode == ReportingType.ALLURE

    def plan(self, context: GenerationContext) -> list[ManifestItem]:
        root = context.config.project.root_path
        return [
            ManifestItem("reporting/allure/README.md.j2", root / "reporting" / "ALLURE.md"),
        ]
