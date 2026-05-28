"""Robot starter tests and resources."""

from __future__ import annotations

from rfinit.core.context import GenerationContext
from rfinit.core.manifest import ManifestItem
from rfinit.generators.base import Generator
from rfinit.models.options import AutomationLibrary, ProjectIntent


class RobotStartersGenerator(Generator):
    id = "robot-starters"
    order = 20

    def supports(self, context: GenerationContext) -> bool:
        return True

    def plan(self, context: GenerationContext) -> list[ManifestItem]:
        if context.config.uses_web_browser_layout:
            return self._plan_web_browser_layout(context)
        return self._plan_default_layout(context)

    def _plan_web_browser_layout(self, context: GenerationContext) -> list[ManifestItem]:
        root = context.config.project.root_path
        suite_root = root / context.config.suite_dir_name / "ui"
        items: list[ManifestItem] = [
            ManifestItem(
                "robot/web/browser/resources/common.resource.j2",
                root / "resources" / "common.resource",
            ),
            ManifestItem(
                "robot/web/browser/pages/example_page.robot.j2",
                root / "pages" / "example_page.robot",
            ),
            ManifestItem(
                "robot/web/browser/locators/example.yaml.j2",
                root / "locators" / "example.yaml",
            ),
            ManifestItem(
                "robot/web/browser/config/environments.yaml.j2",
                root / "config" / "environments.yaml",
            ),
            ManifestItem("common/placeholder.gitkeep.j2", root / "data" / ".gitkeep"),
        ]
        if context.config.flags.include_examples:
            items.append(
                ManifestItem(
                    "robot/web/browser/tests/smoke.robot.j2",
                    suite_root / "smoke.robot",
                )
            )
        return items

    def _plan_default_layout(self, context: GenerationContext) -> list[ManifestItem]:
        root = context.config.project.root_path
        library = context.config.automation.library
        suite_dir = root / context.config.suite_dir_name

        library_template = "robot/libraries/requests/resource.resource.j2"
        if library == AutomationLibrary.CUSTOM:
            library_template = "robot/libraries/custom/resource.resource.j2"
        elif library == AutomationLibrary.BROWSER:
            library_template = "robot/libraries/browser/resource.resource.j2"
        elif library == AutomationLibrary.SELENIUM:
            library_template = "robot/libraries/selenium/resource.resource.j2"
        elif library == AutomationLibrary.APPIUM_LIBRARY:
            library_template = "robot/libraries/appium/resource.resource.j2"
        elif library == AutomationLibrary.RPA_FRAMEWORK:
            library_template = "robot/libraries/rpa/resource.resource.j2"

        starter_name = (
            "starter_task.robot"
            if context.config.project_intent == ProjectIntent.RPA_AUTOMATION
            else "smoke.robot"
        )
        return [
            ManifestItem(
                "robot/base/tests/smoke.robot.j2",
                suite_dir / starter_name,
                when=context.config.flags.include_examples,
            ),
            ManifestItem(library_template, root / "resources" / "keywords.resource"),
        ]
