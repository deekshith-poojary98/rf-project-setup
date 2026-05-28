"""Python packaging file generation."""

from __future__ import annotations

from rfinit.core.context import GenerationContext
from rfinit.core.manifest import ManifestItem
from rfinit.generators.base import Generator


class PythonPackagingGenerator(Generator):
    id = "python-packaging"
    order = 30

    def supports(self, context: GenerationContext) -> bool:
        return True

    def plan(self, context: GenerationContext) -> list[ManifestItem]:
        root = context.config.project.root_path
        return [ManifestItem("common/pyproject.toml.j2", root / "pyproject.toml")]
