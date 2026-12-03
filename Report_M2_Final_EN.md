# Smart Cafeteria Meal Planning Assistant — Clean Report Sections (M2 + Shared Final Sections)

---

## 1. Group Members

### 1.1. Information

| Field | Value |
| :--- | :--- |
| Course | Computational Thinking |
| Class | 25C07 |
| Lecturer | Teacher: Võ Nhật Tân |
| Group | 25127151-25127375 |
| Members | Nguyễn Ngọc Anh Thư - Nguyễn Huy Khánh |

### 1.2. Contribution

| Student | MSSV | Contribution (%) |
| :--- | :--- | :---: |
| NGUYEN NGOC ANH THU | 25127151 | 50 |
| NGUYEN HUY KHANH | 25127375 | 50 |
| TOTAL | | 100 |

---

## 4. Use Case Diagram

### 4.1. Actors

* **Primary Actor – Cafeteria Manager:** Operates the planning application each morning; enters daily parameters (maximum ingredient capacity, historical comparable-day sales, and school event status), reviews demand forecasts, adjusts the number of preordering customers switching from chicken rice to chicken noodle soup, and finalizes the daily meal plan.
* **Secondary Actor – Kitchen Staff:** Receives the finalized meal plan (exact portion counts for chicken rice and chicken noodle soup) to prepare for lunch service.

### 4.2. Main Use Cases

| Use Case ID | Use Case Name | Short Description |
| :--- | :--- | :--- |
| UC1 | Input Daily Parameters | Enter maximum ingredient capacity (65 portions), comparable-day sales data, and whether a school event is scheduled. |
| UC2 | Forecast Meal Demand | Analyze historical sales (accounting for early stockout at 11:45 after 40 chicken rice portions) and apply school-event demand uplift. |
| UC3 | Manage Preorder Changes | Track fixed preorders and simulate scenarios where 0–4 customers switch from chicken rice to chicken noodle soup. |
| UC4 | Allocate Meal Portions | Distribute chicken rice and chicken noodle soup portions so the total does not exceed 65 portions while balancing stockout risk and waste. |
| UC5 | View Recommended Plan & Charts | Display recommended portion counts (`Chicken Rice Prep`, `Chicken Noodle Soup Prep`), capacity utilization (`Capacity Used`, e.g., `65 / 65`), capacity-exceeded warnings, the Altair grouped bar chart (`Estimated Demand vs. Allocated Prep`), and the `Switch Sensitivity (0 / 2 / 4 Switches)` table. |
| UC6 | Confirm & Send Plan to Kitchen | Manager clicks `"Confirm Plan for Kitchen"` to lock in the final portion counts and send the preparation plan to kitchen staff. |

### 4.3. Use Case Diagram

*(Insert Use Case Diagram image here.)*

### 4.4. Main Use Case Specification: Daily Meal Planning

* **Use Case:** Daily Meal Planning (UC1 → UC6)
* **Actors:** Cafeteria Manager (Primary), Kitchen Staff (Secondary)
* **Preconditions:** Historical comparable-day sales records (`data/sales.csv`), preorder records (`data/preorders.csv`), and daily ingredient capacity (65 portions) are available.
* **Main Flow:**
  1. The manager opens the application and enters or verifies daily parameters: maximum capacity of 65 portions, historical comparable-day sales, and School Event status.
  2. The system incorporates historical comparable-day data (e.g., 40 chicken rice portions sold out early at 11:45) and adds estimated unmet demand when early stockout occurred.
  3. The manager adjusts the slider for preordering customers switching from chicken rice to chicken noodle soup (0 to 4 flexible customers).
  4. The system runs the constrained allocation algorithm to split the 65-portion capacity between the two dishes, respecting minimum fixed preorders and balancing stockout risk against overproduction.
  5. The system displays the recommended meal plan, capacity status banner, summary table, and comparison bar chart.
  6. The manager confirms the final portion counts and sends the plan to kitchen staff.
* **Postconditions:** Kitchen staff receive concrete preparation quantities for chicken rice and chicken noodle soup whose total is ≤ 65 portions.

---

## 5. Decomposition

### 5.1. Purpose of Decomposition

