from unittest.mock import patch

import pytest
from typer.testing import CliRunner

try:
    from d20.cli import app
    from d20.roller import parse_dice, roll_advantage, roll_dice, roll_stat
except ImportError:
    app = None
    parse_dice = None
    roll_dice = None
    roll_advantage = None
    roll_stat = None

runner = CliRunner()


@pytest.mark.skipif(parse_dice is None, reason="d20 module not implemented")
def test_parse_dice_valid():
    assert parse_dice("3d6") == (3, 6)
    assert parse_dice("1d20") == (1, 20)
    assert parse_dice("10d100") == (10, 100)


@pytest.mark.skipif(parse_dice is None, reason="d20 module not implemented")
def test_parse_dice_invalid():
    invalid_inputs = [
        "invalid", "3d", "d6", "3d6d6", "abc",
        "0d6", "3d0", "0d0",
        "-1d6", "3d-6", "-1d-6",
    ]
    for inp in invalid_inputs:
        with pytest.raises(ValueError):
            parse_dice(inp)


@pytest.mark.skipif(roll_dice is None, reason="d20 module not implemented")
@patch("d20.roller.random.randint")
def test_roll_dice_logic(mock_randint):
    mock_randint.side_effect = [3, 4, 5]
    total, rolls = roll_dice(3, 6)
    assert total == 12
    assert rolls == [3, 4, 5]
    assert mock_randint.call_count == 3


@pytest.mark.skipif(roll_advantage is None, reason="d20 module not implemented")
@patch("d20.roller.random.randint")
def test_roll_advantage_keeps_highest(mock_randint):
    mock_randint.side_effect = [8, 15]
    kept, rolls = roll_advantage(20)
    assert kept == 15
    assert rolls == [8, 15]


@pytest.mark.skipif(roll_advantage is None, reason="d20 module not implemented")
@patch("d20.roller.random.randint")
def test_roll_disadvantage_keeps_lowest(mock_randint):
    mock_randint.side_effect = [8, 15]
    kept, rolls = roll_advantage(20, disadvantage=True)
    assert kept == 8
    assert rolls == [8, 15]


@pytest.mark.skipif(roll_stat is None, reason="d20 module not implemented")
@patch("d20.roller.random.randint")
def test_roll_stat_drops_lowest(mock_randint):
    mock_randint.side_effect = [2, 5, 4, 3]  # drop 2, keep 3+4+5=12
    total, rolls = roll_stat()
    assert total == 12
    assert rolls == [2, 5, 4, 3]


@pytest.mark.skipif(app is None, reason="d20 module not implemented")
def test_cli_help():
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "Usage" in result.stdout


@pytest.mark.skipif(app is None, reason="d20 module not implemented")
@patch("d20.roller.random.randint")
def test_cli_roll(mock_randint):
    mock_randint.side_effect = [10]
    result = runner.invoke(app, ["roll", "1d20"])
    assert result.exit_code == 0
    assert "10" in result.stdout


@pytest.mark.skipif(app is None, reason="d20 module not implemented")
def test_cli_invalid_input():
    result = runner.invoke(app, ["roll", "invalid"])
    assert result.exit_code == 1 or "Error" in result.stdout


@pytest.mark.skipif(app is None, reason="d20 module not implemented")
@patch("d20.roller.random.randint")
def test_cli_advantage(mock_randint):
    mock_randint.side_effect = [7, 18]
    result = runner.invoke(app, ["advantage"])
    assert result.exit_code == 0
    assert "18" in result.stdout


@pytest.mark.skipif(app is None, reason="d20 module not implemented")
@patch("d20.roller.random.randint")
def test_cli_disadvantage(mock_randint):
    mock_randint.side_effect = [7, 18]
    result = runner.invoke(app, ["advantage", "--disadvantage"])
    assert result.exit_code == 0
    assert "7" in result.stdout


@pytest.mark.skipif(app is None, reason="d20 module not implemented")
@patch("d20.roller.random.randint")
def test_cli_stats(mock_randint):
    # 6 stats × 4 rolls each = 24 values
    mock_randint.side_effect = [4, 3, 5, 2] * 6
    result = runner.invoke(app, ["stats"])
    assert result.exit_code == 0
    for stat in ["STR", "DEX", "CON", "INT", "WIS", "CHA"]:
        assert stat in result.stdout
