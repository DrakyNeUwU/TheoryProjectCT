# Module & UI Contracts: Smart Cafeteria Meal Planning Assistant (Role 2 / M2 Scope)

This document specifies the exact Python module interfaces and Streamlit UI contracts observed in `C:\Code\Code\TDTT\TheoryProject\TheoryProjectCT`.

> **Scope Boundary**: Role 2 (M2) owns `app.py`, `meal_planning.py`, `preorder_management.py`, `tests/test_planning.py`, `README.md`, `requirements.txt`, and M2 report sections. Role 1 (M1) modules (`data_processing.py`, `demand_prediction.py`, `data/*.csv`) are **read-only input dependencies / interface boundaries**—do not plan M1 implementation tasks.

## 1. Python Module Contracts

### 1.1 `data_processing.py` (Role 1 — Read-Only Input Dependency)

```python
def load_sales(csv_path: str = "data/sales.csv") -> pd.DataFrame
```
- **Purpose**: Load historical daily dish sales from CSV using `pandas.read_csv(Path(csv_path))`.
- **Expected Columns**: `date`, `day_of_week`, `dish`, `portions_sold`, `sold_out_time`, `school_event`.
- **Raises**: `FileNotFoundError` if `csv_path` does not exist.

```python
def load_preorders(csv_path: str = "data/preorders.csv") -> pd.DataFrame
```
- **Purpose**: Load preorder records from CSV using `pandas.read_csv(Path(csv_path))`.
- **Expected Columns**: `date`, `dish`, `quantity`, `switchable_to`.
- **Raises**: `FileNotFoundError` if `csv_path` does not exist.

---

### 1.2 `demand_prediction.py` (Role 1 — Read-Only Input Dependency)

```python
def predict_demand(
    hist_rice_sales: int,
    sold_out_early: bool,
    unmet_rice_est: int,
    hist_noodle_sales: int,
    school_event: bool,
    event_uplift_pct: float = 20.0,
) -> Dict[str, object]
```
- **Returns**:
  - `"est_rice_demand"`: `float` — `round((hist_rice_sales + (unmet_rice_est if sold_out_early else 0)) * multiplier, 2)`
  - `"est_noodle_demand"`: `float` — `round(hist_noodle_sales * multiplier, 2)`
  - `"stockout_risk"`: `bool` — equals `sold_out_early`
- **Where**: `multiplier = 1.0 + (event_uplift_pct / 100.0) if school_event else 1.0`.

---

### 1.3 `preorder_management.py` (Role 2)

```python
def adjust_preorders(
    fixed_rice: int,
    fixed_noodles: int,
    switchable_to_noodles: int,
    max_switchable: int = 4,
) -> Dict[str, int]
```
- **Validation**:
  - Raises `ValueError("Preorder counts must be non-negative.")` if `fixed_rice < 0`, `fixed_noodles < 0`, or `max_switchable < 0`.
  - Raises `ValueError(f"switchable_to_noodles must be between 0 and {max_switchable}.")` if `not 0 <= switchable_to_noodles <= max_switchable`.
- **Returns**:
  - `"rice_preorders"`: `int`
  - `"noodle_preorders"`: `int`
  - `"rice_min"`: `int`
  - `"rice_max"`: `int`
  - `"noodle_min"`: `int`
  - `"noodle_max"`: `int`

---

### 1.4 `meal_planning.py` (Role 2)

```python
def allocate_meals(
    est_rice_demand: float,
    est_noodle_demand: float,
    max_capacity: int = 65,
    min_rice: int = 0,
    min_noodles: int = 0,
) -> Dict[str, object]
```
- **Validation**:
  - Raises `ValueError("max_capacity must be non-negative.")` if `max_capacity < 0`.
  - Raises `ValueError("Estimated demands must be non-negative.")` if `est_rice_demand < 0` or `est_noodle_demand < 0`.
  - Raises `ValueError("Minimum preorders must be non-negative.")` if `min_rice < 0` or `min_noodles < 0`.
