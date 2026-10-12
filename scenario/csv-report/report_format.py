"""Local formatting helper used by the demonstration application."""

from decimal import Decimal


def format_amount(value: Decimal) -> str:
    return f"{value:.2f}"
