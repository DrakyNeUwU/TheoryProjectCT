# Data Model: Smart Cafeteria Meal Planning Assistant (Role 2 / M2 Scope)

This document defines the exact data entities, fields, validation rules, and state transitions observed in `C:\Code\Code\TDTT\TheoryProject\TheoryProjectCT`.

> **Scope Boundary**: This plan is scoped strictly to **Role 2 (M2)**: `app.py`, `meal_planning.py`, `preorder_management.py`, `tests/test_planning.py`, `README.md`, `requirements.txt`, and M2 report sections. **Role 1 (M1)** modules (`data_processing.py`, `demand_prediction.py`, `data/sales.csv`, `data/preorders.csv`) are documented below solely as **read-only input dependencies / interface boundaries**—no implementation tasks are planned for M1.

## 1. Read-Only M1 Input Dependencies (Interface Boundaries)

### 1.1 `SalesRecord` (`data/sales.csv`)

Loaded by `load_sales()` in `data_processing.py` as a `pandas.DataFrame`.

| Column | Observed Type | Example Value | Validation / Constraints |
| :--- | :--- | :--- | :--- |
| `date` | `str` (ISO `YYYY-MM-DD`) | `2026-11-23` | Non-empty calendar date string |
| `day_of_week` | `str` | `Monday` | Day name corresponding to `date` |
| `dish` | `str` | `chicken_rice`, `chicken_noodle_soup` | Dish identifier |
| `portions_sold` | `int` | `40`, `25` | Non-negative integer (`>= 0`) |
| `sold_out_time` | `str` (`HH:MM`) or empty | `11:45`, `` | Present when dish stocked out early; empty/`NaN` otherwise |
| `school_event` | `bool` / `str` | `false` | Boolean flag indicating whether a school event occurred |

### 1.2 `PreorderRecord` (`data/preorders.csv`)

Loaded by `load_preorders()` in `data_processing.py` as a `pandas.DataFrame`.

| Column | Observed Type | Example Value | Validation / Constraints |
| :--- | :--- | :--- | :--- |
| `date` | `str` (ISO `YYYY-MM-DD`) | `2026-11-30` | Non-empty calendar date string |
| `dish` | `str` | `chicken_rice` | Preordered dish identifier |
| `quantity` | `int` | `4` | Non-negative integer (`>= 0`) |
| `switchable_to` | `str` | `chicken_noodle_soup` | Target dish if customers switch |

---

## 2. Domain & Computation Entities

### 2.1 `DemandForecastInput` & `DemandForecastResult` (`demand_prediction.py`)

Used by `predict_demand()`.

| Entity | Field | Type | Default | Validation / Notes |
| :--- | :--- | :--- | :--- | :--- |
| Input | `hist_rice_sales` | `int` | — | Historical chicken rice portions sold |
| Input | `sold_out_early` | `bool` | — | Whether chicken rice stocked out before service end |
| Input | `unmet_rice_est` | `int` | — | Estimated unmet chicken rice requests after stockout |
| Input | `hist_noodle_sales` | `int` | — | Historical chicken noodle soup portions sold |
| Input | `school_event` | `bool` | — | Whether a school event applies to the target day |
| Input | `event_uplift_pct` | `float` | `20.0` | Percentage uplift applied when `school_event` is `True` |
| Output | `est_rice_demand` | `float` | — | `round(base_rice * multiplier, 2)` |
| Output | `est_noodle_demand` | `float` | — | `round(hist_noodle_sales * multiplier, 2)` |
| Output | `stockout_risk` | `bool` | — | Mirrors `sold_out_early` |

### 2.2 `PreorderAdjustmentInput` & `PreorderSummary` (`preorder_management.py`)

Used by `adjust_preorders()`.

| Entity | Field | Type | Default | Validation / Constraints |
| :--- | :--- | :--- | :--- | :--- |
| Input | `fixed_rice` | `int` | — | Must satisfy `fixed_rice >= 0` (`ValueError` otherwise) |
| Input | `fixed_noodles` | `int` | — | Must satisfy `fixed_noodles >= 0` (`ValueError` otherwise) |
| Input | `switchable_to_noodles` | `int` | — | Must satisfy `0 <= switchable_to_noodles <= max_switchable` (`ValueError` otherwise) |
| Input | `max_switchable` | `int` | `4` | Must satisfy `max_switchable >= 0` (`ValueError` otherwise) |
| Output | `rice_preorders` | `int` | — | `fixed_rice + (max_switchable - switchable_to_noodles)` |
| Output | `noodle_preorders` | `int` | — | `fixed_noodles + switchable_to_noodles` |
| Output | `rice_min` | `int` | — | `fixed_rice` |
| Output | `rice_max` | `int` | — | `fixed_rice + max_switchable` |
| Output | `noodle_min` | `int` | — | `fixed_noodles` |
| Output | `noodle_max` | `int` | — | `fixed_noodles + max_switchable` |

