# Smart Cafeteria Meal Planning Assistant — Complete Report (Sections 1–13)

**TRƯỜNG ĐẠI HỌC KHOA HỌC TỰ NHIÊN — ĐẠI HỌC QUỐC GIA TP.HCM**  
**KHOA CÔNG NGHỆ THÔNG TIN**  
**REPORT — COMPUTATIONAL THINKING**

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

## 2. Introduction

### 2.1. Background

Cafeteria managers need to decide how many portions of each dish to prepare before serving customers. Preparing too few portions may result in missed sales and dissatisfied customers, while preparing too many may cause food waste. Historical sales are useful for planning, but they do not always reflect actual demand, especially when a dish sells out early.

### 2.2. Project Overview

The **Smart Cafeteria Meal Planning Assistant** is a proposed decision-support application for cafeteria managers. It uses sales from comparable days, preorder information, school events, and available ingredients to estimate demand and recommend meal quantities. The project focuses on chicken rice and chicken noodle soup, as described in *Topic 3: Planning Cafeteria Meals* [1].

The project applies computational thinking to turn an uncertain planning problem into a structured workflow. Pattern recognition helps identify demand signals, abstraction selects relevant data, decomposition separates the planning tasks, and algorithm design converts these tasks into a repeatable process.

### 2.3. Project Objectives

* Estimate demand for each dish using available information.
* Recognize that early sell-outs may hide unmet customer demand.
* Consider school events and possible changes in preorders.
* Recommend meal quantities within the available ingredient capacity.
* Reduce the risk of shortages and leftovers while explaining the uncertainty of the recommendation.

---

## 3. Problem Definition

### 3.1. Problem Description

According to the given scenario [1], all 40 portions of chicken rice sold out by 11:45 last Monday. More customers requested the dish afterward. The scenario does not specify how many requests went unfulfilled. Therefore, 40 represents recorded sales rather than the full demand. Next Monday, a school event will take place, and the kitchen has ingredients for a combined total of 65 portions of chicken rice and chicken noodle soup. Four customers who preordered rice may switch to noodles.

The manager must decide how many portions of each dish to prepare despite incomplete demand information and uncertain preorder changes. The system should recommend a feasible plan rather than assume that all future demand is known.

### 3.2. Input

| Input | Description | Available Information |
| :--- | :--- | :--- |
| Historical sales | Portions sold on comparable days | 40 rice portions last Monday; noodle sales not specified |
| Sell-out information | Whether and when a dish sold out | Rice: 11:45 |
| School event | Event status for the planning day | Event scheduled |
| Ingredient capacity | Maximum combined portions | 65 portions |
| Preorders | Known orders and their switch status | Four pending switch records in the demo; full order totals are unknown |
| Possible switches | Rice preorders that may change to noodles | 4 customers |

### 3.3. Output

M1 returns an integer estimate of total demand for each dish (`est_rice_demand`, `est_noodle_demand`). M2 uses these estimates to show adjusted demand, reserved portions, recommended preparation quantities, and forecast shortages for the selected scenario.

### 3.4. Constraints

The combined number of portions must not exceed 65 in the given scenario. All quantities must be non-negative integers. The planner reserves portions for all known preorders. If their total exceeds capacity, it reports the conflict. The number of switches must be between zero and four for this scenario. A switch transfers one existing preorder between dishes and must not create an additional order.

### 3.5. Project Scope

The proposed prototype focuses on daily planning for two dishes. It does not cover purchasing, payments, delivery, or detailed nutritional analysis. Its recommendations support the manager rather than replace the manager's final decision.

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

*(Insert Decomposition Diagram image here if applicable.)*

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

## 6. Pattern Recognition

### 6.1. Historical Sales Patterns

Sales from comparable days, such as previous Mondays, may help estimate demand for the next Monday. When multiple records are available, the system can compare sales by dish and day type. The scenario provides one historical sales figure. The demo applies assumed weights of 0.5, 0.3, and 0.2 to the latest three Mondays, using simulated records where observations are unavailable. These records demonstrate the calculation.

### 6.2. Sold-out Patterns

