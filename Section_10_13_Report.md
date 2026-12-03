# PROJECT REPORT: SMART CAFETERIA MEAL PLANNING ASSISTANT
*(Draft – Sections 10 & 13 for Role 2, ready to edit and insert screenshots in Google Docs / Word)*

---

## 10. Demo Application

### 10.1. Interface Overview
The **Smart Cafeteria Meal Planning Assistant** is built as an interactive web application using **Python** and **Streamlit** (`app.py`), helping the cafeteria manager decide daily meal preparation quantities in seconds.

The interface follows a clear two-part layout:
* **Left Control Panel (Input Data):** Allows the manager to enter daily planning parameters, clearly separating given problem facts from open/user-provided inputs.
* **Right Output Canvas (Recommended Meal Plan):** Displays the recommended portion counts for each dish, ingredient capacity utilization, over-capacity warnings, and visual comparisons.

### 10.2. Input Parameters
1. **Maximum meal capacity (`65` portions):** Total combined portions that can be prepared for both chicken rice and chicken noodle soup based on available ingredients.
2. **Chicken rice – Historical sales (`40` portions):** Comparable-day sales from last Monday, paired with a **Sold out early (11:45)** indicator and an input for estimated unmet requests after sell-out.
3. **Chicken noodle soup – Historical sales:** Editable input for comparable-day noodle soup sales provided by the manager (since the problem statement does not specify a fixed historical figure for noodles).
4. **School event:** Toggle for next Monday's school event with an adjustable demand uplift percentage.
5. **Customers switching to noodles (`0–4` customers):** Interactive slider simulating how many of the `4` flexible chicken rice preorders switch to chicken noodle soup.

### 10.3. Outputs & Interactive Scenarios
* **KPI Summary Cards:** Displays the recommended prep quantities for **Chicken rice**, **Chicken noodle soup**, and total capacity utilization (`total_allocated / 65`).
* **Smart Capacity Warning:** When total estimated demand (after accounting for the `11:45` stockout and school event uplift) exceeds `65` portions, the app displays *"Estimated demand exceeds available capacity."* and balances the allocation to reduce both early sell-outs and leftovers.
* **Comparison Table & Chart (Demand vs. Recommended Allocation):** Directly compares *Estimated Demand* against *Recommended Portions* for both dishes so the manager can immediately observe how the split shifts across `0` to `4` preorder switches.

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
