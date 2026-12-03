"""Demand forecasting module (Role 1)."""

from typing import Dict


def predict_demand(
    hist_rice_sales: int,
    sold_out_early: bool,
    unmet_rice_est: int,
    hist_noodle_sales: int,
    school_event: bool,
    event_uplift_pct: float = 20.0,
) -> Dict[str, object]:
    """Estimate daily demand for chicken rice and chicken noodle soup."""
    multiplier = 1.0 + (event_uplift_pct / 100.0) if school_event else 1.0
    base_rice = hist_rice_sales + (unmet_rice_est if sold_out_early else 0)

    return {
        "est_rice_demand": round(base_rice * multiplier, 2),
        "est_noodle_demand": round(hist_noodle_sales * multiplier, 2),
        "stockout_risk": sold_out_early,
    }
