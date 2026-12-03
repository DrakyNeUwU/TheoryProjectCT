"""Streamlit MVP for Smart Cafeteria Meal Planning Assistant (Role 2)."""

import math

import altair as alt
import pandas as pd
import streamlit as st

from meal_planning import allocate_meals
from preorder_management import adjust_preorders

try:
    from data_processing import load_sales_data
    from demand_prediction import predict_all_dishes

    HAS_M1_FORECAST = True
except ImportError:
    HAS_M1_FORECAST = False


def _fallback_predict_all_dishes(
    rice_records: list[dict],
    noodle_records: list[dict],
    event: bool,
    rice_beta: float,
    noodle_beta: float,
) -> dict[str, int]:
    """Fallback forecast matching M1's contract when M1's branch is not yet merged."""

    def _estimate(records: list[dict], beta: float) -> int:
        if not records:
            raise ValueError("Sales records cannot be empty.")
        total_weight = sum(float(r.get("weight", 1.0)) for r in records)
        if total_weight <= 0:
            raise ValueError("Total record weight must be positive.")

        weighted_sum = 0.0
        for rec in records:
            sales = float(rec["sales"])
            if sales < 0:
                raise ValueError("Sales must be non-negative.")
            sold_out = bool(rec.get("sold_out", False))
            unmet_evidence = bool(rec.get("unmet_evidence", False))
            unmet_demand = rec.get("unmet_demand")
            alpha = float(rec.get("alpha", 0.15))
            weight = float(rec.get("weight", 1.0))

            adjusted = sales
            if sold_out and unmet_evidence:
                if unmet_demand is not None:
                    adjusted += float(unmet_demand)
                else:
                    adjusted *= 1.0 + alpha
            weighted_sum += adjusted * weight

        base = weighted_sum / total_weight
        multiplier = 1.0 + (beta if event else 0.0)
        return int(math.ceil(base * multiplier))

    return {
        "est_rice_demand": _estimate(rice_records, rice_beta),
        "est_noodle_demand": _estimate(noodle_records, noodle_beta),
    }


