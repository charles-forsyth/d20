import random
import re


def roll_advantage(num_sides: int, disadvantage: bool = False) -> tuple[int, list[int]]:
    rolls = [random.randint(1, num_sides), random.randint(1, num_sides)]
    kept = min(rolls) if disadvantage else max(rolls)
    return kept, rolls


def roll_stat() -> tuple[int, list[int]]:
    rolls = [random.randint(1, 6) for _ in range(4)]
    kept = sorted(rolls)[1:]  # drop lowest
    return sum(kept), rolls


def parse_dice(notation: str) -> tuple[int, int]:
    """
    Parse standard dice notation (e.g., '3d6') into number of dice and sides.
    
    Args:
        notation: A string like '3d6', '1d20', '10d100'.
        
    Returns:
        A tuple of (num_dice, num_sides).
        
    Raises:
        ValueError: If the notation is invalid.
    """
    match = re.match(r"^(\d+)d(\d+)$", notation)
    if not match:
        raise ValueError(
            f"Invalid dice notation: '{notation}'. Must be in format 'NdS'."
        )
    
    num_dice = int(match.group(1))
    num_sides = int(match.group(2))
    
    if num_dice <= 0 or num_sides <= 0:
        raise ValueError("Number of dice and sides must be positive integers.")
        
    return num_dice, num_sides

def roll_dice(num_dice: int, num_sides: int) -> tuple[int, list[int]]:
    """
    Roll the specified number of dice with the given number of sides.
    
    Args:
        num_dice: The number of dice to roll.
        num_sides: The number of sides on each die.
        
    Returns:
        A tuple of (total_sum, list_of_rolls).
    """
    rolls = [random.randint(1, num_sides) for _ in range(num_dice)]
    total = sum(rolls)
    return total, rolls