An early sell-out is a signal that recorded sales may underestimate demand. In the given scenario, 40 rice portions were sold before more customers requested the dish. Actual demand was therefore greater than 40, but its exact value is unknown. M1 adds the exact unmet count when available. For the sample rice record, it applies the assumed alpha of 0.15, yielding an adjusted estimate of 46 portions.

### 6.3. School Event Patterns

A school event may change the number of customers visiting the cafeteria. If sales records from previous events are available, they can be compared with ordinary days to estimate an event-related adjustment. The sample forecast uses beta = 0.20 for both dishes. This is a scenario assumption pending calibration with historical event data.

### 6.4. Customer Preorder Patterns

Preorders provide information about expected demand before the planning day. The four possible switches show that preferences may change. The system can consider scenarios with zero to four switches. Each completed switch reduces rice preorders by one and increases noodle preorders by one, leaving the combined preorder count unchanged.

### 6.5. Identified Patterns

| Pattern | Observation | Proposed Application |
| :--- | :--- | :--- |
| Comparable days | Past sales may inform future demand. | Compare records by day and dish. |
| Early sell-out | Recorded sales omit later requests. | Flag incomplete demand and estimate a correction. |
| School event | Customer demand may change. | Use event records or a stated assumption. |
| Preorder switches | Demand may shift between dishes. | Evaluate alternative preorder scenarios. |

---

## 7. Abstraction

### 7.1. Essential Information

The prototype groups the sales records by dish and uses the most recent comparable Mondays. It keeps sales records, preorder records, and planning-day settings separate.

| Source | Fields | Purpose |
| :--- | :--- | :--- |
| `sales.csv` | `dish_id`, `week_offset`, `sales` | Identify the dish, the number of weeks back, and the observed number of portions sold. |
| `sales.csv` | `sold_out`, `sold_out_time`, `unmet_evidence` | Record sell-out status and time and whether additional demand was observed. The time is retained for context. |
| `sales.csv` | `unmet_demand`, `alpha`, `weight` | Store the optional exact count, the fallback sell-out factor, and the historical weight. |
| `preorders.csv` | `preorder_id`, `original_dish`, `alternative_dish`, `quantity`, `switch_status` | Identify each known order and its possible transfer. Status is pending, confirmed, or declined. |
| Both CSV files | `source` | Document whether a row combines scenario facts and assumptions or uses simulated data. |
| Runtime settings | `event`, `beta` per dish, `capacity`, selected pending IDs | Set the event scenario, its adjustment factors, the combined portion limit, and the simulated switches. |

### 7.2. Irrelevant Information

Customer names, contact details, menu photographs, and payment methods are not required for this planning problem. Excluding these details reduces complexity and avoids collecting unnecessary personal information.

### 7.3. Data Representation

The following tables represent the known scenario information. The value "Unknown" means that the source does not provide the information; it must not be interpreted as zero.

| Historical Day | Dish | Sold | Sold Out | Time |
| :--- | :--- | :---: | :---: | :---: |
| Last Monday | Chicken rice | 40 | Yes | 11:45 |
| Last Monday | Chicken noodle soup | Unknown | Unknown | Unknown |

Planning-day information:

| Day | Event | Total Capacity | Possible Rice-to-Noodle Switches |
| :--- | :---: | :---: | :---: |
| Next Monday | Yes | 65 | 0–4 |

### 7.4. Assumptions

The prototype treats one portion of either dish as one unit of the shared capacity, as specified by the scenario. Missing noodle sales, full preorder counts, unmet rice demand, and event effects must be supplied separately or represented by explicit assumptions. The model treats M1 forecasts as total demand, including preorders. M2 reserves known orders within that demand and transfers portions between dishes when customers switch. Any synthetic records used for demonstration should be labelled as simulated data.

Source: [1] Project Topics, Topic 3: Planning Cafeteria Meals, p. 1. Computational thinking structure follows CSC10014 – Computational Thinking, Project: Smart Virtual Assistant System, pp. 3–4.

---

## 8. Algorithm Design

### 8.1. Demand Prediction Algorithm (Role 1 / M1)

