"""Filesystem write helpers for generated projects."""

from __future__ import annotations

import stat
from pathlib import Path

from rfinit.models.options import ConflictMode


class FileConflictError(RuntimeError):
    """Raised when an output file already exists and conflict mode aborts."""


def ensure_project_root(path: Path, force: bool) -> None:
    if path.exists() and any(path.iterdir()) and not force:
        raise FileConflictError(
            f"Target directory '{path}' already exists and is not empty. Use --force to continue."
        )
    path.mkdir(parents=True, exist_ok=True)


def write_file(
    path: Path,
    content: str,
    *,
    mode: ConflictMode,
    dry_run: bool,
    executable: bool = False,
) -> bool:
    if path.exists() and mode == ConflictMode.ABORT:
        raise FileConflictError(f"Refusing to overwrite existing file: {path}")
    if path.exists() and mode == ConflictMode.SKIP_EXISTING:
        return False
    if path.exists():
        raise FileConflictError(f"Unsupported conflict mode for existing file: {mode.value}")
    if dry_run:
        return True
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    if executable:
        path.chmod(path.stat().st_mode | stat.S_IXUSR)
    return True
