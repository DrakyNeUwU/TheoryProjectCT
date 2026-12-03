# Specification: Smart Cafeteria Meal Planning Assistant

**Feature ID**: `001-cafeteria-meal-planner`  
**Branch**: `feature/meal-planning-app`  
**Scope**: Role 2 (M2) only — `app.py`, `meal_planning.py`, `preorder_management.py`, `tests/test_planning.py`, `README.md`, `requirements.txt`, and M2 report sections (`Section_4_5_Report.md`). Role 1 (M1) files (`data_processing.py`, `demand_prediction.py`, `data/sales.csv`, `data/preorders.csv`, `tests/test_prediction.py`) are strictly read-only input dependencies / interface boundaries.  
**Status**: Baseline Implemented & Verified (`6 passed` via `py -3.14 -m pytest -v`)

## 1. Problem Context (Topic 3)

The cafeteria serves two chicken-based dishes that share a daily ingredient capacity cap of **65 portions**:
- `chicken_rice`
- `chicken_noodle_soup`

Observed operational data in `data/sales.csv` and `data/preorders.csv`:
- **Last Monday (`2026-11-23`)**: `40` portions of `chicken_rice` sold out early at `11:45` (`sold_out_time = 11:45`, `school_event = false`), leaving unmet demand afterward, while `25` portions of `chicken_noodle_soup` were sold.
- **Next Monday (`2026-11-30`)**: A school event is scheduled (`school_event = true`), increasing expected demand. In `data/preorders.csv`, `4` customers who preordered `chicken_rice` have `switchable_to = chicken_noodle_soup`, meaning `0` to `4` of those preorders may shift to `chicken_noodle_soup`.

## 2. Actors

- **Cafeteria Manager (Primary Actor)**: Configures daily capacity, historical comparable-day inputs, school event uplift, and preorder switch scenarios in `app.py`; reviews recommended portions, capacity warnings, and demand-vs-allocation charts; confirms the final plan.
- **Kitchen Staff (Secondary Actor)**: Receives the confirmed integer portion counts (`prep_rice` and `prep_noodles`, totaling `<= 65`) for preparation.

## 3. User Stories

### US1: Configure Daily Capacity and Censored Historical Demand
**As a** Cafeteria Manager,  
**I want** to input the shared `max_capacity` (default `65`), historical sales (`hist_rice` default `40`, `hist_noodles` default `25`), early stockout indicator (`sold_out_early` default `True`), and estimated unmet rice requests (`unmet_rice` default `8`),  
**So that** the forecast accounts for censored demand when `chicken_rice` sold out at `11:45`.

**Acceptance Criteria**:
- When `sold_out_early` is `True`, `unmet_rice` is added to historical `chicken_rice` sales before applying event uplift.
- When `sold_out_early` is `False`, `unmet_rice` is treated as `0`.

### US2: Apply School Event Demand Uplift
**As a** Cafeteria Manager,  
**I want** to toggle `school_event` (default `True`) and adjust `event_uplift_pct` (default `20`, range `0–100`),  
**So that** expected demand reflects increased footfall on school event days.

**Acceptance Criteria**:
- Multiplier equals `1.0 + (event_uplift_pct / 100.0)` when `school_event` is `True`, and `1.0` when `False`.
- Both `chicken_rice` and `chicken_noodle_soup` base demands scale by this multiplier.

### US3: Simulate Switchable Preorders
**As a** Cafeteria Manager,  
**I want** to enter `fixed_rice`, `fixed_noodles`, and adjust `switching_customers` (`0–4`) using `adjust_preorders` in `preorder_management.py`,  
**So that** I can evaluate how `0` to `4` customers switching from `chicken_rice` to `chicken_noodle_soup` affects preorder floors and dish demand.

**Acceptance Criteria**:
- `adjust_preorders` returns `rice_preorders`, `noodle_preorders`, `rice_min`, `rice_max`, `noodle_min`, and `noodle_max`.
- `rice_min` equals `fixed_rice` and `noodle_min` equals `fixed_noodles`.
- Invalid `switchable_to_noodles` outside `[0, max_switchable]` or negative preorder counts raise `ValueError`.

### US4: Allocate Portions Within the 65-Portion Shared Cap
**As a** Cafeteria Manager,  
**I want** `allocate_meals` in `meal_planning.py` to compute integer `prep_rice` and `prep_noodles` within `max_capacity`,  
**So that** total prepared portions never exceed `65`, fixed preorders are protected, and remaining capacity is balanced against estimated demand.

