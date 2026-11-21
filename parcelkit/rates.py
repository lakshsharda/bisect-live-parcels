"""Shipping price = zone base fee + per-kg rate x billable weight. Prices in rupees."""
from .zones import zone_for

BASE_FEE = {1: 40, 2: 60, 3: 90, 4: 120, 5: 180}
PER_KG = {1: 10, 2: 14, 3: 20, 4: 26, 5: 35}


def price(distance_km: float, billable_kg: float) -> float:
    zone = zone_for(distance_km)
    return BASE_FEE[zone] + PER_KG[zone] * billable_kg