#### 8.1.1. Algorithm Selection
The proposed system uses an **Adjusted Weighted Moving Average (AWMA)** algorithm to estimate customer demand for each dish, combining:
* Adjustment for unmet demand caused by early sell-out.
* Weighted Moving Average for historical demand estimation.
* Adjustment for upcoming school events.

This approach is selected because it is simple, explainable, computationally efficient, and suitable for a system with limited historical data.

#### 8.1.2. Algorithm Objectives
* Estimate customer demand for each dish.
* Reduce underestimation caused by early sell-out.
* Give greater importance to recent and comparable sales records.
* Consider the potential impact of school events.
* Provide estimated demand to the meal allocation module.

#### 8.1.3. Input and Output
* **Input:** `sales`, `sold_out`, `unmet_evidence`, `unmet_demand`, `alpha`, `weight`, `event`, `rice_beta`, `noodle_beta`.
* **Output:** Integer demand estimates for chicken rice (`est_rice_demand`) and chicken noodle soup (`est_noodle_demand`).

#### 8.1.4. Algorithm Procedure
1. **Data Validation:** Check historical sales records to ensure values are valid and non-negative.
2. **Sold-out Adjustment:** When a dish sells out with evidence of unmet demand, add `unmet_demand` if known, or apply `sales * (1 + alpha)` otherwise.
3. **Weighted Moving Average:** Compute the weighted average of adjusted historical demand.
4. **Event Adjustment:** Multiply baseline demand by `(1 + beta)` when `event == True`.
5. **Demand Generation:** Round up using ceiling to whole portions. With sample CSV weights (`0.5, 0.3, 0.2`), baselines are `41.4` (rice) and `23.1` (noodles); with `beta = 0.20`, estimates rise to `49.68` and `27.72` and round up to `50` and `28`.

#### 8.1.5. Advantages
* Easy to implement and maintain; does not require a large training dataset; transparent and explainable; accounts for early sell-outs and school events.

### 8.2. Meal Allocation Algorithm (Role 2 / M2)

#### 8.2.1. Algorithm Selection & Objectives
The allocation module (`preorder_management.py` + `meal_planning.py`) combines **Preorder Switch Bounds** with **Floor-Protected Proportional Capacity Allocation**:
* Adjusts dish demand for `0–4` flexible preorder switches (`rice -> noodles`).
* Protects fixed minimum preorders (`min_rice`, `min_noodles`) while capping total portions at `max_capacity = 65`.
* Scales remaining capacity proportionally to excess demand above minimum preorders so neither dish is starved or over-allocated.

---

## 9. Flowchart and Pseudocode

### 9.1. Overall System Flowchart

The overall system workflow illustrates how the Smart Cafeteria Meal Planning Assistant processes input data and generates meal preparation recommendations across M1 (`data_processing.py`, `demand_prediction.py`) and M2 (`preorder_management.py`, `meal_planning.py`, `app.py`).

*(Insert Overall System Flowchart image here.)*

### 9.2. Demand Prediction Flowchart (Role 1 / M1)

*(Insert Demand Prediction Flowchart image here.)*

### 9.3. Demand Prediction Pseudocode & Complexity (Role 1 / M1)

```text
ALGORITHM PredictDemand(records, event, beta):
    IF records are empty OR input data is invalid THEN
        RAISE ValueError
    END IF

    weighted_sum <- 0
    total_weight <- 0

    FOR each record IN records DO
        sales <- record.sales
        weight <- record.weight
        IF record.sold_out AND record.unmet_evidence THEN
            IF record.unmet_demand is known THEN
                adjusted_demand <- sales + record.unmet_demand
            ELSE
                adjusted_demand <- sales * (1 + record.alpha)
            END IF
        ELSE
            adjusted_demand <- sales
        END IF
        weighted_sum <- weighted_sum + adjusted_demand * weight
        total_weight <- total_weight + weight
    END FOR

    IF total_weight <= 0 THEN
        RAISE ValueError
    END IF

    base_demand <- weighted_sum / total_weight
    IF event = TRUE THEN
        final_demand <- base_demand * (1 + beta)
    ELSE
        final_demand <- base_demand
    END IF
    RETURN CEILING(final_demand)

ALGORITHM PredictAllDishes(rice_records, noodle_records, event, rice_beta, noodle_beta):
    rice_demand <- PredictDemand(rice_records, event, rice_beta)
    noodle_demand <- PredictDemand(noodle_records, event, noodle_beta)
    RETURN { "est_rice_demand": rice_demand, "est_noodle_demand": noodle_demand }
```

