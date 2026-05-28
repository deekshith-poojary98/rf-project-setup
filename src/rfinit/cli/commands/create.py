"""Create command implementation."""

from __future__ import annotations

from pathlib import Path
from typing import Annotated, Any

import typer
import yaml
from rich import print

from rfinit.catalog import load_defaults, normalize_library
from rfinit.cli.prompts.questionnaire import collect_values
from rfinit.core.filesystem import FileConflictError
from rfinit.core.pipeline import run_pipeline
from rfinit.models.options import (
    AutomationLibrary,
    AutomationType,
    CIProvider,
    ConflictMode,
    PackageManager,
    ProjectIntent,
    ReportingType,
)
from rfinit.models.project_config import ProjectConfig
from rfinit.ui.console import (
    print_generation_summary,
    print_next_steps,
    print_success,
    print_welcome,
)


def _load_config_file(path: Path | None) -> tuple[dict[str, Any], set[str]]:
    if path is None:
        return {}, set()
    if not path.exists():
        raise typer.BadParameter(f"Config file not found: {path}")
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if not isinstance(data, dict):
        raise typer.BadParameter("Config file must contain a mapping object.")
    if "library" in data:
        data["library"] = normalize_library(str(data["library"]))
    return data, set(data.keys())


def create(
    project_name: Annotated[str, typer.Argument(help="Project name to scaffold.")],
    project_intent: Annotated[ProjectIntent | None, typer.Option("--intent")] = None,
    automation_type: Annotated[AutomationType | None, typer.Option("--type")] = None,
    library: Annotated[AutomationLibrary | None, typer.Option("--library")] = None,
    package_manager: Annotated[PackageManager | None, typer.Option("--package-manager")] = None,
    reporting: Annotated[ReportingType | None, typer.Option("--reporting")] = None,
    ci: Annotated[CIProvider | None, typer.Option("--ci")] = None,
    non_interactive: Annotated[bool, typer.Option("--non-interactive")] = False,
    config: Annotated[Path | None, typer.Option("--config")] = None,
    destination: Annotated[Path | None, typer.Option("--destination")] = None,
    dry_run: Annotated[bool, typer.Option("--dry-run")] = False,
    force: Annotated[bool, typer.Option("--force")] = False,
    conflict_mode: Annotated[ConflictMode | None, typer.Option("--conflict-mode")] = None,
) -> None:
    """Create a new Robot Framework project scaffold."""
    print_welcome()
    defaults = load_defaults()
    file_values, file_keys = _load_config_file(config)
    destination = destination or Path.cwd()
    cli_values: dict[str, Any] = {
        "project_intent": project_intent.value if project_intent else None,
        "automation_type": automation_type.value if automation_type else None,
        "library": library.value if library else None,
        "package_manager": package_manager.value if package_manager else None,
        "reporting": reporting.value if reporting else None,
        "ci": ci.value if ci else None,
        "dry_run": dry_run,
        "force": force,
        "conflict_mode": conflict_mode.value if conflict_mode else None,
    }
    cli_keys = {key for key, value in cli_values.items() if value is not None}
    explicit_keys = file_keys | cli_keys
    seed: dict[str, Any] = {
        **file_values,
        **{k: v for k, v in cli_values.items() if v is not None},
    }
    try:
        answers = collect_values(
            seed=seed,
            defaults=defaults,
            explicit_keys=explicit_keys,
            non_interactive=non_interactive,
        )
        config_model = ProjectConfig.from_sources(
            project_name=project_name,
            destination=destination,
            values=answers,
        )
    except ValueError as exc:
        print(f"[bold red]Configuration error:[/bold red] {exc}")
        raise typer.Exit(code=1) from exc

    try:
        created_files = run_pipeline(config_model)
    except FileConflictError as exc:
        print(
            "[bold red]Conflict error:[/bold red] "
            f"{exc} (mode: {config_model.flags.conflict_mode.value})"
        )
        raise typer.Exit(code=1) from exc

    print_generation_summary(created_files=created_files, dry_run=dry_run)
    print_success(
        config_model.project.name,
        config_model.project.root_path,
        dry_run=dry_run,
    )
    if not dry_run:
        print_next_steps(config_model)
