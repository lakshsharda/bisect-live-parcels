"""Plain-text manifest for a batch of quoted parcels."""
from .quotes import Quote


def manifest_line(label: str, q: Quote) -> str:
    return f"{label}: zone {q.zone}, {q.billable_kg} kg, Rs {q.price:.2f}, {q.days} day(s)"


def totals(quotes: list[Quote]) -> str:
    return f"{len(quotes)} parcels, Rs {sum(q.price for q in quotes):.2f}"


def total_weight(quotes: list[Quote]) -> str:
    return f"{sum(q.billable_kg for q in quotes):.1f} kg billable"
