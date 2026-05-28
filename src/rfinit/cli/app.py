"""Typer application entrypoint."""

from typing import Annotated

import typer

from rfinit import __version__
from rfinit.cli.commands.create import create

app = typer.Typer(help="rfinit: Robot Framework project scaffolding.")


def _version_callback(value: bool) -> None:
    if value:
        typer.echo(f"rfinit {__version__}")
        raise typer.Exit()


@app.callback()
def main(
    version: Annotated[
        bool,
        typer.Option(
            "--version",
            "-V",
            help="Show rfinit version and exit.",
            callback=_version_callback,
            is_eager=True,
        ),
    ] = False,
) -> None:
    """rfinit command group."""


app.command("create")(create)


if __name__ == "__main__":
    app()
