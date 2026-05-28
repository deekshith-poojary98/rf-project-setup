"""IDE configuration generator."""

from __future__ import annotations

from rfinit.core.context import GenerationContext
from rfinit.core.manifest import ManifestItem
from rfinit.generators.base import Generator


class IDEGenerator(Generator):
    id = "ide"
    order = 60

    def supports(self, context: GenerationContext) -> bool:
        return True

    def plan(self, context: GenerationContext) -> list[ManifestItem]:
        root = context.config.project.root_path
        items: list[ManifestItem] = []
        if context.config.ide.robotcode:
            items.append(ManifestItem("ide/robotcode/robot.toml.j2", root / "robot.toml"))
        if context.config.ide.vscode_settings:
            items.append(
                ManifestItem("ide/vscode/settings.json.j2", root / ".vscode" / "settings.json")
            )
        return items
