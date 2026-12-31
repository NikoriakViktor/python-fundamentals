from itertools import permutations

from dispatch import Dispatcher, Order


def test_urgent_deadline_then_id():
    tickets = [Order(3, "A", "09:30"), Order(9, "B", "09:10"), Order(7, "C", "09:30")]
    for arrival in permutations(tickets):
        desk = Dispatcher()
        for order in arrival:
            desk.receive(order, urgent=True)
        assert [desk.assign("Oleh").order_id for _ in tickets] == [9, 3, 7]


def test_shift_from_address_to_reassignment():
    calls = []

    def quote(start, end):
        calls.append((start, end))
        return 100

    desk = Dispatcher(["Park 1", "Park 12", "Port 5"], quote, cache_size=2)
    assert desk.suggest("Par") == ["Park 1", "Park 12"]
    assert desk.suggest("Park 1", limit=1) == ["Park 1"]
    for end in ["Park 1", "Park 12", "Park 1", "Port 5", "Park 1", "Park 12"]:
        assert desk.route_price("Cafe", end) == 100
    assert [end for _, end in calls] == ["Park 1", "Park 12", "Port 5", "Park 12"]
    assert desk.cache_stats == {"hits": 2, "misses": 4, "size": 2}

    first = Order(425, "Park 1")
    desk.receive(first)
    desk.receive(Order(426, "Park 12"))
    assert desk.assign("Oleh") == first
    desk.receive(Order(427, "Port 5", "09:10"), urgent=True)
    assert desk.undo() == ("Oleh", first)
    assert desk.assigned_to("Oleh") == []
    assert [desk.assign("Ostap").order_id for _ in range(3)] == [425, 427, 426]
    assert len(desk) == 0