* **Time Complexity:** `O(n)` where `n` is the number of historical records per dish.
* **Auxiliary Space Complexity:** `O(1)`.

### 9.4. Meal Allocation Flowchart (Role 2 / M2)

1. **Start** → Receive `fixed_rice`, `fixed_noodles`, `switchable_to_noodles` (0–4), `max_switchable` (4), `est_rice_demand`, `est_noodle_demand`, and `max_capacity` (65).
2. **Preorder Adjustment (`adjust_preorders`):** Validate non-negative counts and `0 <= switchable_to_noodles <= max_switchable`; compute `rice_min = fixed_rice`, `noodle_min = fixed_noodles`, and updated preorder totals.
3. **Allocation Validation (`allocate_meals`):** Validate non-negative inputs; compute `total_demand` and `exceeds_capacity = (total_demand > max_capacity)`.
4. **Decision Branch:**
   * If `total_demand == 0` or `max_capacity == 0`: return `0` for both dishes.
   * Else if `not exceeds_capacity`: round each demand (respecting `min_rice`, `min_noodles`), adjusting by 1 if rounding exceeds `max_capacity`.
   * Else (`exceeds_capacity`): reserve `min_rice` and `min_noodles` first (or split proportionally if `min_rice + min_noodles >= max_capacity`), then distribute `remaining_cap` proportionally to remaining demand above minimums.
5. **Output** → Return `prep_rice`, `prep_noodles`, `total_allocated`, `total_estimated_demand`, `exceeds_capacity`, and `status_message` → **End**.

*(Insert Meal Allocation Flowchart image here.)*

### 9.5. Meal Allocation Pseudocode & Complexity (Role 2 / M2)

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

* **Time Complexity:** `O(1)` — Fixed arithmetic operations, comparisons, and rounding with no loops or recursion.
* **Space Complexity:** `O(1)` — Constant number of scalar variables and fixed-key dictionaries.

---

## 10. Demo Application

### 10.1. Interface Overview

The **Smart Cafeteria Meal Planning Assistant** is built as an interactive web application using **Python, Streamlit, pandas, and Altair** (`app.py`), helping the cafeteria manager decide daily meal preparation quantities in seconds.

* **Left Control Panel (`Daily Planning Inputs`):** Configures kitchen capacity, comparable-day sales (or loads `data/sales.csv`), school-event betas, and preorder parameters, clearly separating given problem facts from open/user-provided inputs.
* **Right Output Canvas (`Smart Cafeteria Meal Planning Assistant`):** Displays the `Confirm Plan for Kitchen` action button, capacity status banner, three KPI cards, capacity progress bar, Altair grouped bar chart, and `Switch Sensitivity (0 / 2 / 4 Switches)` table.

### 10.2. Input Parameters

1. **Kitchen Constraint – `Total Ingredient Capacity (portions)`** (`65` default, `1–500`).
2. **Comparable Day Sales (Last Monday):**
   * `Load historical records from data/sales.csv`: Optional checkbox to load M1's historical CSV directly.
   * `Chicken Rice Sold` (`40` default), `Sold out at 11:45 (unmet demand unlogged)` checkbox, and `Sold-out adjustment alpha` slider (`0.0–0.5`, default `0.15`).
   * `Chicken Noodle Soup Sold (comparable day)` (`25` default): Editable input provided by the manager.
3. **Next Monday Factors & Preorders:**
   * `School Event Next Monday` checkbox with `Chicken Rice Event Beta` and `Chicken Noodle Soup Event Beta` sliders (`0.0–1.0`, default `0.20`).
   * `Fixed Preorders – Chicken Rice` & `Fixed Preorders – Chicken Noodle Soup` (`0–200`, default `0`).
   * `Preordered Rice Switching to Noodles (out of 4)` (`0–4`, default `2`).

### 10.3. Outputs & Interactive Scenarios

