# PROJECT REPORT: SMART CAFETERIA MEAL PLANNING ASSISTANT
*(Draft – Sections 10 & 13 for Role 2, ready to edit and insert screenshots in Google Docs / Word)*

---

## 10. Demo Application

### 10.1. Interface Overview
The **Smart Cafeteria Meal Planning Assistant** is built as an interactive web application using **Python**, **Streamlit**, **pandas**, and **Altair** (`app.py`), helping the cafeteria manager decide daily meal preparation quantities in seconds.

The interface follows a clear two-part layout:
* **Left Control Panel (`Daily Planning Inputs`):** Allows the manager to configure kitchen capacity, comparable-day sales (or load `data/sales.csv`), school-event betas, and preorder parameters, clearly separating given problem facts from open/user-provided inputs.
* **Right Output Canvas (`Smart Cafeteria Meal Planning Assistant`):** Displays the `Confirm Plan for Kitchen` action button, capacity status banner, three KPI cards, capacity progress bar, Altair grouped bar chart, and `Switch Sensitivity (0 / 2 / 4 Switches)` table.

### 10.2. Input Parameters
1. **Kitchen Constraint – `Total Ingredient Capacity (portions)` (`65` default, `1–500`):** Total combined portions that can be prepared for both chicken rice and chicken noodle soup based on available ingredients.
2. **Comparable Day Sales (Last Monday):**
   * **`Load historical records from data/sales.csv`:** Optional checkbox (when M1 forecasting is available) to load historical records directly from `data/sales.csv` instead of manual entry.
   * **`Chicken Rice Sold` (`40` default):** Comparable-day chicken rice sales, paired with **`Sold out at 11:45 (unmet demand unlogged)`** and the **`Sold-out adjustment alpha`** slider (`0.0–0.5`, step `0.05`, default `0.15`) to compensate for censored demand.
   * **`Chicken Noodle Soup Sold (comparable day)` (`25` default):** Editable input for comparable-day noodle soup sales provided by the manager (since the problem statement does not specify a fixed historical figure for noodles).
3. **Next Monday Factors & Preorders:**
   * **`School Event Next Monday`:** Checkbox enabling separate event uplift sliders: **`Chicken Rice Event Beta`** (`0.0–1.0`, step `0.05`, default `0.20`) and **`Chicken Noodle Soup Event Beta`** (`0.0–1.0`, step `0.05`, default `0.20`).
   * **`Fixed Preorders – Chicken Rice`** & **`Fixed Preorders – Chicken Noodle Soup`** (`0–200`, default `0`): Non-switchable preorder minimums protected during allocation.
   * **`Preordered Rice Switching to Noodles (out of 4)` (`0–4`, default `2`):** Interactive slider simulating how many of the `4` flexible chicken rice preorders switch to chicken noodle soup.

### 10.3. Outputs & Interactive Scenarios
* **KPI Summary Cards & Progress Bar:** Displays **`Chicken Rice Prep`**, **`Chicken Noodle Soup Prep`**, and **`Capacity Used`** (`total_allocated / max_capacity`) along with a visual capacity progress bar (`st.progress`).
* **Smart Capacity Warning & Kitchen Confirmation:** When total estimated demand exceeds `max_capacity`, the app displays an `st.warning` banner explaining that chicken rice sold out at `11:45` last Monday and that allocation is balanced to reduce early stockouts and leftovers (otherwise `st.info` shows `"Demand fits within available capacity."`). Clicking **`Confirm Plan for Kitchen`** locks in a confirmation banner (`st.success`) with the final portion counts.
* **Altair Chart (`Estimated Demand vs. Allocated Prep`) & `Switch Sensitivity (0 / 2 / 4 Switches)` Table:** Directly compares *Estimated Demand* against *Recommended Portions* for both dishes in an Altair grouped bar chart (`altair`) alongside a live sensitivity table comparing `0 / 4 switches`, `2 / 4 switches`, and `4 / 4 switches`.

*(Insert 1–2 screenshots of the finalized UI here before exporting `Report.pdf`.)*

---

## 13. Conclusion

### 13.1. Summary of Achievements
The **Smart Cafeteria Meal Planning Assistant** addresses the daily cafeteria meal-planning problem under strict ingredient limits and uncertain demand:
* **Full Application of Computational Thinking:** Decomposed the problem into independent modules (demand forecasting, preorder switch management, `65`-portion constrained allocation, and interactive visualization), recognized the censored-demand pattern from the `11:45` sell-out, and abstracted the scenario into clear inputs and outputs.
* **Effective 2-Role Collaboration:** Separated data analysis and forecasting (M1) from preorder handling, constrained allocation, and the Streamlit UI (M2), enabling independent unit testing (`pytest`) and clean integration.
* **Practical Value:** Instead of relying on guesswork that risks selling out early on one dish while leaving leftovers on the other, the manager can test preorder switch scenarios (`0–4` customers) and school event impacts before sending final counts to the kitchen.

### 13.2. Future Improvements
* Log unmet customer requests after sell-outs automatically so future Monday baselines capture true demand more accurately.
* Expand the planner to support more dishes and sync daily sales directly from the cafeteria POS system.
