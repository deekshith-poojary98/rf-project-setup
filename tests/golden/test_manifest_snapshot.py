from pathlib import Path

from rfinit.core.context import GenerationContext
from rfinit.core.manifest import enabled_manifest_items
from rfinit.core.pipeline import build_manifest
from rfinit.models.project_config import ProjectConfig


def test_manifest_for_web_browser_allure() -> None:
    config = ProjectConfig.from_sources(
        project_name="golden-demo",
        destination=Path("/tmp"),
        values={
            "project_intent": "test-automation",
            "automation_type": "web",
            "library": "browser",
            "package_manager": "uv",
            "reporting": "allure",
            "ci": "github",
        },
    )
    manifest = build_manifest(GenerationContext(config=config))
    templates = sorted(item.source_template for item in enabled_manifest_items(manifest))
    assert templates == [
        "ci/github/workflow.yml.j2",
        "common/.gitignore.j2",
        "common/README.md.j2",
        "common/placeholder.gitkeep.j2",
        "common/pyproject.toml.j2",
        "common/python_package_init.py.j2",
        "ide/robotcode/robot.toml.j2",
        "ide/vscode/settings.json.j2",
        "reporting/allure/README.md.j2",
        "robot/web/browser/config/environments.yaml.j2",
        "robot/web/browser/locators/example.yaml.j2",
        "robot/web/browser/pages/example_page.robot.j2",
        "robot/web/browser/resources/common.resource.j2",
        "robot/web/browser/tests/smoke.robot.j2",
    ]


def test_manifest_for_selenium_uses_default_layout() -> None:
    config = ProjectConfig.from_sources(
        project_name="selenium-demo",
        destination=Path("/tmp"),
        values={
            "automation_type": "web",
            "library": "selenium",
            "package_manager": "uv",
            "reporting": "default",
            "ci": "github",
        },
    )
    manifest = build_manifest(GenerationContext(config=config))
    templates = sorted(item.source_template for item in enabled_manifest_items(manifest))
    assert "robot/libraries/selenium/resource.resource.j2" in templates
    assert "robot/web/browser/tests/smoke.robot.j2" not in templates
