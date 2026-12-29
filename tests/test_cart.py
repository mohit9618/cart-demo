import pytest

from cart import Cart


def test_total():
    cart = Cart()
    cart.add("pen", 10, 3)
    cart.add("book", 100)
    assert cart.total() == 130


def test_rejects_negative_price():
    with pytest.raises(ValueError):
        Cart().add("pen", -1)
