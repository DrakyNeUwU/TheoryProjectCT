"""Streamlit MVP for Smart Cafeteria Meal Planning Assistant (Role 2)."""

import pandas as pd
import streamlit as st

from meal_planning import allocate_meals
from preorder_management import adjust_preorders

st.set_page_config(page_title="Smart Cafeteria Assistant", layout="centered")
st.title("Smart Cafeteria Meal Planning Assistant")
st.caption("MVP Demo — Plan chicken rice and chicken noodle soup portions under capacity limits.")

st.sidebar.header("Input Data")
max_capacity = st.sidebar.number_input("Maximum meal capacity", min_value=1, max_value=500, value=65)

st.sidebar.subheader("Historical Comparable Day")
hist_rice = st.sidebar.number_input("Chicken rice – Historical sales", min_value=0, max_value=500, value=40)
sold_out_early = st.sidebar.checkbox("Rice sold out early (e.g. 11:45)", value=True)
unmet_rice = (
    st.sidebar.number_input("Estimated unmet rice requests", min_value=0, max_value=200, value=8)
    if sold_out_early
    else 0
)
hist_noodles = st.sidebar.number_input(
    "Chicken noodle soup – Historical sales", min_value=0, max_value=500, value=25
)

st.sidebar.subheader("Event & Preorders")
school_event = st.sidebar.checkbox("School event", value=True)
event_uplift_pct = (
    st.sidebar.slider("Event demand uplift (%)", min_value=0, max_value=100, value=20)
    if school_event
    else 0
)

fixed_rice = st.sidebar.number_input("Fixed preorders – Chicken rice", min_value=0, max_value=200, value=0)
fixed_noodles = st.sidebar.number_input(
    "Fixed preorders – Chicken noodle soup", min_value=0, max_value=200, value=0
)
switching_customers = st.sidebar.slider(
    "Customers switching to noodles (out of 4)", min_value=0, max_value=4, value=2
)

# Calculate adjusted demand
multiplier = 1.0 + (event_uplift_pct / 100.0)
base_rice = hist_rice + unmet_rice
est_rice_demand = max(0.0, (base_rice * multiplier) - switching_customers)
est_noodle_demand = max(0.0, (hist_noodles * multiplier) + switching_customers)

preorder_summary = adjust_preorders(
    fixed_rice=fixed_rice,
    fixed_noodles=fixed_noodles,
    switchable_to_noodles=switching_customers,
    max_switchable=4,
)

plan = allocate_meals(
    est_rice_demand=est_rice_demand,
    est_noodle_demand=est_noodle_demand,
    max_capacity=max_capacity,
    min_rice=preorder_summary["rice_min"],
    min_noodles=preorder_summary["noodle_min"],
)

st.subheader("Recommended Meal Plan")
col1, col2, col3 = st.columns(3)
col1.metric("Chicken rice", f"{plan['prep_rice']} portions")
col2.metric("Chicken noodle soup", f"{plan['prep_noodles']} portions")
col3.metric("Total portions", f"{plan['total_allocated']}/{max_capacity}")

if plan["exceeds_capacity"]:
    st.warning(plan["status_message"])
else:
    st.success(plan["status_message"])

comparison_df = pd.DataFrame(
    {
        "Dish": ["Chicken rice", "Chicken noodle soup"],
        "Estimated Demand": [round(est_rice_demand, 1), round(est_noodle_demand, 1)],
        "Recommended Portions": [plan["prep_rice"], plan["prep_noodles"]],
    }
)

st.subheader("Demand vs. Recommended Allocation")
st.dataframe(comparison_df, use_container_width=True, hide_index=True)
st.bar_chart(comparison_df.set_index("Dish"))
