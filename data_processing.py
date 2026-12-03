"""Load and validate CSV data without external dependencies."""
import csv
from pathlib import Path
from demand_prediction import _validate_record

BASE_DIR = Path(__file__).resolve().parent
DISHES = ('chicken_rice', 'chicken_noodle_soup')


def _read_csv(file_path, required):
    path = Path(file_path)
    if not path.is_absolute() and not path.exists():
        path = BASE_DIR / path
    try:
        with path.open(encoding='utf-8-sig', newline='') as file:
            reader = csv.DictReader(file)
            if not required.issubset(reader.fieldnames or []):
                raise ValueError(f'Missing required columns in {path}')
            return list(reader)
    except OSError as exc:
        raise ValueError(f'Cannot read {path}') from exc


def _bool(value):
    if value is not None and value.strip().lower() in ('true', 'false'):
        return value.strip().lower() == 'true'
    raise ValueError('Expected True or False')


def _optional(value, converter):
    return converter(value) if value is not None and value.strip() else None


def validate_sales_data(records):
    if not isinstance(records, list) or not records:
        raise ValueError('Expected a non-empty list of records')
    total = 0
    for record in records:
        _, weight, *_ = _validate_record(record)
        total += weight
    if total <= 0:
        raise ValueError('Total weight must be greater than zero')
    return True


def load_sales_data(file_path='data/sales.csv'):
    required = {'dish_id', 'sales', 'sold_out', 'unmet_evidence', 'unmet_demand', 'alpha', 'weight'}
    result = {dish: [] for dish in DISHES}
    for line, row in enumerate(_read_csv(file_path, required), start=2):
        try:
            dish = row['dish_id']
            if dish not in result:
                raise ValueError('Unknown dish_id')
            record = {
                'sales': int(row['sales']),
                'sold_out': _bool(row['sold_out']),
                'unmet_evidence': _bool(row['unmet_evidence']),
                'unmet_demand': _optional(row['unmet_demand'], int),
                'alpha': _optional(row['alpha'], float),
                'weight': float(row['weight']),
            }
            _validate_record(record)
            result[dish].append(record)
        except (ValueError, TypeError) as exc:
            raise ValueError(f'Sales CSV line {line}: {exc}') from exc
    for records in result.values():
        validate_sales_data(records)
    return result


def load_preorders_data(file_path='data/preorders.csv'):
    required = {'preorder_id', 'original_dish', 'alternative_dish', 'quantity', 'switch_status'}
    result = []
    seen = set()
    for line, row in enumerate(_read_csv(file_path, required), start=2):
        try:
            quantity = int(row['quantity'])
            if not row['preorder_id'] or row['preorder_id'] in seen:
                raise ValueError('Missing or duplicate preorder ID')
            if row['original_dish'] not in DISHES or row['alternative_dish'] not in DISHES or row['original_dish'] == row['alternative_dish']:
                raise ValueError('Invalid dish selection')
            if quantity <= 0 or row['switch_status'] not in ('pending', 'confirmed', 'declined'):
                raise ValueError('Invalid quantity or switch status')
            seen.add(row['preorder_id'])
            result.append({**row, 'quantity': quantity})
        except (ValueError, TypeError) as exc:
            raise ValueError(f'Preorder CSV line {line}: {exc}') from exc
    return result
