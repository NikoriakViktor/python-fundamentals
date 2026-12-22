# State machine — prevent a second collection

Which operation becomes impossible after a customer collects an order?

## Follow the decision

Model a single status and the allowed outgoing moves. Validate the move first so a failed transition leaves the previous status intact.

```mermaid
flowchart TD
Open --> Paid
Open --> Cancelled
Paid --> Collected
```

## Run the example

```python
class SafeOrder:
    def __init__(self):
        self.status = "open"
    def move(self, target):
        allowed = {"open": {"paid", "cancelled"}, "paid": {"collected"}}
        if target not in allowed.get(self.status, set()):
            raise ValueError(target)
        self.status = target

order = SafeOrder()
order.move("paid")
order.move("collected")
assert order.status == "collected"
```

## Change one requirement

The example still permits direct assignment to status. Replace it with a read-only property and test repeated collection.

[Service and aggregate — dispatch a paid order](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/pattern_02_service_aggregate/) · [All patterns](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/)
