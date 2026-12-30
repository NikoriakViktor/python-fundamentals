# Mixin — trace a night surcharge

A three-kilometre courier trip costs 24 UAH. A flat night fee adds 15. Which class supplies the 24 and which turns it into 39?

## Follow the decision

Read the method resolution order from left to right. NightMixin delegates to the next implementation and adds a fixed fee. Every participant needs a compatible signature.

```mermaid
classDiagram
NightMixin <|-- NightCourier
Courier <|-- NightCourier
```

## Run the example

```python
class NightMixin:
    def cost(self, km):
        return super().cost(km) + 15

class Courier:
    def cost(self, km):
        return km * 8

class NightCourier(NightMixin, Courier):
    pass

assert NightCourier().cost(3) == 39
print(NightCourier.__mro__)
```

## Change one requirement

Reverse the bases. Why does the courier implementation end the lookup without adding a surcharge?

[Composition — combine delivery and discounts](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/pattern_03_composition/) · [All patterns](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/)