Planning cafeteria meals under a shared ingredient cap and shifting demand involves multiple coupled factors: censored historical sales from early stockouts, school-event demand spikes, flexible customer preorders, and a hard 65-portion limit. Using Decomposition in Computational Thinking, the problem is broken down into 4 independent modules, making algorithm design clearer, enabling clean parallel work between two team members (M1 and M2), and allowing each module to be unit-tested before integration.

### 5.2. System Decomposition Structure

* **Root Problem:** Smart Cafeteria Meal Planning Assistant (Optimal meal plan ≤ 65 portions)
  1. **Data Processing & Demand Forecasting (M1):** Load `sales.csv` and `preorders.csv`; compensate for censored demand when chicken rice sells out early (11:45); apply school-event demand uplift.
  2. **Preorder & Switch Management (M2):** Separate fixed preorders from 4 switchable chicken rice preorders; compute rice-to-noodles shift across 0–4 switching customers.
  3. **Constrained Meal Allocation (M2):** Enforce total portions ≤ 65 (or configured `max_capacity`); respect minimum fixed preorders while splitting remaining capacity proportionally; generate capacity status warning when estimated demand exceeds capacity.
  4. **UI & Visualization Dashboard (M2):** Interactive sidebar inputs and switch slider in Streamlit; KPI metrics, status banner, comparison table, and bar chart.

### 5.3. Component Breakdown

| No. | Component (Sub-problem) | Specific Responsibilities | Module File | Owner |
| :---: | :--- | :--- | :--- | :---: |
| 1 | Data Processing & Demand Forecasting | Load historical sales and preorders; adjust for early stockout (40 chicken rice sold out at 11:45); apply event uplift. | `data_processing.py`, `demand_prediction.py` | M1 |
| 2 | Preorder Management | Separate fixed preorders from the 4 switchable chicken rice preorders; compute updated preorder counts and min/max bounds for 0–4 switches. | `preorder_management.py` | M2 |
| 3 | Meal Allocation | Combine estimated dish demands and minimum preorder floors; allocate chicken rice and chicken noodle soup portions ≤ 65; emit capacity status message. | `meal_planning.py` | M2 |
| 4 | UI & Visualization | Provide interactive Streamlit dashboard for daily parameters, live preorder switching, KPI cards, comparison table, and bar chart. | `app.py` | M2 |

### 5.4. Benefits of This Decomposition

* **Separation of Concerns:** Changes to M1's forecasting formulas do not break M2's allocation logic or Streamlit UI as long as the input/output contract is preserved.
* **Independent Verification:** Each module has dedicated unit tests (`tests/test_prediction.py` for M1 and `tests/test_planning.py` for M2) that verify correctness independently and together.

---

## 9.4 & 9.5. Meal Allocation Flowchart, Pseudocode, and Complexity (Role 2 / M2)

### 9.4. Meal Allocation Flowchart (Logical Steps)

1. **Start** → Receive inputs: `fixed_rice`, `fixed_noodles`, `switchable_to_noodles` (0–4), `max_switchable` (default 4), `est_rice_demand`, `est_noodle_demand`, and `max_capacity` (default 65).
2. **Preorder Adjustment (`adjust_preorders`):**
   * Validate `fixed_rice >= 0`, `fixed_noodles >= 0`, `max_switchable >= 0`, and `0 <= switchable_to_noodles <= max_switchable` (raise `ValueError` if invalid).
   * Compute `rice_preorders`, `noodle_preorders`, `rice_min` (`= fixed_rice`), `rice_max`, `noodle_min` (`= fixed_noodles`), `noodle_max`.
3. **Allocation Input Validation (`allocate_meals`):**
   * Set `min_rice = rice_min`, `min_noodles = noodle_min`.
   * Validate `max_capacity >= 0`, `est_rice_demand >= 0`, `est_noodle_demand >= 0`, `min_rice >= 0`, `min_noodles >= 0` (raise `ValueError` if invalid).
   * Compute `total_demand = est_rice_demand + est_noodle_demand` and `exceeds_capacity = (total_demand > max_capacity)`.
