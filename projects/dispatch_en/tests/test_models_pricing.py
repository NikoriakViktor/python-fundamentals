import pytest

from dispatch import Order
from dispatch.__main__ import main
from dispatch.pricing import estimate_price


def test_order_str_with_and_without_deadline():
    assert str(Order(7, "Khoryva, 5")) == "#7 Khoryva, 5"
    assert str(Order(8, "Khreshchatyk, 1", "09:25")) == "#8 Khreshchatyk, 1 by 09:25"


def test_order_is_immutable_value():
    order = Order(7, "Khoryva, 5")
    assert order == Order(7, "Khoryva, 5")
    with pytest.raises(AttributeError):
        order.address = "another"


@pytest.mark.parametrize("origin, destination, price", [
    ("Podil", "Podil", 60),
    ("Podil", "Center", 105),
    ("Center", "Podil", 105),       # the distance does not depend on the direction
    ("Podil", "Obolon", 165),
])
def test_estimate_price(origin, destination, price):
    assert estimate_price(origin, destination) == price


def test_unknown_route_raises():
    with pytest.raises(KeyError):
        estimate_price("Podil", "Brovary")


def test_demo_runs(capsys):
    main()
    out = capsys.readouterr().out
    assert "Oksana ← #104 Olehivska, 3 by 09:25" in out
    assert "{'hits': 1, 'misses': 2, 'size': 2}" in out
