"""Ticket price calculation for a single order.

Prices are integer cents throughout, to avoid floating-point rounding.
"""

CHILD_DISCOUNT_PERCENT = 50


def child_price_cents(adult_price_cents: int) -> int:
    """Return the child price for an adult price, rounded down to whole cents."""
    return adult_price_cents * (100 - CHILD_DISCOUNT_PERCENT) // 100


def order_total_cents(adult_count: int, child_count: int, adult_price_cents: int) -> int:
    """Return the total for an order of adult and child tickets at one adult price."""
    return adult_count * adult_price_cents + child_count * child_price_cents(adult_price_cents)