4. **Decision Branch:**
   * **Case A (`total_demand == 0` or `max_capacity == 0`):** Set `prep_rice = 0`, `prep_noodles = 0`, `total_allocated = 0`.
   * **Case B (`not exceeds_capacity`):**
     * `prep_rice = max(min_rice, round(est_rice_demand))`
     * `prep_noodles = max(min_noodles, round(est_noodle_demand))`
     * If rounding pushes `prep_rice + prep_noodles > max_capacity`, decrement the larger dish (respecting `min_rice` / `min_noodles`) by 1.
   * **Case C (`exceeds_capacity`):**
     * Compute `total_min = min_rice + min_noodles`.
     * If `total_min >= max_capacity`: split `max_capacity` proportionally by `min_rice / total_min` (`prep_rice = round(max_capacity * rice_share)`, `prep_noodles = max_capacity - prep_rice`).
     * Else (`total_min < max_capacity`):
       * `remaining_cap = max_capacity - total_min`
       * `rem_rice = max(0.0, est_rice_demand - min_rice)`
       * `rem_noodles = max(0.0, est_noodle_demand - min_noodles)`
       * `rem_total = rem_rice + rem_noodles`
       * If `rem_total == 0`: `add_rice = remaining_cap // 2`; else `add_rice = round(remaining_cap * (rem_rice / rem_total))`, clamped to `[0, remaining_cap]`.
       * `add_noodles = remaining_cap - add_rice`
       * `prep_rice = min_rice + add_rice`, `prep_noodles = min_noodles + add_noodles`.
5. **Output** → Return `prep_rice`, `prep_noodles`, `total_allocated`, `total_estimated_demand`, `exceeds_capacity`, and `status_message` → **End**.

*(Insert Meal Allocation Flowchart diagram here.)*

### 9.5. Pseudocode & Complexity Analysis

```text
FUNCTION adjust_preorders(fixed_rice, fixed_noodles, switchable_to_noodles, max_switchable = 4):
    IF fixed_rice < 0 OR fixed_noodles < 0 OR max_switchable < 0:
        RAISE ValueError("Preorder counts must be non-negative.")
    IF NOT (0 <= switchable_to_noodles <= max_switchable):
        RAISE ValueError("switchable_to_noodles out of range.")

    rice_from_switchable <- max_switchable - switchable_to_noodles
    rice_preorders <- fixed_rice + rice_from_switchable
    noodle_preorders <- fixed_noodles + switchable_to_noodles

    RETURN {
        rice_preorders, noodle_preorders,
        rice_min: fixed_rice, rice_max: fixed_rice + max_switchable,
        noodle_min: fixed_noodles, noodle_max: fixed_noodles + max_switchable
    }

FUNCTION allocate_meals(est_rice_demand, est_noodle_demand, max_capacity = 65, min_rice = 0, min_noodles = 0):
    IF max_capacity < 0 OR est_rice_demand < 0 OR est_noodle_demand < 0 OR min_rice < 0 OR min_noodles < 0:
        RAISE ValueError("Inputs must be non-negative.")

    total_demand <- est_rice_demand + est_noodle_demand
    exceeds_capacity <- (total_demand > max_capacity)

    IF total_demand == 0 OR max_capacity == 0:
        prep_rice <- 0
        prep_noodles <- 0
    ELSE IF NOT exceeds_capacity:
        prep_rice <- max(min_rice, round(est_rice_demand))
        prep_noodles <- max(min_noodles, round(est_noodle_demand))
        IF prep_rice + prep_noodles > max_capacity:
            IF prep_rice >= prep_noodles AND prep_rice > min_rice:
                prep_rice <- prep_rice - 1
            ELSE IF prep_noodles > min_noodles:
                prep_noodles <- prep_noodles - 1
    ELSE:
        total_min <- min_rice + min_noodles
        IF total_min >= max_capacity:
            rice_share <- min_rice / total_min
            prep_rice <- round(max_capacity * rice_share)
            prep_noodles <- max_capacity - prep_rice
        ELSE:
            remaining_cap <- max_capacity - total_min
            rem_rice <- max(0.0, est_rice_demand - min_rice)
            rem_noodles <- max(0.0, est_noodle_demand - min_noodles)
            rem_total <- rem_rice + rem_noodles

            IF rem_total == 0:
                add_rice <- remaining_cap // 2
            ELSE:
                add_rice <- round(remaining_cap * (rem_rice / rem_total))

            add_rice <- min(remaining_cap, max(0, add_rice))
            add_noodles <- remaining_cap - add_rice
            prep_rice <- min_rice + add_rice
            prep_noodles <- min_noodles + add_noodles

    status_message <- "Estimated demand exceeds available capacity." IF exceeds_capacity
                      ELSE "Demand fits within available capacity."

    RETURN {
        prep_rice, prep_noodles,
        total_allocated: prep_rice + prep_noodles,
        total_estimated_demand: round(total_demand, 2),
        exceeds_capacity, status_message
    }
```

