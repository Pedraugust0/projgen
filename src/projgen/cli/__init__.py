import typer
from typing import Annotated
from projgen.ui.console import console

from projgen import __version__


app = typer.Typer(
    help="Generate standardized repository scaffolding.",
    no_args_is_help=True,
)


@app.callback(invoke_without_command=True)
def root(
    version: Annotated[bool, typer.Option("--version", "-v", is_eager=True)] = False
) -> None:
    """projgen: bootstrap repositories with standard templates."""

    if version:
        console.print(f"[green bold underline]projgen[/] {__version__}")
        raise typer.Exit()


def main() -> None:
    app()