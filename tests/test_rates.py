from parcelkit.rates import price


def test_local_price():
    assert price(10, 2) == 60


def test_price_on_the_zone_1_limit_uses_zone_1_rates():
    assert price(50, 2) == 60


def test_price_on_the_zone_3_limit_uses_zone_3_rates():
    assert price(600, 1) == 110


def test_far_price():
    assert price(2000, 1.5) == 232.5


def test_heavy_parcel_price_scales_with_weight():
    assert price(10, 20) == 240
