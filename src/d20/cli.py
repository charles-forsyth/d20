import typer
from rich import print
from rich.table import Table

from d20.roller import parse_dice, roll_advantage, roll_dice, roll_stat

STAT_NAMES = ["STR", "DEX", "CON", "INT", "WIS", "CHA"]

app = typer.Typer()


@app.command()
def roll(notation: str):
    """
    Roll dice in standard notation (e.g., '3d6', '1d20').
    """
    try:
        num_dice, num_sides = parse_dice(notation)
        total, rolls = roll_dice(num_dice, num_sides)

        print(f"[bold green]Result:[/bold green] {total}")
        print(f"[dim]Rolls: {rolls}[/dim]")
    except ValueError as e:
        print(f"[bold red]Error:[/bold red] {e}")
        raise typer.Exit(code=1) from None


@app.command()
def advantage(
    sides: int = typer.Option(20, help="Number of sides on each die."),
    disadvantage: bool = typer.Option(False, help="Roll with disadvantage (keep lowest)."),
):
    """
    Roll 2 dice and keep the highest (advantage) or lowest (disadvantage).
    """
    kept, rolls = roll_advantage(sides, disadvantage=disadvantage)
    mode = "[bold yellow]Disadvantage[/bold yellow]" if disadvantage else "[bold cyan]Advantage[/bold cyan]"
    print(f"{mode} — keeping {'lowest' if disadvantage else 'highest'} of {rolls}")
    print(f"[bold green]Result:[/bold green] {kept}")


@app.command()
def stats():
    """
    Generate a D&D character stat block (4d6 drop lowest, six times).
    """
    table = Table(title="Character Stats", show_header=True)
    table.add_column("Stat", style="bold cyan")
    table.add_column("Score", justify="right", style="bold green")
    table.add_column("Dice Rolled", style="dim")
    table.add_column("Dropped", style="dim red")

    for name in STAT_NAMES:
        total, all_rolls = roll_stat()
        sorted_rolls = sorted(all_rolls)
        kept = sorted_rolls[1:]
        dropped = sorted_rolls[0]
        table.add_row(name, str(total), str(kept), str(dropped))

    from rich.console import Console
    Console().print(table)


if __name__ == "__main__":
    app()
