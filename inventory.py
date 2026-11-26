"""Stock tracking for a small made-up online shop."""

LOW_STOCK_THRESHOLD = 7  # reorder when stock falls to this number or below

PRODUCTS = {
    "mug": {"price": 12.50, "stock": 40},
    "notebook": {"price": 6.00, "stock": 5},
    "backpack": {"price": 48.00, "stock": 15},
}


def is_available(name: str, quantity: int) -> bool:
    """True if the product exists and there is enough stock."""
    return name in PRODUCTS and PRODUCTS[name]["stock"] >= quantity


def remove_stock(name: str, quantity: int) -> None:
    """Take items out of stock, for example after an order."""
    if not is_available(name, quantity):
        raise ValueError(f"Not enough stock for {name}")
    PRODUCTS[name]["stock"] -= quantity


def add_stock(name: str, quantity: int) -> None:
    """Put items back, for example after a cancelled order."""
    PRODUCTS[name]["stock"] += quantity


def products_to_reorder() -> list[str]:
    """Names of products that are running low."""
    return [name for name, item in PRODUCTS.items()
            if item["stock"] <= LOW_STOCK_THRESHOLD]
