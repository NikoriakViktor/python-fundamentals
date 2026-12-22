# Value object — compare money by meaning

Are two separately created amounts interchangeable?

## Follow the decision

Compare integer minor units together with currency. A frozen dataclass gives these immutable fields consistent equality and hashing, so equal amounts collapse in a set.

```mermaid
flowchart TD
ReceiptA --> AmountA
ReceiptB --> AmountB
AmountA --> Equality
AmountB --> Equality
```

## Run the example

```python
from dataclasses import dataclass
@dataclass(frozen=True)
class Money:
    units: int
    currency: str

a = Money(100, "UAH")
b = Money(100, "UAH")
assert a == b and a is not b
assert len({a, b, Money(100, "EUR")}) == 2
```

## Change one requirement

Would two different orders with the same price also be interchangeable? Identify the missing identity field.

[Factory method — construct an order from text](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/pattern_01_factory_method/) · [All patterns](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/)
