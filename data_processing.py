"""Data loading utilities for historical sales and preorders (Role 1)."""

from pathlib import Path
import pandas as pd


def load_sales(csv_path: str = "data/sales.csv") -> pd.DataFrame:
    """Load historical sales CSV."""
    return pd.read_csv(Path(csv_path))


def load_preorders(csv_path: str = "data/preorders.csv") -> pd.DataFrame:
    """Load preorders CSV."""
    return pd.read_csv(Path(csv_path))
