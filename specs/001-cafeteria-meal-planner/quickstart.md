# Quickstart & Validation Scenarios (PowerShell — Role 2 / M2 Scope)

Run all commands from the repository root: `C:\Code\Code\TDTT\TheoryProject\TheoryProjectCT`.

> **Scope Boundary**: Validation below targets **Role 2 (M2)** deliverables (`app.py`, `meal_planning.py`, `preorder_management.py`, `tests/test_planning.py`, `requirements.txt`). Role 1 (M1) modules (`data_processing.py`, `demand_prediction.py`, `data/*.csv`) are treated as read-only input dependencies.

## 1. Environment Setup (venv + dependencies)

```powershell
Set-Location "C:\Code\Code\TDTT\TheoryProject\TheoryProjectCT"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

> **Note**: If PowerShell blocks script activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` first, or invoke `.\.venv\Scripts\python.exe` directly.

## 2. Run Role 2 (M2) Automated Tests (`pytest`)

```powershell
Set-Location "C:\Code\Code\TDTT\TheoryProject\TheoryProjectCT"
.\.venv\Scripts\python.exe -m pytest tests/test_planning.py -v
```

Primary Role 2 test suite (`tests/test_planning.py`):
- `test_preorder_switches_zero_and_four`
- `test_preorder_invalid_switch_raises`
- `test_allocate_meals_respects_capacity_cap`
- `test_allocate_meals_under_capacity`
- `test_allocate_meals_respects_minimum_preorders`

*(Optional full-repo regression run including read-only M1 `tests/test_prediction.py`: `.\.venv\Scripts\python.exe -m pytest -v`)*

## 3. CLI Smoke Validation Scenarios (Role 2 / M2)

### 3.1 Verify Preorder Switching & 65-Portion Allocation (`preorder_management.py`, `meal_planning.py`)

```powershell
.\.venv\Scripts\python.exe -c "from preorder_management import adjust_preorders; from meal_planning import allocate_meals; p = adjust_preorders(0, 0, 2, 4); print(p); print(allocate_meals(55.6, 32.0, 65, p['rice_min'], p['noodle_min']))"
```

### 3.2 Optional Read-Only M1 Boundary Check (`data_processing.py`, `demand_prediction.py`)

```powershell
.\.venv\Scripts\python.exe -c "from data_processing import load_sales, load_preorders; from demand_prediction import predict_demand; print(len(load_sales()), len(load_preorders())); print(predict_demand(40, True, 8, 25, True, 20.0))"
```

## 4. Launch Streamlit App (`app.py`)

```powershell
Set-Location "C:\Code\Code\TDTT\TheoryProject\TheoryProjectCT"
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Open the local URL printed by Streamlit (typically `http://localhost:8501`) and verify:
1. Default inputs (`max_capacity=65`, `hist_rice=40`, `sold_out_early=True`, `unmet_rice=8`, `hist_noodles=25`, `school_event=True`, `event_uplift_pct=20`, `switching_customers=2`) show `Total portions` equal to `65/65` and the warning `"Estimated demand exceeds available capacity."`.
2. Adjusting `Customers switching to noodles (out of 4)` from `0` to `4` updates `Recommended Portions` and the comparison bar chart without exceeding `65`.
