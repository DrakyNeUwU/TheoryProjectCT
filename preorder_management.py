"""Preorder management module for handling switchable meal preorders (Role 2)."""

from typing import Dict


def adjust_preorders(
    fixed_rice: int,
    fixed_noodles: int,
    switchable_to_noodles: int,
    max_switchable: int = 4,
) -> Dict[str, int]:
    """Calculate preorder counts and min/max bounds when customers switch from rice to noodles."""
    if fixed_rice < 0 or fixed_noodles < 0 or max_switchable < 0:
        raise ValueError("Preorder counts must be non-negative.")
    if not 0 <= switchable_to_noodles <= max_switchable:
        raise ValueError(
            f"switchable_to_noodles must be between 0 and {max_switchable}."
        )

    rice_from_switchable = max_switchable - switchable_to_noodles
    rice_preorders = fixed_rice + rice_from_switchable
    noodle_preorders = fixed_noodles + switchable_to_noodles

    return {
        "rice_preorders": rice_preorders,
        "noodle_preorders": noodle_preorders,
        "rice_min": fixed_rice,
        "rice_max": fixed_rice + max_switchable,
        "noodle_min": fixed_noodles,
        "noodle_max": fixed_noodles + max_switchable,
    }
