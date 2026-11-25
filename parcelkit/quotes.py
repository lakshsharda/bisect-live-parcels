"""Quotes: price plus an estimated delivery time."""
from dataclasses import dataclass

from .rates import price
from .weights import billable_kg
from .zones import zone_for

DELIVERY_DAYS = {1: 1, 2: 2, 3: 3, 4: 4, 5: 6}


@dataclass
class Parcel:
    weight_kg: float
    length_cm: float
    width_cm: float
    height_cm: float


@dataclass
class Quote:
    zone: int
    billable_kg: float
    price: float
    days: int


FRAGILE_SURCHARGE = 25


def quote(parcel: Parcel, distance_km: float, fragile: bool = False) -> Quote:
    kg = billable_kg(parcel.weight_kg, parcel.length_cm, parcel.width_cm, parcel.height_cm)
    zone = zone_for(distance_km)
    extra = FRAGILE_SURCHARGE if fragile else 0
    return Quote(zone, kg, price(distance_km, kg) + extra, DELIVERY_DAYS[zone])
