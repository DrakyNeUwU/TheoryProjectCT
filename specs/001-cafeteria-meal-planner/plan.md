# Implementation Plan: Smart Cafeteria Meal Planning Assistant

**Feature ID**: `001-cafeteria-meal-planner`  
**Branch**: `feature/meal-planning-app`  
**Date**: `2026-12-03`

## 1. Technical Context

- **Language / Runtime**: Python `3.14.5` (verified via `py -3.14 -m pytest -v`)
- **Dependencies (`requirements.txt`)**:
  - `streamlit>=1.32.0`
  - `pandas>=2.0.0`
  - `pytest>=8.0.0`
- **Data Storage**: Local CSV files (`data/sales.csv`, `data/preorders.csv`)
- **Baseline Test Suite**: `py -3.14 -m pytest -v` -> `6 passed in 0.08s`
  - `tests/test_planning.py`: 5 tests (`test_preorder_switches_zero_and_four`, `test_preorder_invalid_switch_raises`, `test_allocate_meals_respects_capacity_cap`, `test_allocate_meals_under_capacity`, `test_allocate_meals_respects_minimum_preorders`)
  - `tests/test_prediction.py`: 1 test (`test_predict_demand_with_event_and_stockout`)

## 2. Project Structure

```text
C:\Code\Code\TDTT\TheoryProject\TheoryProjectCT\
├── .gitignore
├── README.md
├── Section_4_5_Report.md
├── requirements.txt
├── app.py
├── data_processing.py
├── demand_prediction.py
├── meal_planning.py
├── preorder_management.py
├── data/
│   ├── preorders.csv
│   └── sales.csv
├── specs/
│   └── 001-cafeteria-meal-planner/
│       ├── spec.md
│       ├── research.md
│       ├── plan.md
│       ├── data-model.md
│       ├── quickstart.md
│       └── contracts/
│           └── module-contracts.md
└── tests/
    ├── test_planning.py
    └── test_prediction.py
```

## 3. Role 1 / Role 2 Scope & Boundaries (M2-Only Planning)

This plan is scoped strictly to **Role 2 (M2)**. No implementation tasks are planned for Role 1 (M1); M1's files are treated strictly as read-only input dependencies and interface boundaries.

| Role | Branch | Files | Scope Status | Key Symbols / Responsibilities |
| :--- | :--- | :--- | :--- | :--- |
| **Role 2 (M2)** — Application & Planning | `feature/meal-planning-app` | `app.py`, `meal_planning.py`, `preorder_management.py`, `tests/test_planning.py`, `README.md`, `requirements.txt`, `Section_4_5_Report.md` (M2 sections) | **In Scope (M2 Owned)** | `adjust_preorders`, `allocate_meals`, Streamlit UI, M2 tests & docs |
| **Role 1 (M1)** — Data Analysis & Algorithm | `feature/demand-prediction` | `data_processing.py`, `demand_prediction.py`, `data/sales.csv`, `data/preorders.csv`, `tests/test_prediction.py` | **Read-Only Input Dependency / Interface Boundary** | `load_sales`, `load_preorders`, `predict_demand`, baseline CSV inputs |

### Integration Boundary Notes
- Role 2 modules (`preorder_management.py`, `meal_planning.py`) depend only on standard Python typing and numeric inputs (`est_rice_demand`, `est_noodle_demand`, `max_capacity`, `min_rice`, `min_noodles`).
- `app.py` currently imports `allocate_meals` from `meal_planning` and `adjust_preorders` from `preorder_management`, and calculates `est_rice_demand` / `est_noodle_demand` inline. Any M2 integration that consumes M1's `predict_demand` or CSV loaders must treat M1's modules and CSVs as read-only interfaces.

## 4. PowerShell Setup, Run, and Test Workflow

Run all commands from `C:\Code\Code\TDTT\TheoryProject\TheoryProjectCT`:

### Option A: Using existing Python 3.14 installation
```powershell
cd C:\Code\Code\TDTT\TheoryProject\TheoryProjectCT
py -3.14 -m pytest -v
py -3.14 -m streamlit run app.py
```

### Option B: Clean virtual environment setup
```powershell
cd C:\Code\Code\TDTT\TheoryProject\TheoryProjectCT
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v
streamlit run app.py
```
