# Design Document: d20 CLI

## Project Overview
The `d20` project is a high-performance, professional Python CLI utility designed for dice roll simulation. It adheres to the standard RPG `NdS` notation and focuses on providing clear, summed results with individual roll transparency.

## Mission Compliance
- **Dice Parsing:** Successfully implements `NdS` parsing via `re` regex.
- **Summation:** Calculates and returns the total sum of all rolls.
- **Architecture:** Employs the `src/` layout for clean distribution.
- **Distribution:** Configured for `uv tool install .` via `pyproject.toml`.
- **UX:** Integrated `typer` for automatic help and `rich` for colored terminal feedback.

## System Architecture

### 1. Structure: `src/` Layout
The codebase is structured to isolate the package from the execution environment, facilitating robust testing and distribution.

```text
d20/
├── pyproject.toml
├── src/
│   └── d20/
│       ├── __init__.py
│       ├── __main__.py      # CLI Entry point
│       ├── cli.py           # User interface (Typer/Rich)
│       └── roller.py        # Core domain logic
└── tests/                   # Test suite
```

### 2. Functional Specification
- **Parsing (`roller.py`):** Uses `^(\d+)d(\d+)$` to extract dice count and face count. Validates that both are positive integers.
- **Execution (`roller.py`):** Utilizes `random.randint` within a list comprehension for efficiency and clarity.
- **Interface (`cli.py`):** Wraps logic in a Typer application. Handles `ValueError` exceptions to provide user-friendly error messages without stack traces.

## Packaging & Installation

### `pyproject.toml` Highlights
The project uses `hatchling` as the build backend and defines a console script for global execution.

```toml
[project]
name = "d20"
version = "0.1.1"
dependencies = [
    "typer",
    "rich",
]

[project.scripts]
d20 = "d20.cli:app"
```

### Installation via `uv`
To install the tool globally:
```bash
uv tool install .
```

## Architectural Decision Records (ADRs)

### ADR 001: Regex-Based Parsing
**Status:** Accepted
**Context:** Dice notation is a domain-specific language (DSL).
**Decision:** Use Python's `re` module.
**Rationale:** Regex provides a declarative way to validate and decompose the `NdS` pattern, ensuring strict adherence to the format.

### ADR 002: Typer for CLI Framework
**Status:** Accepted
**Context:** Need for a "professional" feel with minimal code.
**Decision:** Standardize on `Typer`.
**Rationale:** Typer automatically handles `--help` generation and provides type-hinted CLI arguments, reducing boilerplate and potential for bugs.

### ADR 003: Error Handling Strategy
**Status:** Accepted
**Context:** Users often provide malformed strings.
**Decision:** Catch `ValueError` at the CLI boundary and exit with code 1.
**Rationale:** This approach prevents ugly tracebacks and follows CLI best practices for error reporting and exit codes.

### ADR 004: Decoupled Logic
**Status:** Accepted
**Context:** Core dice logic should be testable independent of the CLI.
**Decision:** Separate `roller.py` (logic) from `cli.py` (interface).
**Rationale:** Facilitates unit testing of parsing and rolling functions and allows for future API expansion.
