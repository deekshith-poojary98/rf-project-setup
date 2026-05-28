from pathlib import Path

import pytest

from rfinit.models.project_config import ProjectConfig


def test_build_config_from_sources() -> None:
    config = ProjectConfig.from_sources(
        project_name="Demo Project",
        destination=Path("/tmp"),
        values={
            "project_intent": "test-automation",
            "automation_type": "web",
            "library": "browser",
            "package_manager": "uv",
            "reporting": "default",
            "ci": "github",
        },
    )
    assert config.project.slug == "demo-project"
    assert config.automation.library.value == "browser"
    assert config.uses_web_browser_layout is True
    assert config.test_target == "tests/ui/"


def test_playwright_alias_maps_to_browser() -> None:
    config = ProjectConfig.from_sources(
        project_name="legacy",
        destination=Path("/tmp"),
        values={
            "automation_type": "web",
            "library": "playwright",
            "package_manager": "uv",
            "reporting": "default",
            "ci": "github",
        },
    )
    assert config.automation.library.value == "browser"


def test_incompatible_combo_raises() -> None:
    with pytest.raises(ValueError):
        ProjectConfig.from_sources(
            project_name="Bad",
            destination=Path("/tmp"),
            values={
                "automation_type": "api",
                "library": "browser",
                "package_manager": "uv",
                "reporting": "default",
                "ci": "github",
            },
        )
