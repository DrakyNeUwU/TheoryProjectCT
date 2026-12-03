"""Adjusted weighted moving average (AWMA) for total dish demand."""
from decimal import Decimal, InvalidOperation, ROUND_CEILING


def _number(value, name, integer=False):
    if isinstance(value, bool) or not isinstance(value, (int, float, Decimal)):
        raise ValueError(f'{name} must be numeric')
    try:
        number = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError(f'Invalid {name}') from exc
    if not number.is_finite() or number < 0 or (integer and number != number.to_integral_value()):
        raise ValueError(f'Invalid {name}')
    return number


def _validate_record(record):
    if not isinstance(record, dict):
        raise ValueError('Each sales record must be a dictionary')
    sales = _number(record.get('sales'), 'sales', integer=True)
    weight = _number(record.get('weight'), 'weight')
    sold_out = record.get('sold_out')
    evidence = record.get('unmet_evidence')
    if type(sold_out) is not bool or type(evidence) is not bool:
        raise ValueError('sold_out and unmet_evidence must be boolean')
    unmet = record.get('unmet_demand')
    if unmet is not None:
        unmet = _number(unmet, 'unmet_demand', integer=True)
    alpha = record.get('alpha')
    if alpha is not None:
        alpha = _number(alpha, 'alpha')
    if sold_out and evidence and unmet is None and alpha is None:
        raise ValueError('Missing alpha for unknown unmet demand')
    return sales, weight, sold_out, evidence, unmet, alpha


def predict_demand(records, event=False, beta=0.2):
    if not isinstance(records, list) or not records:
        raise ValueError('A non-empty list of sales records is required')
    if type(event) is not bool:
        raise ValueError('event must be True or False')
    beta = _number(beta, 'beta')
    weighted_sum = Decimal(0)
    total_weight = Decimal(0)
    for record in records:
        sales, weight, sold_out, evidence, unmet, alpha = _validate_record(record)
        adjusted = sales
        if sold_out and evidence:
            adjusted = sales + unmet if unmet is not None else sales * (1 + alpha)
        weighted_sum += weight * adjusted
        total_weight += weight
    if total_weight <= 0:
        raise ValueError('Total weight must be greater than zero')
    demand = weighted_sum / total_weight
    if event:
        demand *= 1 + beta
    return int(demand.to_integral_value(rounding=ROUND_CEILING))


def predict_all_dishes(rice_records, noodle_records, event=False,
                       rice_beta=0.2, noodle_beta=0.2):
    return {
        'est_rice_demand': predict_demand(rice_records, event, rice_beta),
        'est_noodle_demand': predict_demand(noodle_records, event, noodle_beta),
    }
