import typer
from rich import print

from d20.roller import parse_dice, roll_dice

app = typer.Typer()

@app.command()
def main(notation: str):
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

if __name__ == "__main__":
    app()
