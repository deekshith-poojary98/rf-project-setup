"""Project structure generator."""

from __future__ import annotations

from rfinit.core.context import GenerationContext
from rfinit.core.manifest import ManifestItem
from rfinit.generators.base import Generator


class ProjectStructureGenerator(Generator):
    id = "project-structure"
    order = 10

    def supports(self, context: GenerationContext) -> bool:
        return True

    def plan(self, context: GenerationContext) -> list[ManifestItem]:
        root = context.config.project.root_path
        package_name = context.config.project.package_name
        return [
            ManifestItem("common/README.md.j2", root / "README.md"),
            ManifestItem("common/.gitignore.j2", root / ".gitignore"),
            ManifestItem("common/python_package_init.py.j2", root / package_name / "__init__.py"),
        ]
