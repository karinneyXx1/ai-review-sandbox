import pytest

from shop.discounts import loyalty_level


@pytest.mark.parametrize(
    "orders_count, expected",
    [(0, "basic"), (5, "basic"), (6, "silver"), (10, "silver"),
     (11, "gold"), (20, "gold"), (21, "platinum")],
)
def test_loyalty_levels(orders_count, expected):
    assert loyalty_level(orders_count) == expected
