"""Unit tests for demand prediction module (Role 1)."""

from demand_prediction import predict_demand


def test_predict_demand_with_event_and_stockout():
    result = predict_demand(
        hist_rice_sales=40,
        sold_out_early=True,
        unmet_rice_est=8,
        hist_noodle_sales=25,
        school_event=True,
        event_uplift_pct=20.0,
    )
    assert result["est_rice_demand"] == 57.6
    assert result["est_noodle_demand"] == 30.0
    assert result["stockout_risk"] is True
