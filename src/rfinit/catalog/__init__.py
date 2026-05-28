"""Catalog data loading and compatibility checks."""

from __future__ import annotations

from importlib.resources import files
from typing import Any, cast

import yaml

LIBRARY_LABELS: dict[str, str] = {
    "browser": "Browser (Playwright)",
    "selenium": "Selenium",
    "requestslibrary": "RequestsLibrary",
    "appiumlibrary": "AppiumLibrary",
    "rpaframework": "RPA Framework",
    "custom": "Custom / None",
}

CUSTOM_LIBRARY_ID = "custom"

INTENT_LABELS: dict[str, str] = {
    "test-automation": "Test Automation",
    "rpa-automation": "RPA Automation",
    "hybrid": "Hybrid",
}


def normalize_library(value: str) -> str:
    """Map legacy ids to current catalog values."""
    if value == "playwright":
        return "browser"
    return value


def _load_yaml(name: str) -> dict[str, Any]:
    path = files("rfinit.catalog").joinpath(name)
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        return {}
    return cast(dict[str, Any], raw)


def load_defaults() -> dict[str, Any]:
    data = _load_yaml("defaults.yaml")
    defaults = data.get("defaults", {})
    return cast(dict[str, Any], defaults if isinstance(defaults, dict) else {})


def load_compatibility() -> dict[str, Any]:
    data = _load_yaml("stacks.yaml")
    compatibility = data.get("compatibility", {})
    return cast(dict[str, Any], compatibility if isinstance(compatibility, dict) else {})


def libraries_for_domain(automation_type: str) -> list[tuple[str, str]]:
    """Return (internal_id, display_label) pairs for a domain."""
    compatibility = load_compatibility()
    libraries = compatibility.get(automation_type, {}).get("libraries", [])
    options = [(lib, LIBRARY_LABELS.get(lib, lib)) for lib in libraries]
    if not any(value == CUSTOM_LIBRARY_ID for value, _ in options):
        options.append((CUSTOM_LIBRARY_ID, LIBRARY_LABELS[CUSTOM_LIBRARY_ID]))
    return options


def ensure_compatible(automation_type: str, library: str) -> None:
    library = normalize_library(library)
    if library == CUSTOM_LIBRARY_ID:
        return
    compatibility = load_compatibility()
    allowed = compatibility.get(automation_type, {}).get("libraries", [])
    if library not in allowed:
        raise ValueError(
            f"Library '{library}' is not supported for automation domain '{automation_type}'."
        )
