"""Billable weight: the larger of the actual weight and the volumetric weight, rounded up to 0.5 kg."""
import math


def volumetric_kg(length_cm: float, width_cm: float, height_cm: float) -> float:
    return length_cm * width_cm * height_cm / 5000


def billable_kg(actual_kg: float, length_cm: float, width_cm: float, height_cm: float) -> float:
    if actual_kg <= 0:
        raise ValueError("weight must be positive")
    raw = max(actual_kg, volumetric_kg(length_cm, width_cm, height_cm))
    return math.ceil(raw * 2) / 2
