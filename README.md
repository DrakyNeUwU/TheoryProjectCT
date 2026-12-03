# Smart Cafeteria Meal Planning Assistant

**Course:** CSC10014 – Computational Thinking (Class `25C07`, Group `25127151-25127375`)  
**Members:** Nguyễn Ngọc Anh Thư (`25127151`) & Nguyễn Huy Khánh (`25127375`)

Decision-support web application (Python + Streamlit) for planning daily cafeteria portions of **chicken rice** and **chicken noodle soup** under a shared ingredient capacity (`65` portions), early stockout signals (`11:45`), school-event demand shifts, and flexible preorder switches (`0–4` customers).

## Repository Structure

```text
TheoryProjectCT/
├── .streamlit/
│   └── config.toml                # Light-mode Streamlit theme configuration
├── data/
│   ├── sales.csv                  # Historical comparable-day sales & assumptions
│   └── preorders.csv              # Flexible preorder records (0–4 switches)
├── specs/
│   └── 001-cafeteria-meal-planner/
│       ├── spec.md
│       ├── plan.md
│       ├── research.md
│       ├── data-model.md
│       ├── quickstart.md
│       └── contracts/module-contracts.md
├── tests/
│   ├── test_prediction.py         # Demand prediction unit & CSV integration tests (13 tests)
│   └── test_planning.py           # Preorder & allocation unit tests (5 tests)
├── data_processing.py             # CSV loader and validation
├── demand_prediction.py           # AWMA demand forecasting (predict_demand, predict_all_dishes)
├── preorder_management.py         # Preorder switch bounds (adjust_preorders)
├── meal_planning.py               # Constrained portion allocation <= max_capacity (allocate_meals)
├── app.py                         # Interactive Streamlit dashboard
├── DATA_NOTES.md                  # Scenario facts vs. demo assumptions
├── Report_Full_EN.md              # Complete project report (Sections 1–13)
├── requirements.txt
└── README.md
```

## Setup & Run (Windows PowerShell / CMD)

```powershell
py -3.14 -m pip install -r requirements.txt
py -3.14 -m streamlit run app.py
```

*(Optional — using a virtual environment `.venv`)*:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

## Run Tests

```powershell
py -3.14 -m pytest -v
```

Expected result: **18 passed** (`13` in `tests/test_prediction.py` + `5` in `tests/test_planning.py`).

## Git Branch Status

- `main`: Final integrated and verified codebase (Demand Prediction + Meal Allocation + Streamlit UI + Report)
- `feature/meal-planning-app`: Role 2 development branch (merged into `main`)
