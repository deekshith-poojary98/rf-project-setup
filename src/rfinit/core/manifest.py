"""Declarative generation manifest models."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class ManifestItem:
    source_template: str
    destination: Path
    context: dict[str, Any] = field(default_factory=dict)
    is_executable: bool = False
    when: bool = True


def enabled_manifest_items(items: list[ManifestItem]) -> list[ManifestItem]:
    return [item for item in items if item.when]
