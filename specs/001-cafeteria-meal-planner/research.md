# Research & Design Decisions: Smart Cafeteria Meal Planning Assistant

**Feature ID**: `001-cafeteria-meal-planner`  
**Branch**: `feature/meal-planning-app`

## 1. Decision: Streamlit MVP for Decision Support (`app.py`)

- **Decision**: Use a single-page Streamlit application (`st.set_page_config(page_title="Smart Cafeteria Assistant", layout="centered")`) with sidebar controls (`number_input`, `checkbox`, `slider`), 3-column `st.metric` cards, `st.warning`/`st.success` banners, `st.dataframe`, and `st.bar_chart`.
- **Rationale**:
  - Requires only `streamlit>=1.32.0` and `pandas>=2.0.0` (listed in `requirements.txt`), enabling rapid local execution (`streamlit run app.py`) with no separate frontend build pipeline.
  - Interactive sliders (`Event demand uplift (%)` and `Customers switching to noodles (out of 4)`) let the Cafeteria Manager immediately see how switching preorders and event uplift shift recommended portions under the `65`-portion cap.
- **Alternatives Considered**:
  - **CLI script only**: Rejected because interactive sensitivity analysis (`0–4` switchable customers, event uplift `%`) and side-by-side demand vs. allocation charts are central to the manager's morning workflow.
  - **REST API + SPA frontend**: Rejected as over-engineered for an MVP decision-support tool operated by a single Cafeteria Manager.

## 2. Decision: Censored Demand & Event Uplift Heuristic (`demand_prediction.py`, `app.py`)

- **Decision**: Model censored demand from the `11:45` stockout using an additive unmet-demand term (`base_rice = hist_rice_sales + (unmet_rice_est if sold_out_early else 0)`), then scale both dishes by `1.0 + (event_uplift_pct / 100.0)` when `school_event` is `True`.
- **Rationale**:
  - `data/sales.csv` contains a single comparable Monday (`2026-11-23`) where `chicken_rice` sold `40` portions and stopped at `11:45` (`sold_out_time = 11:45`), while `chicken_noodle_soup` sold `25` portions without selling out.
  - Because `40` is a right-censored observation (supply ran out before demand ended), using raw sales alone would under-forecast `chicken_rice`. Adding an explicit `unmet_rice_est` parameter (default `8` in `app.py` and `tests/test_prediction.py`) makes the assumption transparent and adjustable.
  - With `hist_rice_sales=40`, `sold_out_early=True`, `unmet_rice_est=8`, `hist_noodle_sales=25`, `school_event=True`, and `event_uplift_pct=20.0`, `predict_demand` yields `57.6` rice and `30.0` noodles (`87.6` total), directly demonstrating the over-capacity scenario against the `65`-portion cap.
- **Alternatives Considered**:
  - **Time-series or ML regression**: Rejected because `data/sales.csv` currently has only one historical day (`2026-11-23`), which is insufficient for statistical model training.
  - **Ignoring `sold_out_time`**: Rejected because it treats censored sales (`40`) as true unconstrained demand.

## 3. Decision: Two-Tier Constrained Integer Allocation (`meal_planning.py`)

- **Decision**: Implement `allocate_meals` as a deterministic two-tier integer allocator:
  1. **Under/at capacity (`total_demand <= max_capacity`)**: Round each dish's estimated demand, clamp up to `min_rice` / `min_noodles`, and decrement the larger dish by `1` if rounding pushes the sum above `max_capacity`.
  2. **Over capacity (`total_demand > max_capacity`)**: Reserve `min_rice` and `min_noodles` first (or scale proportionally if `total_min >= max_capacity`), then allocate `remaining_cap = max_capacity - total_min` proportionally to remaining unmet demand (`rem_rice / rem_total`), using `remaining_cap // 2` as a tie-breaker when `rem_total == 0`.
- **Rationale**:
  - Kitchen Staff need integer portion counts that strictly satisfy `prep_rice + prep_noodles <= max_capacity` (`65`).
  - Protecting `min_rice` and `min_noodles` prevents stockouts on committed fixed preorders, while proportional allocation of remaining capacity balances stockout risk across both dishes instead of starving one dish completely.
- **Alternatives Considered**:
  - **Greedy allocation to the highest-demand dish**: Rejected because it can zero out `chicken_noodle_soup` beyond preorders when `chicken_rice` demand is high.
  - **Linear programming (`scipy.optimize` / `pulp`)**: Rejected to avoid extra solver dependencies for a two-variable allocation problem that is solved cleanly in pure Python.

## 4. Decision: Switchable Preorder Bounds (`preorder_management.py`)

- **Decision**: Model preorders in `adjust_preorders` with separate `fixed_rice`, `fixed_noodles`, and `switchable_to_noodles` (default `max_switchable=4`), returning both scenario counts (`rice_preorders`, `noodle_preorders`) and min/max bounds (`rice_min`, `rice_max`, `noodle_min`, `noodle_max`).
- **Rationale**:
  - `data/preorders.csv` records `4` `chicken_rice` preorders with `switchable_to = chicken_noodle_soup` for `2026-11-30`.
  - Returning `rice_min = fixed_rice` and `noodle_min = fixed_noodles` allows `app.py` to pass hard preorder floors into `allocate_meals` while subtracting/adding `switching_customers` to `est_rice_demand` and `est_noodle_demand`.
- **Alternatives Considered**:
  - **Treating all 4 switchable preorders as fixed rice**: Rejected because up to `4` customers may switch to `chicken_noodle_soup`, which would overestimate rice floor and underestimate noodle demand.
