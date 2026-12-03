"""Turn the M1 forecast and known preorders into a preparation plan."""

from data_processing import DISHES


def plan_meals(forecast, preorders, capacity, switch_ids=()):
    """Plan a scenario using validated CSV records and dish-keyed forecasts."""
    if type(capacity) is not int or capacity < 0:
        raise ValueError("Capacity must be a nonnegative integer.")

    pending_ids = {
        order["preorder_id"] for order in preorders
        if order["switch_status"] == "pending"
    }
    selected = set(switch_ids)
    invalid_ids = selected - pending_ids
    if invalid_ids:
        raise ValueError("These IDs are not pending preorders: " + ", ".join(sorted(invalid_ids)))

    original_bookings = dict.fromkeys(DISHES, 0)
    reserved = dict.fromkeys(DISHES, 0)
    for order in preorders:
        original = order["original_dish"]
        destination = original
        if order["switch_status"] == "confirmed" or order["preorder_id"] in selected:
            destination = order["alternative_dish"]
        original_bookings[original] += order["quantity"]
        reserved[destination] += order["quantity"]

    reserved_total = sum(reserved.values())
    if reserved_total > capacity:
        raise ValueError(f"Capacity {capacity} cannot cover {reserved_total} known preorders.")

    unreserved = {
        dish: max(0, forecast[dish] - original_bookings[dish]) for dish in DISHES
    }
    remaining_capacity = capacity - reserved_total
    unreserved_total = sum(unreserved.values())
    allocation = unreserved.copy()
    if unreserved_total > remaining_capacity:
        remainders = {}
        for dish in DISHES:
            allocation[dish], remainders[dish] = divmod(
                remaining_capacity * unreserved[dish], unreserved_total
            )
        slots = remaining_capacity - sum(allocation.values())
        priority = sorted(DISHES, key=remainders.get, reverse=True)
        for dish in priority[:slots]:
            allocation[dish] += 1

    return {
        dish: {
            "demand": reserved[dish] + unreserved[dish],
            "reserved": reserved[dish],
            "prepared": reserved[dish] + allocation[dish],
            "unmet": unreserved[dish] - allocation[dish],
        }
        for dish in DISHES
    }
