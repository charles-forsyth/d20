# Design Document: d20 CLI

## 1. Project Overview
**Mission:** Create a professional Python CLI called `d20`.
**Goal:** Simulate dice rolls using standard `NdS` notation (e.g., `3d6`, `1d20`) and display the sum of results.
**Key Features:**
- Parse `NdS` format strings.
- Calculate sum of rolls.
- CLI interface with help command.
- Robust error handling for invalid inputs.
- Distribution-ready using `uv` and `src/` layout.

## 2. Architecture & Tech Stack

### Directory Structure
We strictly follow the `src/` layout to ensure packaging reliability and separation of concerns.

```text
d20/
├── pyproject.toml       # Project metadata & dependencies
├── README.md            # User documentation
├── src/
│   └── d20/
│       ├── __init__.py
│       ├── __main__.py  # Entry point
│       ├── cli.py       # CLI interface (Typer)
│       └── roller.py    # Core logic (Parsing & Math)
└── tests/
    ├── __init__.py
    └── test_app.py      # pytest suite
```

### Technology Choices
- **Language:** Python 3.12+
- **CLI Framework:** [Typer](https://typer.tiangolo.com/) - For easy CLI creation with auto-generated help.
- **Output Styling:** [Rich](https://github.com/Textualize/rich) - For beautiful, colorized terminal output.
- **Package Manager:** `uv` - For fast dependency resolution and tool management.
- **Testing:** `pytest` - For robust unit testing.

## 3. Core Components

### `roller.py` (Domain Logic)
Responsible for parsing the dice string and performing the random number generation.
- **Function:** `parse_dice(notation: str) -> (int, int)`
  - Uses Regex `^(\d+)d(\d+)$` to validate and extract N (count) and S (sides).
  - Raises `ValueError` for invalid formats or non-positive integers.
- **Function:** `roll_dice(num_dice: int, num_sides: int) -> (int, List[int])`
  - Returns tuple: `(sum_total, list_of_individual_rolls)`.

### `cli.py` (Interface)
Responsible for user interaction.
- **Command:** `main(notation: str)`
- **Error Handling:** Wraps logic in `try/except ValueError` blocks to print user-friendly error messages (in red via Rich) instead of stack traces.
- **Output:** Displays the sum prominently, with individual rolls shown in a dimmed style.

## 4. Packaging & Distribution
The `pyproject.toml` will define the build system and entry points to support `uv tool install .`.

```toml
[project.scripts]
d20 = "d20.cli:app"
```

## 5. Architectural Decision Records (ADRs)

### ADR-001: Use of `src/` Layout
**Decision:** All source code will reside in `src/d20/`.
**Reasoning:** Prevents import errors where the local folder is mistaken for the installed package (the "import mismatch" problem). Essential for robust testing and `uv` compatibility.

### ADR-002: Typer over Argparse
**Decision:** Use `Typer` library.
**Reasoning:** Reduces boilerplate code significantly compared to `argparse`. Provides type safety and auto-generated help documentation out of the box, aligning with the "professional CLI" requirement.

### ADR-003: Regex for Parsing
**Decision:** Use `re` module for dice notation parsing.
**Reasoning:** `NdS` is a strict pattern. Regex provides the most robust and concise way to validate this format and extract components in a single pass.
