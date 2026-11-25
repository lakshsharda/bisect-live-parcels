import pytest

from parcelkit.zones import zone_for


def test_local_delivery_is_zone_1():
    assert zone_for(12) == 1


def test_zone_limits_are_inclusive():
    assert zone_for(50) == 1
    assert zone_for(200) == 2


def test_just_past_a_limit_is_the_next_zone():
    assert zone_for(50.5) == 2


def test_far_away_is_the_last_zone():
    assert zone_for(4000) == 5


def test_negative_distance_is_rejected():
    with pytest.raises(ValueError):
        zone_for(-1)


def test_zone_name():
    from parcelkit.zones import zone_name

    assert zone_name(3) == "National"


def test_zones_covered():
    from parcelkit.zones import zones_covered

    assert zones_covered(300) == [1, 2, 3]
