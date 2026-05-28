"""CI generator."""

from __future__ import annotations

from rfinit.core.context import GenerationContext
from rfinit.core.manifest import ManifestItem
from rfinit.generators.base import Generator
from rfinit.models.options import CIProvider


class CIGenerator(Generator):
    id = "ci"
    order = 40

    def supports(self, context: GenerationContext) -> bool:
        return True

    def plan(self, context: GenerationContext) -> list[ManifestItem]:
        root = context.config.project.root_path
        provider = context.config.ci.provider
        if provider == CIProvider.GITHUB:
            return [
                ManifestItem(
                    "ci/github/workflow.yml.j2",
                    root / ".github" / "workflows" / "robot.yml",
                )
            ]
        if provider == CIProvider.GITLAB:
            return [ManifestItem("ci/gitlab/gitlab-ci.yml.j2", root / ".gitlab-ci.yml")]
        return [ManifestItem("ci/jenkins/Jenkinsfile.j2", root / "Jenkinsfile")]
