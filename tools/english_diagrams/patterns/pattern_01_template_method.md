# Template method — share the order of operations

How can every delivery option reject negative distances before calculating a price?

## Follow the decision

The base operation fixes the sequence. Subclasses implement one step. This works when the sequence is stable and the implementations agree on the input contract.

```mermaid
flowchart TD
Quote --> Validate
Validate --> Cost
Cost --> Courier
Cost --> Pickup
```

## Run the example

```python
class Delivery:
    def quote(self, km):
        if km < 0:
            raise ValueError("Distance")
        return self.cost(km)
    def cost(self, km):
        raise NotImplementedError

class Courier(Delivery):
    def cost(self, km):
        return 8 * km

class Pickup(Delivery):
    def cost(self, km):
        return 0

assert [m.quote(2) for m in (Courier(), Pickup())] == [16, 0]
```

## Change one requirement

Override quote instead of cost. Which guarantee could disappear? Add a test for both implementations.

[Analytics template — a shared filter](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/pattern_template_method_analytics/) · [All patterns](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/)