**Acceptance Criteria**:
- `prep_rice + prep_noodles <= max_capacity` always holds.
- When total estimated demand exceeds `max_capacity`, `exceeds_capacity` is `True` and `status_message` warns `"Estimated demand exceeds available capacity."`.
- When total estimated demand fits within `max_capacity`, `exceeds_capacity` is `False` and `status_message` reports `"Demand fits within available capacity."`.
- Fixed preorder minimums (`min_rice`, `min_noodles`) are respected whenever `min_rice + min_noodles <= max_capacity`.

### US5: View Recommended Plan and Comparison Charts
**As a** Cafeteria Manager,  
**I want** `app.py` to display metric cards (`Chicken rice`, `Chicken noodle soup`, `Total portions`), a capacity status banner, a comparison table, and a bar chart,  
**So that** I can verify the allocation at a glance before sending it to Kitchen Staff.

**Acceptance Criteria**:
- Three `st.columns(3)` metrics show `prep_rice`, `prep_noodles`, and `total_allocated/max_capacity`.
- A `pandas.DataFrame` comparison table (`Dish`, `Estimated Demand`, `Recommended Portions`) and `st.bar_chart` render below the metrics.

## 4. Role 2 (M2) Functional Requirements

- **FR-1**: `preorder_management.py` MUST provide `adjust_preorders(fixed_rice, fixed_noodles, switchable_to_noodles, max_switchable=4)` returning `rice_preorders`, `noodle_preorders`, `rice_min`, `rice_max`, `noodle_min`, and `noodle_max`.
- **FR-2**: `meal_planning.py` MUST provide `allocate_meals(est_rice_demand, est_noodle_demand, max_capacity=65, min_rice=0, min_noodles=0)` returning `prep_rice`, `prep_noodles`, `total_allocated`, `total_estimated_demand`, `exceeds_capacity`, and `status_message`.
- **FR-3**: `app.py` MUST expose Streamlit sidebar controls for capacity, historical sales, early stockout, unmet rice estimate, school event uplift, fixed preorders, and `0–4` switching customers, and render metrics, status alert, comparison `st.dataframe`, and `st.bar_chart`.
- **FR-4**: `tests/test_planning.py` MUST verify `adjust_preorders` (including `0`/`4` switches and `ValueError` on invalid switch counts) and `allocate_meals` (capacity cap, under-capacity, and minimum preorder floors).

### Read-Only M1 Input Dependencies & Interface Boundaries (Out of Scope for M2 Tasks)
- `data/sales.csv` and `data/preorders.csv` provide the baseline Topic 3 scenario values (`40` `chicken_rice` sold out at `11:45`, `25` `chicken_noodle_soup`, `4` switchable preorders).
- `data_processing.py` (`load_sales`, `load_preorders`) and `demand_prediction.py` (`predict_demand`) are M1-owned read-only interfaces. Currently `app.py` computes `multiplier`, `base_rice`, `est_rice_demand`, and `est_noodle_demand` inline (lines 45–48) rather than importing M1 modules; any future M2 wiring must treat M1's signatures as read-only boundaries.

## 5. Edge Cases & Validation Rules

| Case | Module / Function | Observed Behavior |
| :--- | :--- | :--- |
| Negative `max_capacity`, demands, or minimums | `meal_planning.allocate_meals` | Raises `ValueError` |
| Negative `fixed_rice`, `fixed_noodles`, or `max_switchable` | `preorder_management.adjust_preorders` | Raises `ValueError` |
| `switchable_to_noodles` outside `[0, max_switchable]` | `preorder_management.adjust_preorders` | Raises `ValueError` |
| `total_demand == 0` or `max_capacity == 0` | `meal_planning.allocate_meals` | Returns `0` for `prep_rice`, `prep_noodles`, `total_allocated` |
| Under-capacity rounding pushes `prep_rice + prep_noodles > max_capacity` | `meal_planning.allocate_meals` | Decrements the larger dish by `1` while respecting `min_rice` / `min_noodles` |
| Over-capacity and `min_rice + min_noodles >= max_capacity` | `meal_planning.allocate_meals` | Allocates `max_capacity` proportionally to `min_rice / (min_rice + min_noodles)` |
| Over-capacity, `total_min < max_capacity`, and `rem_total == 0` | `meal_planning.allocate_meals` | Splits `remaining_cap` as `remaining_cap // 2` to rice and remainder to noodles |
