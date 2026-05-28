from pathlib import Path

import pytest

from rfinit.catalog import ensure_compatible
from rfinit.core.context import GenerationContext
from rfinit.core.pipeline import build_manifest
from rfinit.models.project_config import ProjectConfig


def test_custom_library_allowed_for_any_domain() -> None:
    ensure_compatible("web", "custom")
    ensure_compatible("api", "custom")
    ensure_compatible("mobile", "custom")


def test_custom_web_uses_generic_layout_not_browser_layout() -> None:
    config = ProjectConfig.from_sources(
        project_name="custom-web",
        destination=Path("/tmp"),
        values={
            "automation_type": "web",
            "library": "custom",
            "package_manager": "uv",
            "reporting": "default",
            "ci": "github",
        },
    )
    assert config.uses_web_browser_layout is False
    assert config.test_target == "tests/"

    manifest = build_manifest(GenerationContext(config=config))
    templates = {item.source_template for item in manifest}
    assert "robot/libraries/custom/resource.resource.j2" in templates
    assert "robot/web/browser/tests/smoke.robot.j2" not in templates


def test_custom_does_not_require_domain_library_match() -> None:
    config = ProjectConfig.from_sources(
        project_name="custom-api",
        destination=Path("/tmp"),
        values={
            "automation_type": "api",
            "library": "custom",
            "package_manager": "uv",
            "reporting": "default",
            "ci": "github",
        },
    )
    assert config.automation.library.value == "custom"


def test_predefined_library_still_validated() -> None:
    with pytest.raises(ValueError):
        ensure_compatible("api", "browser")
