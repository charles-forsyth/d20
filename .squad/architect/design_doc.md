# Design Document: d20 CLI

## Project Overview
The `d20` project is a professional-grade Python command-line utility for simulating dice rolls. It implements the standard RPG dice notation (`NdS`) and provides calculated results directly to the terminal.

## Mission Objectives
- **Dice Parsing:** Parse `NdS` notation (e.g., `3d6`, `1d20`, `10d100`).
- **Calculation:** Sum the results of individual dice rolls.
- **Standards:** Adhere to modern Python packaging standards (`src/` layout).
- **Distribution:** Compatible with `uv tool install .` for global accessibility.
- **User Experience:** Comprehensive help documentation and robust input validation.

## System Architecture

### 1. Code Layout
The project follows the `src/` layout to enforce proper package isolation and testing.

```text
d20/
├── pyproject.toml
├── README.md
├── src/
│   └── d20/
│       ├── __init__.py
│       ├── __main__.py      # CLI Entry point
│       ├── cli.py           # Typer application definition
│       └── roller.py        # Dice rolling and parsing logic
└── tests/
    └── test_roller.py       # Unit tests for dice logic
```

### 2. Implementation Details
- **CLI Framework:** [Typer](https://typer.tiangolo.com/) for rich CLI features and type-hinted arguments.
- **Output Formatting:** [Rich](https://github.com/Textualize/rich) for color-coded results and formatted help text.
- **Dice Logic:**
  - **Parsing:** Regular expressions (`^(\d+)d(\d+)$`) to validate input strings.
  - **Rolling:** `random.SystemRandom` or `random.randint` for cryptographically secure or pseudo-random rolls as appropriate.
  - **Summation:** Aggregate individual rolls into a final total.

## Technical Specifications

### Input Validation
The tool must reject invalid inputs such as:
- Negative numbers (`-1d6`).
- Zero dice or zero-sided dice (`0d6`, `3d0`).
- Non-dice strings (`hello`, `3f6`).

### Error Handling
Errors will be caught and displayed using Rich's console formatting, providing clear feedback to the user without exposing stack traces unless in debug mode.

## Architectural Decision Records (ADRs)

### ADR 001: Package Structure (src/ layout)
**Context:** The project needs to be installable and maintainable.
**Decision:** Use the `src/` layout.
**Rationale:** Prevents accidental imports of local modules during testing and follows the PyPA recommended practice.

### ADR 002: Dependency Management (uv)
**Context:** Rapid development and reliable lockfiles are required.
**Decision:** Standardize on `uv` for environment management and installation.
**Rationale:** `uv` is significantly faster than traditional tools and ensures consistent environments across the squad.

### ADR 003: CLI Strategy (Typer + Rich)
**Context:** The mission requires a "professional" CLI.
**Decision:** Use `Typer` for structure and `Rich` for visuals.
**Rationale:** These tools provide high-quality defaults for help screens, error messages, and colorization with minimal boilerplate.

### ADR 004: Functional Parsing
**Context:** Dice notation is simple but rigid.
**Decision:** Use regex-based extraction in a dedicated `roller.py` module.
**Rationale:** Separates logic from the CLI interface, making the core functionality easily testable and reusable.
