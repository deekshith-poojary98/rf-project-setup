"""Generation pipeline orchestration."""

from __future__ import annotations

from pathlib import Path

from rfinit.catalog import LIBRARY_LABELS
from rfinit.core.context import GenerationContext
from rfinit.core.filesystem import ensure_project_root, write_file
from rfinit.core.manifest import ManifestItem, enabled_manifest_items
from rfinit.core.renderer import TemplateRenderer
from rfinit.generators import builtin_generators
from rfinit.models.project_config import ProjectConfig


def build_manifest(context: GenerationContext) -> list[ManifestItem]:
    manifest_items: list[ManifestItem] = []
    for generator in builtin_generators():
        if generator.supports(context):
            manifest_items.extend(generator.plan(context))
    return manifest_items


def _render_context(config: ProjectConfig) -> dict[str, object]:
    library = config.automation.library.value
    return {
        "config": config.model_dump(mode="python"),
        "project_name": config.project.name,
        "project_slug": config.project.slug,
        "package_name": config.project.package_name,
        "project_intent": config.project_intent.value,
        "automation_type": config.automation.type.value,
        "library": library,
        "library_label": LIBRARY_LABELS.get(library, library),
        "package_manager": config.python.package_manager.value,
        "reporting": config.reporting.mode.value,
        "ci": config.ci.provider.value,
        "uses_web_browser_layout": config.uses_web_browser_layout,
        "test_target": config.test_target,
        "robot_command": config.robot_run_command(),
    }


def run_pipeline(config: ProjectConfig) -> list[Path]:
    context = GenerationContext(config=config)
    ensure_project_root(config.project.root_path, force=config.flags.force)

    renderer = TemplateRenderer()
    manifest = build_manifest(context)
    created: list[Path] = []
    generators = [g for g in builtin_generators() if g.supports(context)]
    render_context = _render_context(config)

    for item in sorted(enabled_manifest_items(manifest), key=lambda entry: str(entry.destination)):
        item_context = {**render_context, **item.context}
        content = renderer.render(item.source_template, item_context)
        if write_file(
            item.destination,
            content,
            mode=config.flags.conflict_mode,
            dry_run=config.flags.dry_run,
            executable=item.is_executable,
        ):
            created.append(item.destination)

    for generator in generators:
        generator.post_generate(context)

    return created
