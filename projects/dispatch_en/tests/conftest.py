import pytest

from dispatch import Dispatcher, Order


@pytest.fixture
def addresses():
    return ["Khreshchatyk, 1", "Khreshchatyk, 22", "Khoryva, 5", "Obolonska, 12", "Olehivska, 3"]


@pytest.fixture
def dispatcher(addresses):
    return Dispatcher(addresses)


@pytest.fixture
def make_order():
    """A factory of orders: the numbers go one after another."""
    counter = iter(range(1, 1000))

    def make(address="Khoryva, 5", deadline=None):
        return Order(next(counter), address, deadline)

    return make
