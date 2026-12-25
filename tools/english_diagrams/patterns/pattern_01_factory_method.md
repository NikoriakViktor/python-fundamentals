# Factory method — construct an order from text

How can a pickup order inherit a parser and still produce a Pickup?

## Follow the decision

The class method receives the class used for the call. Calling cls preserves that choice. This is an alternative constructor for a simple two-field format.

```mermaid
flowchart TD
Line --> Parser
Parser -->|cls| Order
Parser -->|cls| Pickup
```

## Run the example

```python
class Order:
    def __init__(self, item, count):
        self.item, self.count = item, count
    @classmethod
    def from_line(cls, line):
        item, count = line.split(",")
        return cls(item.strip(), int(count))

class Pickup(Order):
    pass

assert type(Pickup.from_line("tea,2")) is Pickup
```

## Change one requirement

Add quantity validation that also runs for direct construction. Where should that rule live?

[State machine — prevent a second collection](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/pattern_01_state_machine/) · [All patterns](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/)
