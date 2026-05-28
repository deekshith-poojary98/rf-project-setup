"""Jinja2 render engine."""

from __future__ import annotations

from collections.abc import Mapping
from importlib.resources import files

from jinja2 import Environment, FileSystemLoader, StrictUndefined


def snake_case(value: str) -> str:
    return value.strip().lower().replace("-", "_").replace(" ", "_")


def kebab_case(value: str) -> str:
    return value.strip().lower().replace("_", "-").replace(" ", "-")


class TemplateRenderer:
    def __init__(self) -> None:
        template_root = files("rfinit").joinpath("templates")
        self.environment = Environment(
            loader=FileSystemLoader(str(template_root)),
            undefined=StrictUndefined,
            trim_blocks=True,
            lstrip_blocks=True,
        )
        self.environment.filters["snake_case"] = snake_case
        self.environment.filters["kebab_case"] = kebab_case

    def render(self, template_path: str, context: Mapping[str, object]) -> str:
        template = self.environment.get_template(template_path)
        return template.render(**context)
