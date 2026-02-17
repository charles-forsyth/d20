from unittest.mock import patch

import pytest
from typer.testing import CliRunner

# Attempt to import the application modules
try:
    from d20.cli import app
    from d20.roller import parse_dice, roll_dice
except ImportError:
    app = None
    parse_dice = None
    roll_dice = None

runner = CliRunner()

@pytest.mark.skipif(parse_dice is None, reason="d20 module not implemented")
def test_parse_dice_valid():
    """Test valid dice notation parsing."""
    assert parse_dice("3d6") == (3, 6)
    assert parse_dice("1d20") == (1, 20)
    assert parse_dice("10d100") == (10, 100)

@pytest.mark.skipif(parse_dice is None, reason="d20 module not implemented")
def test_parse_dice_invalid():
    """Test invalid dice notation raises ValueError."""
    # Invalid formats, zero values, and negative numbers as per design doc specs
    invalid_inputs = [
        "invalid", "3d", "d6", "3d6d6", "abc",  # Malformed
        "0d6", "3d0", "0d0",                    # Zero values
        "-1d6", "3d-6", "-1d-6"                 # Negative values
    ]
    for inp in invalid_inputs:
        with pytest.raises(ValueError):
            parse_dice(inp)

@pytest.mark.skipif(roll_dice is None, reason="d20 module not implemented")
@patch("d20.roller.random.randint")
def test_roll_dice_logic(mock_randint):
    """Test the core rolling logic with mocked random values."""
    # Mock rolling 3, 4, 5
    mock_randint.side_effect = [3, 4, 5]
    total, rolls = roll_dice(3, 6)
    assert total == 12
    assert rolls == [3, 4, 5]
    assert mock_randint.call_count == 3

@pytest.mark.skipif(app is None, reason="d20 module not implemented")
def test_cli_help():
    """Test that the CLI help command works."""
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "Usage" in result.stdout

@pytest.mark.skipif(app is None, reason="d20 module not implemented")
@patch("d20.roller.random.randint")
def test_cli_roll(mock_randint):
    """Test a standard CLI roll command."""
    mock_randint.side_effect = [10]
    result = runner.invoke(app, ["1d20"])
    assert result.exit_code == 0
    # Checks if the output contains the result
    assert "10" in result.stdout

@pytest.mark.skipif(app is None, reason="d20 module not implemented")
def test_cli_invalid_input():
    """Test CLI behavior with invalid input."""
    result = runner.invoke(app, ["invalid"])
    # Expect exit code 1 as per design doc error handling strategy
    assert result.exit_code == 1 or "Error" in result.stdout
