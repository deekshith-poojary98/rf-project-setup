"""Shared Rich UI helpers."""

from __future__ import annotations

from pathlib import Path

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from rfinit.models.options import AutomationLibrary
from rfinit.models.project_config import ProjectConfig

console = Console()


_MAX_LISTED_FILES = 18


def print_welcome() -> None:
    console.print(
        Panel.fit(
            "[bold]rfinit[/bold]\n[dim]Robot Framework project scaffolding[/dim]",
            border_style="cyan",
        )
    )


def print_generation_summary(created_files: list[Path], dry_run: bool) -> None:
    title = "Planned files" if dry_run else "Created"
    table = Table(title=title, show_header=True, header_style="bold")
    table.add_column("#", style="dim", width=4)
    table.add_column("Path", style="green")
    shown = created_files[:_MAX_LISTED_FILES]
    for index, path in enumerate(shown, start=1):
        table.add_row(str(index), str(path))
    console.print(table)
    remaining = len(created_files) - len(shown)
    if remaining > 0:
        console.print(f"[dim]… and {remaining} more file(s)[/dim]")
    console.print(f"[dim]{len(created_files)} file(s) total[/dim]\n")
    if dry_run:
        console.print("[yellow]Dry-run: nothing was written.[/yellow]\n")


def print_success(project_name: str, root: Path, *, dry_run: bool) -> None:
    if dry_run:
        console.print(
            "[bold green]Dry-run complete.[/bold green] "
            f"Would create [cyan]{root}[/cyan]"
        )
        return
    console.print(
        "[bold green]Project ready:[/bold green] "
        f"[cyan]{project_name}[/cyan] → [dim]{root}[/dim]"
    )


def print_next_steps(config: ProjectConfig) -> None:
    text = Text()
    text.append("Next steps\n", style="bold")
    text.append(f"  cd {config.project.root_path}\n", style="")

    manager = config.python.package_manager.value
    if manager == "uv":
        text.append("  uv sync\n")
    elif manager == "poetry":
        text.append("  poetry install\n")
    else:
        text.append("  python -m pip install -e .\n")

    if config.automation.library == AutomationLibrary.BROWSER:
        init_cmd = "uv run rfbrowser init" if manager == "uv" else "rfbrowser init"
        text.append(f"  {init_cmd}\n")

    text.append(f"  {config.robot_run_command()}\n")
    if config.reporting.mode.value == "allure":
        text.append("  allure serve output/allure   # needs Allure CLI\n")
    if config.uses_web_browser_layout:
        text.append("\n", style="")
        text.append("Alpha golden path: see README.md in the project.", style="dim")
    console.print(Panel(text, title="Run", border_style="cyan", padding=(0, 1)))