* **KPI Summary Cards & Progress Bar:** `Chicken Rice Prep`, `Chicken Noodle Soup Prep`, `Capacity Used` (`total_allocated / max_capacity`), and `st.progress` bar.
* **Smart Capacity Warning & Kitchen Confirmation:** `st.warning` when estimated demand exceeds `max_capacity` (otherwise `st.info`), plus `st.success` when clicking `Confirm Plan for Kitchen`.
* **Altair Chart (`Estimated Demand vs. Allocated Prep`) & `Switch Sensitivity (0 / 2 / 4 Switches)` Table:** Grouped bar chart comparing estimated demand vs. allocated prep alongside a 3-scenario switch sensitivity table (`0 / 4`, `2 / 4`, `4 / 4`).

*(Insert 2–3 screenshots of the running Streamlit UI here.)*

---

## 11. Testing & Evaluation

### 11.1. Automated Unit & Integration Test Results

Run the full test suite from the repository root with:

```powershell
py -3.14 -m pytest -v
```

* **Result:** **18 passed in 0.14s** (`13` tests in `tests/test_prediction.py` for M1 + `5` tests in `tests/test_planning.py` for M2).

### 11.2. M1 Test Coverage (`tests/test_prediction.py`)
Covers ordinary sales, known and unknown unmet demand, sell-outs without evidence of unmet demand, event adjustment, weighted averaging (`0.5, 0.3, 0.2`), invalid inputs, and CSV integration (`50` rice and `28` noodle portions with `event=True`).

### 11.3. M2 Test Coverage (`tests/test_planning.py`)
* `test_preorder_switches_zero_and_four`: Verifies `0` switches (`9` rice, `3` noodles) and `4` switches (`5` rice, `7` noodles).
* `test_preorder_invalid_switch_raises`: Verifies `ValueError` when `switchable_to_noodles > max_switchable`.
* `test_allocate_meals_respects_capacity_cap`: Verifies `prep_rice + prep_noodles == 65` and `exceeds_capacity is True` when demand exceeds `65`.
* `test_allocate_meals_under_capacity`: Verifies exact allocation when demand fits under `65`.
* `test_allocate_meals_respects_minimum_preorders`: Verifies fixed preorder floors are respected while capping total at `65`.

### 11.4. End-to-End Integration Check
Using `data/sales.csv` with `event=True` (`beta = 0.20`) and `2` preorder switches:
* M1 (`predict_all_dishes`): `est_rice_demand = 50`, `est_noodle_demand = 28` (total `78`).
* M2 (`allocate_meals`, cap `65`): `prep_rice = 40`, `prep_noodles = 25`, `total_allocated = 65`, `exceeds_capacity = True`.

*(Insert screenshot of terminal running pytest here.)*

---

## 12. Limitations & Future Improvements

### 12.1. Limitations
* **Incomplete Historical Data:** The original scenario does not provide last Monday's chicken noodle soup sales, exact unmet requests after 11:45, or historical school-event multipliers, requiring user inputs and stated assumptions (`alpha = 0.15`, `beta = 0.20`).
* **Single-Day Two-Dish Scope:** Models two main dishes under one combined portion cap rather than per-ingredient constraints.

### 12.2. Future Improvements
* Automatically log unfulfilled customer requests after early sell-outs so future baselines capture true demand without fallback `alpha` estimates.
* Support multiple dishes, per-ingredient constraints, and direct synchronization with the cafeteria POS system.

---

## 13. Conclusion

The **Smart Cafeteria Meal Planning Assistant** turns an uncertain daily cafeteria planning problem into a repeatable, data-driven workflow:
* **Computational Thinking Applied:** Applied Decomposition, Pattern Recognition (early stockout at 11:45 and 0–4 preorder switches), Abstraction, and Algorithm Design (`AWMA` + constrained proportional allocation).
* **Effective 2-Role Collaboration:** Cleanly separated M1 (`data_processing.py`, `demand_prediction.py`) and M2 (`preorder_management.py`, `meal_planning.py`, `app.py`), verified by 18/18 passing automated tests and an interactive Streamlit dashboard.
* **Practical Value:** Helps the cafeteria manager balance stockout risk and leftovers within the 65-portion limit before confirming final counts with the kitchen.