def _apply_stitch_theme() -> None:
    """Apply clean light-mode card polish on top of .streamlit/config.toml."""
    st.markdown(
        """
        <style>
        [data-testid="stSidebar"] {
            border-right: 1px solid #E2E8F0;
        }
        div[data-testid="stMetric"] {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 12px;
            padding: 16px 20px;
        }
        div[data-testid="stProgress"] > div > div > div > div {
            background-color: #10B981;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


st.set_page_config(
    page_title="Smart Cafeteria Meal Planning Assistant",
    layout="wide",
)
_apply_stitch_theme()

# Sidebar: Daily Planning Inputs (340px-style control panel)
st.sidebar.header("Daily Planning Inputs")

st.sidebar.subheader("1. Kitchen Constraint")
max_capacity = st.sidebar.number_input(
    "Total Ingredient Capacity (portions)",
    min_value=1,
    max_value=500,
    value=65,
)

st.sidebar.subheader("2. Comparable Day Sales (Last Monday)")
use_csv_records = False
if HAS_M1_FORECAST:
    use_csv_records = st.sidebar.checkbox("Load historical records from data/sales.csv", value=False)

hist_rice = st.sidebar.number_input(
    "Chicken Rice Sold",
    min_value=0,
    max_value=500,
    value=40,
    disabled=use_csv_records,
)
sold_out_early = st.sidebar.checkbox(
    "Sold out at 11:45 (unmet demand unlogged)",
    value=True,
    disabled=use_csv_records,
)
rice_alpha = (
    st.sidebar.slider(
        "Sold-out adjustment alpha",
        min_value=0.0,
        max_value=0.5,
        value=0.15,
        step=0.05,
        disabled=use_csv_records,
    )
    if sold_out_early
    else 0.0
)
hist_noodles = st.sidebar.number_input(
    "Chicken Noodle Soup Sold (comparable day)",
    min_value=0,
    max_value=500,
    value=25,
    help="Problem statement does not specify noodle sales; enter comparable-day figure.",
    disabled=use_csv_records,
)

st.sidebar.subheader("3. Next Monday Factors & Preorders")
school_event = st.sidebar.checkbox("School Event Next Monday", value=True)
rice_beta = st.sidebar.slider(
    "Chicken Rice Event Beta",
    min_value=0.0,
    max_value=1.0,
    value=0.20,
    step=0.05,
    disabled=not school_event,
)
noodle_beta = st.sidebar.slider(
    "Chicken Noodle Soup Event Beta",
    min_value=0.0,
    max_value=1.0,
    value=0.20,
    step=0.05,
    disabled=not school_event,
)
fixed_rice = st.sidebar.number_input("Fixed Preorders – Chicken Rice", min_value=0, max_value=200, value=0)
fixed_noodles = st.sidebar.number_input(
    "Fixed Preorders – Chicken Noodle Soup", min_value=0, max_value=200, value=0
)
switching_customers = st.sidebar.slider(
    "Preordered Rice Switching to Noodles (out of 4)",
    min_value=0,
    max_value=4,
    value=2,
)

# Build or load M1 records and call predict_all_dishes contract
if use_csv_records and HAS_M1_FORECAST:
    sales_data = load_sales_data("data/sales.csv")
    rice_records = sales_data["chicken_rice"]
    noodle_records = sales_data["chicken_noodle_soup"]
    forecast_fn = predict_all_dishes
else:
    rice_records = [
        {
            "sales": hist_rice,
            "sold_out": sold_out_early,
            "unmet_evidence": sold_out_early,
            "unmet_demand": None,
            "alpha": rice_alpha,
            "weight": 1.0,
        }
    ]
    noodle_records = [
        {
            "sales": hist_noodles,
            "sold_out": False,
            "unmet_evidence": False,
            "unmet_demand": None,
            "alpha": 0.0,
            "weight": 1.0,
        }
    ]
    forecast_fn = predict_all_dishes if HAS_M1_FORECAST else _fallback_predict_all_dishes

raw_forecast = forecast_fn(
    rice_records=rice_records,
    noodle_records=noodle_records,
    event=school_event,
    rice_beta=rice_beta if school_event else 0.0,
    noodle_beta=noodle_beta if school_event else 0.0,
)

# Apply M2 preorder switches (0..4) and 65-portion capacity allocation
preorder_summary = adjust_preorders(
    fixed_rice=fixed_rice,
    fixed_noodles=fixed_noodles,
    switchable_to_noodles=switching_customers,
    max_switchable=4,
)

est_rice_demand = max(0, raw_forecast["est_rice_demand"] - switching_customers)
est_noodle_demand = max(0, raw_forecast["est_noodle_demand"] + switching_customers)

plan = allocate_meals(
    est_rice_demand=est_rice_demand,
    est_noodle_demand=est_noodle_demand,
    max_capacity=max_capacity,
    min_rice=preorder_summary["rice_min"],
    min_noodles=preorder_summary["noodle_min"],
)

# Top Header Bar
head_left, head_right = st.columns([4, 1.5])
with head_left:
    st.title("Smart Cafeteria Meal Planning Assistant")
    st.caption(
        f"Next Monday Planning · Shared Ingredient Cap: {max_capacity} Portions"
        + (" · School Event ON" if school_event else " · Regular Day")
    )
with head_right:
    st.write("")
    if st.button("Confirm Plan for Kitchen", type="primary", use_container_width=True):
        st.session_state["confirmed_plan"] = (
            f"Confirmed for Kitchen: {plan['prep_rice']} Chicken Rice + "
            f"{plan['prep_noodles']} Chicken Noodle Soup = {plan['total_allocated']}/{max_capacity} portions."
        )

if "confirmed_plan" in st.session_state:
    st.success(st.session_state["confirmed_plan"])

# Top Alert Banner
if plan["exceeds_capacity"]:
    st.warning(
        f"Chicken rice sold out at 11:45 last Monday. Estimated demand ({plan['total_estimated_demand']} portions) "
        f"exceeds available {max_capacity}-portion capacity — allocation balanced to reduce early stockouts and leftovers."
    )
else:
    st.info(plan["status_message"])

# Row of 3 KPI Cards
col1, col2, col3 = st.columns(3)
col1.metric(
    "Chicken Rice Prep",
    f"{plan['prep_rice']} portions",
    delta=f"-{switching_customers} switched to noodles" if switching_customers else "0 switches",
    delta_color="off",
)
col2.metric(
    "Chicken Noodle Soup Prep",
    f"{plan['prep_noodles']} portions",
    delta=f"+{switching_customers} switched preorders" if switching_customers else "0 switches",
    delta_color="off",
)
col3.metric(
    "Capacity Used",
    f"{plan['total_allocated']} / {max_capacity}",
    delta=f"{round((plan['total_allocated'] / max_capacity) * 100)}% allocated",
    delta_color="normal",
)
st.progress(min(1.0, plan["total_allocated"] / max_capacity))

# Main Visualization & Breakdown Row
chart_col, table_col = st.columns([1.2, 1])

with chart_col:
    st.subheader("Estimated Demand vs. Allocated Prep")
    chart_df = pd.DataFrame(
        {
            "Dish": [
                "Chicken Rice",
                "Chicken Rice",
                "Chicken Noodle Soup",
                "Chicken Noodle Soup",
            ],
            "Type": [
                "Estimated Demand",
                "Recommended Portions",
                "Estimated Demand",
                "Recommended Portions",
            ],
            "Portions": [
                est_rice_demand,
                plan["prep_rice"],
                est_noodle_demand,
                plan["prep_noodles"],
            ],
        }
    )
    grouped_chart = (
        alt.Chart(chart_df)
        .mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4)
        .encode(
            x=alt.X("Dish:N", axis=alt.Axis(labelAngle=0, title=None)),
            xOffset="Type:N",
            y=alt.Y("Portions:Q", title="Portions"),
            color=alt.Color(
                "Type:N",
                scale=alt.Scale(
                    domain=["Estimated Demand", "Recommended Portions"],
                    range=["#94A3B8", "#047857"],
                ),
                legend=alt.Legend(orient="bottom", title=None),
            ),
            tooltip=["Dish", "Type", "Portions"],
        )
        .properties(height=280)
    )
    st.altair_chart(grouped_chart, use_container_width=True)

with table_col:
    st.subheader("Switch Sensitivity (0 / 2 / 4 Switches)")
    scenario_rows = []
    for sw in (0, 2, 4):
        sw_pre = adjust_preorders(
            fixed_rice=fixed_rice,
            fixed_noodles=fixed_noodles,
            switchable_to_noodles=sw,
            max_switchable=4,
        )
        sw_rice_dem = max(0, raw_forecast["est_rice_demand"] - sw)
        sw_noodle_dem = max(0, raw_forecast["est_noodle_demand"] + sw)
        sw_plan = allocate_meals(
            est_rice_demand=sw_rice_dem,
            est_noodle_demand=sw_noodle_dem,
            max_capacity=max_capacity,
            min_rice=sw_pre["rice_min"],
            min_noodles=sw_pre["noodle_min"],
        )
        scenario_rows.append(
            {
                "Scenario": f"{sw} / 4 switches",
                "Chicken Rice": sw_plan["prep_rice"],
                "Chicken Noodle Soup": sw_plan["prep_noodles"],
                "Total": f"{sw_plan['total_allocated']}/{max_capacity}",
            }
        )
    st.dataframe(pd.DataFrame(scenario_rows), use_container_width=True, hide_index=True)
