import pytest
from parcelkit.zones import zone_for

def test_zone_limits_are_inclusive():
    """Zone limits should be inclusive.

    The original implementation returned the correct zone for distances exactly on a limit.
    The buggy change using ``bisect_right`` makes those limits exclusive, causing
    ``zone_for(50)`` to return 2 instead of 1 (and similarly for other limits).
    """
    assert zone_for(50) == 1
    assert zone_for(200) == 2
    assert zone_for(600) == 3
    assert zone_for(1500) == 4
    # Distances beyond the last limit should map to zone 5.
    assert zone_for(1501) == 5