* **Time Complexity:** `O(1)` — Both `adjust_preorders` and `allocate_meals` perform a fixed, constant number of arithmetic operations, comparisons, and rounding calls with no loops or recursion.
* **Space Complexity:** `O(1)` — Both functions allocate only a constant number of scalar variables and fixed-key dictionaries.

---

## 10. Demo Application

### 10.1. Interface Overview

The **Smart Cafeteria Meal Planning Assistant** is built as an interactive web application using **Python, Streamlit, pandas, and Altair** (`app.py`), helping the cafeteria manager decide daily meal preparation quantities in seconds.

The interface follows a clear two-part layout:
* **Left Control Panel (`Daily Planning Inputs`):** Allows the manager to configure kitchen capacity, comparable-day sales (or load `data/sales.csv`), school-event betas, and preorder parameters, clearly separating given problem facts from open/user-provided inputs.
* **Right Output Canvas (`Smart Cafeteria Meal Planning Assistant`):** Displays the `Confirm Plan for Kitchen` action button, capacity status banner, three KPI cards, capacity progress bar, Altair grouped bar chart, and `Switch Sensitivity (0 / 2 / 4 Switches)` table.

### 10.2. Input Parameters

1. **Kitchen Constraint – `Total Ingredient Capacity (portions)`** (`65` default, `1–500`): Total combined portions that can be prepared for both chicken rice and chicken noodle soup based on available ingredients.
2. **Comparable Day Sales (Last Monday):**
   * `Load historical records from data/sales.csv`: Optional checkbox (when M1 forecasting is available) to load historical records directly from `data/sales.csv` instead of manual entry.
   * `Chicken Rice Sold` (`40` default): Comparable-day chicken rice sales, paired with `Sold out at 11:45 (unmet demand unlogged)` and the `Sold-out adjustment alpha` slider (`0.0–0.5`, step `0.05`, default `0.15`) to compensate for censored demand.
   * `Chicken Noodle Soup Sold (comparable day)` (`25` default): Editable input for comparable-day noodle soup sales provided by the manager (since the problem statement does not specify a fixed historical figure for noodles).
3. **Next Monday Factors & Preorders:**
   * `School Event Next Monday`: Checkbox enabling separate event uplift sliders: `Chicken Rice Event Beta` (`0.0–1.0`, step `0.05`, default `0.20`) and `Chicken Noodle Soup Event Beta` (`0.0–1.0`, step `0.05`, default `0.20`).
   * `Fixed Preorders – Chicken Rice` & `Fixed Preorders – Chicken Noodle Soup` (`0–200`, default `0`): Non-switchable preorder minimums protected during allocation.
   * `Preordered Rice Switching to Noodles (out of 4)` (`0–4`, default `2`): Interactive slider simulating how many of the `4` flexible chicken rice preorders switch to chicken noodle soup.

### 10.3. Outputs & Interactive Scenarios

