"""Immutable generation context."""

from __future__ import annotations

from dataclasses import dataclass

from rfinit.models.project_config import ProjectConfig


@dataclass(frozen=True)
class GenerationContext:
    config: ProjectConfig
