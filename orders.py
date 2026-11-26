"""Placing and cancelling orders.  Run this file to see an example."""
from datetime import datetime, timedelta

import inventory
import pricing

MAX_ITEMS_PER_ORDER = 20
CANCEL_WINDOW_MINUTES = 30  # customers can cancel within this time


def place_order(items: dict[str, int], past_orders: int = 0) -> dict:
    """Check the order, reserve the stock and calculate the total.

    items maps a product name to a quantity, for example {"mug": 2}.
    """
    if not items or any(quantity <= 0 for quantity in items.values()):
        raise ValueError("Every order needs positive quantities")
    if sum(items.values()) > MAX_ITEMS_PER_ORDER:
        raise ValueError(f"An order can have at most {MAX_ITEMS_PER_ORDER} items")
    # Check everything first, so a failed order changes no stock.
    for name, quantity in items.items():
        if not inventory.is_available(name, quantity):
            raise ValueError(f"{name} is not available")

    subtotal = 0.0
    for name, quantity in items.items():
        inventory.remove_stock(name, quantity)
        subtotal += inventory.PRODUCTS[name]["price"] * quantity

    return {
        "items": dict(items),
        "total": pricing.order_total(subtotal, past_orders),
        "created": datetime.now(),
        "cancelled": False,
    }


def cancel_order(order: dict) -> None:
    """Cancel a recent order and return its items to stock."""
    if order["cancelled"]:
        raise ValueError("Order is already cancelled")
    if datetime.now() - order["created"] > timedelta(minutes=CANCEL_WINDOW_MINUTES):
        raise ValueError("Too late to cancel this order")
    for name, quantity in order["items"].items():
        inventory.add_stock(name, quantity)
    order["cancelled"] = True


if __name__ == "__main__":
    example = place_order({"mug": 2, "backpack": 1}, past_orders=6)
    print("Total:", example["total"])
    print("Reorder:", inventory.products_to_reorder())
    cancel_order(example)
    print("Cancelled:", example["cancelled"])
