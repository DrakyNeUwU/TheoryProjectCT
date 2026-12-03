"""Constrained meal portion allocation module (Role 2)."""

from typing import Dict


def allocate_meals(
    est_rice_demand: float,
    est_noodle_demand: float,
    max_capacity: int = 65,
    min_rice: int = 0,
    min_noodles: int = 0,
) -> Dict[str, object]:
    """Allocate chicken rice and chicken noodle soup portions within max_capacity."""
    if max_capacity < 0:
        raise ValueError("max_capacity must be non-negative.")
    if est_rice_demand < 0 or est_noodle_demand < 0:
        raise ValueError("Estimated demands must be non-negative.")
    if min_rice < 0 or min_noodles < 0:
        raise ValueError("Minimum preorders must be non-negative.")

    total_demand = est_rice_demand + est_noodle_demand
    exceeds_capacity = total_demand > max_capacity

    if total_demand == 0 or max_capacity == 0:
        return {
            "prep_rice": 0,
            "prep_noodles": 0,
            "total_allocated": 0,
            "total_estimated_demand": round(total_demand, 2),
            "exceeds_capacity": exceeds_capacity,
            "status_message": (
                "Estimated demand exceeds available capacity."
                if exceeds_capacity
                else "Demand fits within available capacity."
            ),
        }

    if not exceeds_capacity:
        prep_rice = max(min_rice, round(est_rice_demand))
        prep_noodles = max(min_noodles, round(est_noodle_demand))
        if prep_rice + prep_noodles > max_capacity:
            # Rounding pushed sum over capacity by 1
            if prep_rice >= prep_noodles and prep_rice > min_rice:
                prep_rice -= 1
            elif prep_noodles > min_noodles:
                prep_noodles -= 1
    else:
        total_min = min_rice + min_noodles
        if total_min >= max_capacity:
            rice_share = min_rice / total_min
            prep_rice = round(max_capacity * rice_share)
            prep_noodles = max_capacity - prep_rice
        else:
            remaining_cap = max_capacity - total_min
            rem_rice = max(0.0, est_rice_demand - min_rice)
            rem_noodles = max(0.0, est_noodle_demand - min_noodles)
            rem_total = rem_rice + rem_noodles

            if rem_total == 0:
                add_rice = remaining_cap // 2
            else:
                add_rice = round(remaining_cap * (rem_rice / rem_total))

            add_rice = min(remaining_cap, max(0, add_rice))
            add_noodles = remaining_cap - add_rice

            prep_rice = min_rice + add_rice
            prep_noodles = min_noodles + add_noodles

    return {
        "prep_rice": int(prep_rice),
        "prep_noodles": int(prep_noodles),
        "total_allocated": int(prep_rice + prep_noodles),
        "total_estimated_demand": round(total_demand, 2),
        "exceeds_capacity": exceeds_capacity,
        "status_message": (
            "Estimated demand exceeds available capacity."
            if exceeds_capacity
            else "Demand fits within available capacity."
        ),
    }
