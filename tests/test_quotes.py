from parcelkit.quotes import Parcel, quote

BOX = Parcel(weight_kg=1.8, length_cm=30, width_cm=20, height_cm=10)


def test_quote_for_a_nearby_city():
    q = quote(BOX, 35)
    assert (q.zone, q.billable_kg, q.price, q.days) == (1, 2.0, 60, 1)


def test_quote_exactly_on_the_200_km_limit_is_zone_2():
    q = quote(BOX, 200)
    assert (q.zone, q.price, q.days) == (2, 88, 2)


def test_quote_far_away():
    assert quote(BOX, 2500).days == 6


def test_fragile_parcels_pay_a_surcharge():
    assert quote(BOX, 35, fragile=True).price == 85