- **Returns**:
  - `"prep_rice"`: `int`
  - `"prep_noodles"`: `int`
  - `"total_allocated"`: `int` (`prep_rice + prep_noodles`)
  - `"total_estimated_demand"`: `float` (`round(est_rice_demand + est_noodle_demand, 2)`)
  - `"exceeds_capacity"`: `bool` (`est_rice_demand + est_noodle_demand > max_capacity`)
  - `"status_message"`: `str` (`"Estimated demand exceeds available capacity."` when `exceeds_capacity` is `True`, else `"Demand fits within available capacity."`)

---

## 2. Streamlit UI Contract (`app.py`, Role 2)

### 2.1 Page Configuration & Header
- `st.set_page_config(page_title="Smart Cafeteria Assistant", layout="centered")`
- Title: `"Smart Cafeteria Meal Planning Assistant"`
- Caption: `"MVP Demo — Plan chicken rice and chicken noodle soup portions under capacity limits."`

### 2.2 Sidebar Inputs (`st.sidebar`)

| Variable | Widget | Label | Bounds | Default |
| :--- | :--- | :--- | :--- | :--- |
| `max_capacity` | `number_input` | `"Maximum meal capacity"` | `1..500` | `65` |
| `hist_rice` | `number_input` | `"Chicken rice – Historical sales"` | `0..500` | `40` |
| `sold_out_early` | `checkbox` | `"Rice sold out early (e.g. 11:45)"` | `bool` | `True` |
| `unmet_rice` | `number_input` | `"Estimated unmet rice requests"` (shown when `sold_out_early` is `True`; else `0`) | `0..200` | `8` |
| `hist_noodles` | `number_input` | `"Chicken noodle soup – Historical sales"` | `0..500` | `25` |
| `school_event` | `checkbox` | `"School event"` | `bool` | `True` |
| `event_uplift_pct` | `slider` | `"Event demand uplift (%)"` (shown when `school_event` is `True`; else `0`) | `0..100` | `20` |
| `fixed_rice` | `number_input` | `"Fixed preorders – Chicken rice"` | `0..200` | `0` |
| `fixed_noodles` | `number_input` | `"Fixed preorders – Chicken noodle soup"` | `0..200` | `0` |
| `switching_customers` | `slider` | `"Customers switching to noodles (out of 4)"` | `0..4` | `2` |

### 2.3 Computation Flow in `app.py`
1. Computes adjusted demand inline:
   - `multiplier = 1.0 + (event_uplift_pct / 100.0)`
   - `base_rice = hist_rice + unmet_rice`
   - `est_rice_demand = max(0.0, (base_rice * multiplier) - switching_customers)`
   - `est_noodle_demand = max(0.0, (hist_noodles * multiplier) + switching_customers)`
2. Calls `adjust_preorders(fixed_rice=fixed_rice, fixed_noodles=fixed_noodles, switchable_to_noodles=switching_customers, max_switchable=4)`.
3. Calls `allocate_meals(est_rice_demand=est_rice_demand, est_noodle_demand=est_noodle_demand, max_capacity=max_capacity, min_rice=preorder_summary["rice_min"], min_noodles=preorder_summary["noodle_min"])`.

### 2.4 Main Panel Outputs
- **KPI Metrics** (`st.columns(3)` under `"Recommended Meal Plan"`):
  - `"Chicken rice"`: `f"{plan['prep_rice']} portions"`
  - `"Chicken noodle soup"`: `f"{plan['prep_noodles']} portions"`
  - `"Total portions"`: `f"{plan['total_allocated']}/{max_capacity}"`
- **Status Banner**: `st.warning(plan["status_message"])` if `plan["exceeds_capacity"]`, else `st.success(plan["status_message"])`.
- **Comparison Table & Chart** (under `"Demand vs. Recommended Allocation"`):
  - `st.dataframe(comparison_df, use_container_width=True, hide_index=True)` with columns `"Dish"`, `"Estimated Demand"`, `"Recommended Portions"`.
  - `st.bar_chart(comparison_df.set_index("Dish"))`.
