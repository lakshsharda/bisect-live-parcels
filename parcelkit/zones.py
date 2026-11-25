"""Delivery zones by road distance in km. Zone limits are inclusive: 50 km is still zone 1."""

ZONE_LIMITS_KM = [50, 200, 600, 1500]  # upper limit of zones 1..4; anything farther is zone 5


def zone_for(distance_km: float) -> int:
    if distance_km < 0:
        raise ValueError("distance cannot be negative")
    for i, limit in enumerate(ZONE_LIMITS_KM):
        if distance_km <= limit:
            return i + 1
    return len(ZONE_LIMITS_KM) + 1


ZONE_NAMES = {1: "Local", 2: "Regional", 3: "National", 4: "Long haul", 5: "Remote"}


def zone_name(zone: int) -> str:
    return ZONE_NAMES[zone]


def zones_covered(max_km: float) -> list[int]:
    """Zones a courier with this range can serve."""
    return [z for z in range(1, len(ZONE_LIMITS_KM) + 2) if z == 1 or ZONE_LIMITS_KM[z - 2] < max_km]
