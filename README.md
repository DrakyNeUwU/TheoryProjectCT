# Smart Cafeteria Meal Planning Assistant

MVP decision-support app for planning daily portions of **chicken rice** and **chicken noodle soup** under shared ingredient capacity (`65` portions), early stockout signals, school event demand shifts, and switchable preorders.

## Repository Structure

```text
Smart-Cafeteria-Assistant/
├── data/
│   ├── sales.csv
│   └── preorders.csv
├── tests/
│   ├── test_prediction.py
│   └── test_planning.py
├── data_processing.py
├── demand_prediction.py
├── meal_planning.py
├── preorder_management.py
├── app.py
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

## Git Branch Workflow

- `main`: Final integrated code
- `feature/demand-prediction`: Member 1 (Data Analysis & Algorithm)
- `feature/meal-planning-app`: Member 2 (Application & Planning)
