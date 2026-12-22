# Service and aggregate — dispatch a paid order

Who checks whether the order is paid and who finds the courier?

## Follow the decision

The order protects its own transition. A service coordinates the order and an external lookup. Keep the lookup side-effect free here so a rejected assignment cannot reserve a vehicle.

```mermaid
flowchart TD
Service --> Lookup
Lookup --> Service
Service --> Order
Order --> Assignment
```

## Run the example

```python
class Order:
    def __init__(self, paid):
        self.paid, self.courier = paid, None
    def assign(self, name):
        if not self.paid or self.courier is not None:
            raise ValueError("Cannot assign")
        self.courier = name

class DeliveryService:
    def dispatch(self, order, lookup):
        order.assign(lookup())

order = Order(True)
DeliveryService().dispatch(order, lambda: "Anna")
assert order.courier == "Anna"
```

## Change one requirement

Attempt a second assignment. What additional coordination would an actual vehicle reservation need?

[Facade — one request to the dispatcher](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/pattern_01_facade/) · [All patterns](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/)