* **KPI Summary Cards & Progress Bar:** Displays `Chicken Rice Prep`, `Chicken Noodle Soup Prep`, and `Capacity Used` (`total_allocated / max_capacity`) along with a visual capacity progress bar (`st.progress`).
* **Smart Capacity Warning & Kitchen Confirmation:** When total estimated demand exceeds `max_capacity`, the app displays an `st.warning` banner explaining that chicken rice sold out at 11:45 last Monday and that allocation is balanced to reduce early stockouts and leftovers (otherwise `st.info` shows `"Demand fits within available capacity."`). Clicking `Confirm Plan for Kitchen` locks in a confirmation banner (`st.success`) with the final portion counts.
* **Altair Chart (`Estimated Demand vs. Allocated Prep`) & `Switch Sensitivity (0 / 2 / 4 Switches)` Table:** Directly compares *Estimated Demand* against *Recommended Portions* for both dishes in an Altair grouped bar chart (`altair`) alongside a live sensitivity table comparing `0 / 4 switches`, `2 / 4 switches`, and `4 / 4 switches`.

*(Place UI screenshots here in Google Docs.)*

---

## 11. Testing & Evaluation

### 11.1. Automated Unit & Integration Tests

Run the complete test suite from the repository root with:

```powershell
py -3.14 -m pytest -v
```

* **Total Result:** **18 passed in 0.14s** (`5` tests in `tests/test_planning.py` for M2 + `13` tests in `tests/test_prediction.py` for M1).
* **M2 Test Coverage (`tests/test_planning.py`):**
  * `test_preorder_switches_zero_and_four`: Verifies `0` switches (`9` rice, `3` noodles) and `4` switches (`5` rice, `7` noodles) with `5` fixed rice and `3` fixed noodles.
  * `test_preorder_invalid_switch_raises`: Verifies `ValueError` when `switchable_to_noodles > max_switchable`.
  * `test_allocate_meals_respects_capacity_cap`: Verifies `prep_rice + prep_noodles == 65` and `exceeds_capacity is True` when demand (`50 + 35`) exceeds `65`.
  * `test_allocate_meals_under_capacity`: Verifies exact allocation (`30` rice, `20` noodles, `total_allocated == 50`, `exceeds_capacity is False`) when demand fits under `65`.
  * `test_allocate_meals_respects_minimum_preorders`: Verifies fixed preorder floors (`min_rice = 10`, `min_noodles = 20`) are preserved while capping total at `65`.
* **End-to-End Integration Result (`data/sales.csv`, `event=True`, `2` switches):**
  * M1 forecast (`predict_all_dishes`): `est_rice_demand = 50`, `est_noodle_demand = 28` (total `78`).
  * M2 allocation (`allocate_meals`, cap `65`): `prep_rice = 40`, `prep_noodles = 25`, `total_allocated = 65`, `exceeds_capacity = True`.

---

## 12. Limitations & Future Improvements

### 12.1. Limitations
* **Incomplete Historical Data:** The original scenario does not provide last Monday's chicken noodle soup sales, exact unmet requests after 11:45, or historical school-event sales multipliers. As a result, the prototype relies on explicit user inputs and stated default assumptions (`alpha = 0.15`, `beta = 0.20`).
* **Single-Day Two-Dish Scope:** The current MVP models two main dishes under a single combined portion cap rather than per-ingredient bill-of-materials constraints.

### 12.2. Future Improvements
* Automatically log unfulfilled customer requests after early sell-outs so future Monday baselines capture true demand without relying on fallback `alpha` estimates.
* Support multiple dishes, per-ingredient constraints, and direct synchronization with the cafeteria POS system.

---

## 13. Conclusion

### 13.1. Summary of Achievements

The **Smart Cafeteria Meal Planning Assistant** addresses the daily cafeteria meal-planning problem under strict ingredient limits and uncertain demand:
* **Full Application of Computational Thinking:** Decomposed the problem into independent modules (demand forecasting, preorder switch management, `65`-portion constrained allocation, and interactive visualization), recognized the censored-demand pattern from the 11:45 sell-out, and abstracted the scenario into clear inputs and outputs.
* **Effective 2-Role Collaboration:** Separated data analysis and forecasting (M1) from preorder handling, constrained allocation, and the Streamlit UI (M2), enabling independent unit testing (`pytest`) and clean integration (`18/18` tests passing).
* **Practical Value:** Instead of relying on guesswork that risks selling out early on one dish while leaving leftovers on the other, the manager can test preorder switch scenarios (`0–4` customers) and school event impacts before sending final counts to the kitchen.