### 2.3 `MealAllocationInput` & `MealPlan` (`meal_planning.py`)

Used by `allocate_meals()`.

| Entity | Field | Type | Default | Validation / Constraints |
| :--- | :--- | :--- | :--- | :--- |
| Input | `est_rice_demand` | `float` | — | Must satisfy `est_rice_demand >= 0` (`ValueError` otherwise) |
| Input | `est_noodle_demand` | `float` | — | Must satisfy `est_noodle_demand >= 0` (`ValueError` otherwise) |
| Input | `max_capacity` | `int` | `65` | Must satisfy `max_capacity >= 0` (`ValueError` otherwise) |
| Input | `min_rice` | `int` | `0` | Must satisfy `min_rice >= 0` (`ValueError` otherwise) |
| Input | `min_noodles` | `int` | `0` | Must satisfy `min_noodles >= 0` (`ValueError` otherwise) |
| Output | `prep_rice` | `int` | — | Recommended chicken rice portions to prepare |
| Output | `prep_noodles` | `int` | — | Recommended chicken noodle soup portions to prepare |
| Output | `total_allocated` | `int` | — | `prep_rice + prep_noodles` |
| Output | `total_estimated_demand` | `float` | — | `round(est_rice_demand + est_noodle_demand, 2)` |
| Output | `exceeds_capacity` | `bool` | — | `total_demand > max_capacity` |
| Output | `status_message` | `str` | — | `"Estimated demand exceeds available capacity."` or `"Demand fits within available capacity."` |

---

## 3. State Transitions

### 3.1 Demand Estimation States (`predict_demand`)

1. **Stockout Censoring State**:
   - `sold_out_early == False` -> `base_rice = hist_rice_sales`
   - `sold_out_early == True` -> `base_rice = hist_rice_sales + unmet_rice_est`
2. **Event Uplift State**:
   - `school_event == False` -> `multiplier = 1.0`
   - `school_event == True` -> `multiplier = 1.0 + (event_uplift_pct / 100.0)`

### 3.2 Preorder Switching States (`adjust_preorders`)

- `switchable_to_noodles` moves across `[0, max_switchable]` (default `0..4`):
  - At `0`: `rice_preorders = rice_max` (`fixed_rice + max_switchable`), `noodle_preorders = noodle_min` (`fixed_noodles`).
  - At `k` (`0 <= k <= max_switchable`): `rice_preorders = fixed_rice + (max_switchable - k)`, `noodle_preorders = fixed_noodles + k`.
  - At `max_switchable`: `rice_preorders = rice_min` (`fixed_rice`), `noodle_preorders = noodle_max` (`fixed_noodles + max_switchable`).

### 3.3 Capacity Allocation Regimes (`allocate_meals`)

1. **Zero Demand or Zero Capacity** (`total_demand == 0 or max_capacity == 0`):
   - `prep_rice = 0`, `prep_noodles = 0`, `total_allocated = 0`.
2. **Within Capacity** (`total_demand <= max_capacity`, i.e., `exceeds_capacity == False`):
   - `prep_rice = max(min_rice, round(est_rice_demand))`
   - `prep_noodles = max(min_noodles, round(est_noodle_demand))`
   - If rounding causes `prep_rice + prep_noodles > max_capacity`, decrements the larger (or `prep_noodles` if tied/constrained) by `1` while respecting `min_rice` / `min_noodles`.
3. **Over Capacity** (`total_demand > max_capacity`, i.e., `exceeds_capacity == True`):
   - **Minimums Saturate Capacity** (`min_rice + min_noodles >= max_capacity`):
     - `rice_share = min_rice / (min_rice + min_noodles)`
     - `prep_rice = round(max_capacity * rice_share)`
     - `prep_noodles = max_capacity - prep_rice`
   - **Residual Proportional Split** (`min_rice + min_noodles < max_capacity`):
     - Guarantees `min_rice` and `min_noodles`, then distributes `remaining_cap = max_capacity - (min_rice + min_noodles)` proportionally to `rem_rice = max(0.0, est_rice_demand - min_rice)` and `rem_noodles = max(0.0, est_noodle_demand - min_noodles)` (or `remaining_cap // 2` if `rem_rice + rem_noodles == 0`).
