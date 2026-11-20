import pytest

from parcelkit.weights import billable_kg, volumetric_kg


def test_volumetric_weight():
    assert volumetric_kg(50, 40, 25) == 10


def test_heavy_small_parcel_bills_actual_weight():
    assert billable_kg(3.2, 20, 20, 10) == 3.5


def test_light_bulky_parcel_bills_volumetric_weight():
    assert billable_kg(2, 50, 40, 25) == 10


def test_weight_must_be_positive():
    with pytest.raises(ValueError):
        billable_kg(0, 10, 10, 10)
