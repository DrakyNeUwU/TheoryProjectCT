"""Command-line demo for the Smart Cafeteria Meal Planning Assistant."""

import argparse

from data_processing import DISHES, load_preorders_data, load_sales_data
from demand_prediction import predict_all_dishes
from meal_planning import plan_meals


def main():
    parser = argparse.ArgumentParser(description="Forecast demand and plan cafeteria portions.")
    parser.add_argument("--capacity", type=int, default=65, help="shared capacity (default: 65)")
    parser.add_argument("--no-event", action="store_true", help="forecast for a regular Monday")
    parser.add_argument(
        "--switch", nargs="+", action="extend", default=[], metavar="ID",
        help="pending preorder IDs to switch in this scenario",
    )
    args = parser.parse_args()

    try:
        sales = load_sales_data()
        preorders = load_preorders_data()
        prediction = predict_all_dishes(*(sales[dish] for dish in DISHES), event=not args.no_event)
        forecast = dict(zip(DISHES, (prediction["est_rice_demand"], prediction["est_noodle_demand"])))
        plan = plan_meals(forecast, preorders, args.capacity, args.switch)
    except ValueError as exc:
        parser.error(str(exc))

    print(f"Shared capacity: {args.capacity} | School event: {'no' if args.no_event else 'yes'}")
    pending = ", ".join(order["preorder_id"] for order in preorders if order["switch_status"] == "pending")
    print(f"Pending preorder IDs: {pending or 'none'}")
    print(f"Simulated switches: {', '.join(dict.fromkeys(args.switch)) or 'none'}")
    row = "{:<22}{:>10}{:>10}{:>10}{:>10}{:>10}"
    print(row.format("Dish", "M1", "Demand", "Reserved", "Prepare", "Unmet"))
    for dish, values in plan.items():
        print(row.format(
            dish, forecast[dish], values["demand"], values["reserved"],
            values["prepared"], values["unmet"],
        ))
    print(row.format(
        "Total", sum(forecast.values()),
        *(sum(values[field] for values in plan.values())
          for field in ("demand", "reserved", "prepared", "unmet")),
    ))


if __name__ == "__main__":
    main()
