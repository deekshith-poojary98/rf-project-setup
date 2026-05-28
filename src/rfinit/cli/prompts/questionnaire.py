"""Interactive questionnaire for project creation."""

from __future__ import annotations

from typing import Any

from rich.prompt import Confirm, Prompt

from rfinit.catalog import (
    INTENT_LABELS,
    ensure_compatible,
    libraries_for_domain,
    normalize_library,
)
from rfinit.models.options import (
    AutomationType,
    CIProvider,
    ConflictMode,
    PackageManager,
    ProjectIntent,
    ReportingType,
)
from rfinit.ui.console import console


def _ask_labeled_choice(question: str, options: list[tuple[str, str]], default_value: str) -> str:
    """Ask user to pick by display label; return internal id."""
    label_to_value = {label: value for value, label in options}
    labels = list(label_to_value.keys())
    default_label = next(
        (label for value, label in options if value == default_value),
        labels[0],
    )
    selected_label = Prompt.ask(question, choices=labels, default=default_label)
    return label_to_value[selected_label]


def _ask_enum(question: str, choices: list[str], default: str) -> str:
    return Prompt.ask(question, choices=choices, default=default)


def _require_non_interactive_values(values: dict[str, Any], required_keys: list[str]) -> None:
    missing = [key for key in required_keys if values.get(key) in (None, "")]
    if missing:
        joined = ", ".join(missing)
        raise ValueError(
            "Missing required values for non-interactive mode. "
            f"Provide via CLI/config: {joined}"
        )


def collect_values(
    *,
    seed: dict[str, Any],
    defaults: dict[str, Any],
    explicit_keys: set[str],
    non_interactive: bool,
) -> dict[str, Any]:
    values = dict(defaults)
    values.update(seed)
    if "library" in values:
        values["library"] = normalize_library(str(values["library"]))
    required = [
        "project_intent",
        "automation_type",
        "library",
        "package_manager",
        "reporting",
        "ci",
    ]
    if non_interactive:
        _require_non_interactive_values(values, required)
        ensure_compatible(values["automation_type"], values["library"])
        return values

    console.print("\n[bold]Setup[/bold]  [dim](Enter = default)[/dim]\n")

    if "project_intent" not in explicit_keys:
        intent_options = [(key, label) for key, label in INTENT_LABELS.items()]
        values["project_intent"] = _ask_labeled_choice(
            "What are you building?",
            intent_options,
            str(values.get("project_intent", "test-automation")),
        )

    if "automation_type" not in explicit_keys:
        values["automation_type"] = _ask_enum(
            "Automation domain",
            [item.value for item in AutomationType],
            str(values.get("automation_type", "web")),
        )

    if "library" not in explicit_keys:
        library_options = libraries_for_domain(values["automation_type"])
        values["library"] = _ask_labeled_choice(
            "Library",
            library_options,
            str(values.get("library", "browser")),
        )

    if "package_manager" not in explicit_keys:
        values["package_manager"] = _ask_enum(
            "Package manager",
            [item.value for item in PackageManager],
            str(values.get("package_manager", "pip")),
        )
    if "reporting" not in explicit_keys:
        values["reporting"] = _ask_enum(
            "Reporting",
            [item.value for item in ReportingType],
            str(values.get("reporting", "default")),
        )
    if "ci" not in explicit_keys:
        values["ci"] = _ask_enum(
            "CI provider",
            [item.value for item in CIProvider],
            str(values.get("ci", "github")),
        )
    if "robotcode" not in explicit_keys:
        values["robotcode"] = Confirm.ask(
            "RobotCode config (robot.toml)?",
            default=bool(values.get("robotcode", True)),
        )
    if "vscode_settings" not in explicit_keys:
        values["vscode_settings"] = Confirm.ask(
            "VSCode settings (.vscode)?",
            default=bool(values.get("vscode_settings", True)),
        )
    if "include_examples" not in explicit_keys:
        intent = ProjectIntent(values.get("project_intent", "test-automation"))
        example_prompt = (
            "Include starter example tasks?"
            if intent == ProjectIntent.RPA_AUTOMATION
            else "Include starter example tests?"
        )
        values["include_examples"] = Confirm.ask(
            example_prompt,
            default=bool(values.get("include_examples", True)),
        )
    if "conflict_mode" not in explicit_keys:
        values["conflict_mode"] = _ask_enum(
            "On file conflict",
            [item.value for item in ConflictMode],
            str(values.get("conflict_mode", "abort")),
        )
    ensure_compatible(values["automation_type"], values["library"])
    return values
