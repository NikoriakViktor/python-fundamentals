# ShopHub — separate checkout from reporting

Should a request for a new sales chart change how a customer pays?

## Follow the decision

ShopHub records completed sales as immutable facts. Checkout creates them and reporting reads them. This example uses an in-memory list so the boundary is visible. A production system would also need durable storage and duplicate handling.

```mermaid
flowchart TD
Checkout --> Sale
Sale --> Ledger
Ledger --> Revenue
Ledger --> Count
```

## Run the example

```python
from dataclasses import dataclass
@dataclass(frozen=True)
class Sale:
    order_id: int
    amount: int

def checkout(ledger, number, amount):
    ledger.append(Sale(number, amount))

def revenue(ledger):
    return sum(s.amount for s in ledger)

ledger = []
checkout(ledger, 7, 100)
assert revenue(ledger) == 100 and len(ledger) == 1
```

## Change one requirement

Submit order 7 twice. Where can you enforce unique identifiers if two checkouts share a ledger?

[SOLID — review a change request](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/solid_principles/) · [All patterns](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/)
