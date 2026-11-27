from parcelkit.quotes import Parcel, quote
from parcelkit.reports import manifest_line, totals

BOX = Parcel(weight_kg=1.8, length_cm=30, width_cm=20, height_cm=10)


def test_manifest_line():
    assert manifest_line("A1", quote(BOX, 50)) == "A1: zone 1, 2.0 kg, Rs 60.00, 1 day(s)"


def test_totals():
    assert totals([quote(BOX, 10), quote(BOX, 120)]) == "2 parcels, Rs 148.00"


def test_total_weight():
    from parcelkit.reports import total_weight

    assert total_weight([quote(BOX, 10), quote(BOX, 120)]) == "4.0 kg billable"
