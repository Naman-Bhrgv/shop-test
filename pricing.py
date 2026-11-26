"""Discount and shipping rules for the shop. All amounts are in euros."""

LOYALTY_ORDERS_REQUIRED = 5     # past orders needed to count as a loyal customer
LOYALTY_DISCOUNT = 0.15         # 15 percent off for loyal customers
FREE_SHIPPING_MINIMUM = 50.00   # orders of this amount or more ship free
SHIPPING_FEE = 4.90


def discount_for(past_orders: int) -> float:
    """Return the discount rate for a customer."""
    if past_orders >= LOYALTY_ORDERS_REQUIRED:
        return LOYALTY_DISCOUNT
    return 0.0


def shipping_cost(amount: float) -> float:
    """Shipping is free for large orders, otherwise a flat fee."""
    if amount >= FREE_SHIPPING_MINIMUM:
        return 0.0
    return SHIPPING_FEE


def order_total(subtotal: float, past_orders: int) -> float:
    """Apply the discount first, then add shipping on the discounted amount."""
    discounted = subtotal * (1 - discount_for(past_orders))
    return round(discounted + shipping_cost(discounted), 2)
