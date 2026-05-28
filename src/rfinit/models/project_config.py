"""Normalized project configuration model."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from pydantic import BaseModel, Field, field_validator

from rfinit.catalog import ensure_compatible, normalize_library
from rfinit.models.options import (
    AutomationLibrary,
    AutomationType,
    CIProvider,
    ConflictMode,
    PackageManager,
    ProjectIntent,
    ReportingType,
)


class ProjectInfo(BaseModel):
    name: str
    slug: str
    package_name: str
    root_path: Path

    @field_validator("name", "slug", "package_name")
    @classmethod
    def non_empty(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("value cannot be empty")
        return value


class AutomationConfig(BaseModel):
    type: AutomationType
    library: AutomationLibrary


class PythonConfig(BaseModel):
    package_manager: PackageManager = PackageManager.UV
    python_version: str = "3.10"


class ReportingConfig(BaseModel):
    mode: ReportingType = ReportingType.DEFAULT


class CIConfig(BaseModel):
    provider: CIProvider = CIProvider.GITHUB


class IDEConfig(BaseModel):
    robotcode: bool = True
    vscode_settings: bool = True


class FlagsConfig(BaseModel):
    dry_run: bool = False
    force: bool = False
    conflict_mode: ConflictMode = ConflictMode.ABORT
    include_examples: bool = True


class ProjectConfig(BaseModel):
    project: ProjectInfo
    project_intent: ProjectIntent = ProjectIntent.TEST_AUTOMATION
    automation: AutomationConfig
    python: PythonConfig = Field(default_factory=PythonConfig)
    reporting: ReportingConfig = Field(default_factory=ReportingConfig)
    ci: CIConfig = Field(default_factory=CIConfig)
    ide: IDEConfig = Field(default_factory=IDEConfig)
    flags: FlagsConfig = Field(default_factory=FlagsConfig)

    @property
    def uses_web_browser_layout(self) -> bool:
        return (
            self.automation.type == AutomationType.WEB
            and self.automation.library == AutomationLibrary.BROWSER
        )

    @property
    def suite_dir_name(self) -> str:
        if self.project_intent == ProjectIntent.RPA_AUTOMATION and not self.uses_web_browser_layout:
            return "tasks"
        return "tests"

    @property
    def test_target(self) -> str:
        if self.uses_web_browser_layout:
            return "tests/ui/"
        return f"{self.suite_dir_name}/"

    def robot_run_command(self) -> str:
        listener = ""
        if self.reporting.mode == ReportingType.ALLURE:
            listener = " --listener allure_robotframework"
        target = self.test_target
        manager = self.python.package_manager
        if manager == PackageManager.UV:
            return f"uv run robot{listener} {target}"
        if manager == PackageManager.POETRY:
            return f"poetry run robot{listener} {target}"
        return f"robot{listener} {target}"

    @classmethod
    def from_sources(
        cls,
        project_name: str,
        destination: Path,
        values: dict[str, Any],
    ) -> ProjectConfig:
        library_value = normalize_library(str(values["library"]))
        ensure_compatible(values["automation_type"], library_value)
        slug = project_name.strip().lower().replace(" ", "-")
        package_name = slug.replace("-", "_")
        root_path = destination / slug
        return cls(
            project=ProjectInfo(
                name=project_name,
                slug=slug,
                package_name=package_name,
                root_path=root_path,
            ),
            project_intent=ProjectIntent(values.get("project_intent", "test-automation")),
            automation=AutomationConfig(
                type=AutomationType(values["automation_type"]),
                library=AutomationLibrary(library_value),
            ),
            python=PythonConfig(
                package_manager=PackageManager(values["package_manager"]),
                python_version=values.get("python_version", "3.10"),
            ),
            reporting=ReportingConfig(mode=ReportingType(values["reporting"])),
            ci=CIConfig(provider=CIProvider(values["ci"])),
            ide=IDEConfig(
                robotcode=bool(values.get("robotcode", True)),
                vscode_settings=bool(values.get("vscode_settings", True)),
            ),
            flags=FlagsConfig(
                dry_run=bool(values.get("dry_run", False)),
                force=bool(values.get("force", False)),
                conflict_mode=ConflictMode(values.get("conflict_mode", "abort")),
                include_examples=bool(values.get("include_examples", True)),
            ),
        )
