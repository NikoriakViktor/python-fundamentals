---
title: "Separate checkout from reporting in Python: a small design"
description: "A small architecture example in Python: checkout writes immutable sales, reports read them, and a ledger refuses the same order twice."
---

# ShopHub — separate checkout from reporting

Iryna wants a new sales chart by tomorrow. Anna opens the code and sees that the total is calculated inside the payment function. “So a chart can break the till?” asks Maksym.

**In short.** Checkout and reporting change for different reasons. Let checkout write down facts, and let reports read them. Between them there is only a list of completed sales.

## The naive attempt: payment also counts

```python
stats = {"revenue": 0}

def checkout(amount):
    stats["revenue"] += amount
    return f"Paid {amount} UAH"

checkout(100)
checkout(250)
print(stats)
```

```text
{'revenue': 350}
```

Now Iryna asks for the largest sale. The amounts are gone: only the total was kept. Every new question needs a change in `checkout`, and it can answer only about future sales.

## Follow the decision

```mermaid
flowchart LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

        Checkout["checkout()"] -->|writes| Ledger["ledger: list of Sale"]
        Ledger -->|reads| Revenue["revenue()"]
        Ledger -->|reads| Largest["largest()"]
        class Checkout warning
        class Ledger decision
        class Revenue,Largest success
```

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Sale:
    order_id: int
    amount: int

def checkout(ledger, order_id, amount):
    ledger.append(Sale(order_id, amount))

def revenue(ledger):
    return sum(sale.amount for sale in ledger)

def largest(ledger):
    return max(ledger, key=lambda sale: sale.amount)

ledger = []
checkout(ledger, 7, 100)
checkout(ledger, 8, 250)
print(revenue(ledger), largest(ledger))
```

```text
350 Sale(order_id=8, amount=250)
```

`largest` was written after the sales, and it still answers about them. `frozen=True` means that a report cannot change a sale by accident.

🤔 **Predict first.** The network was slow, and the till sent order 7 twice. What is the revenue now?

```python
checkout(ledger, 7, 100)
print(revenue(ledger))
```

```text
450
```

<details markdown="1">
<summary>Check yourself</summary>

450, although only 350 was paid. A list accepts anything. The rule “one order, one sale” needs an owner.

</details>

## Give the rule an owner

```python
class Ledger:
    def __init__(self):
        self._sales = {}

    def add(self, sale):
        if sale.order_id in self._sales:
            raise ValueError(f"order {sale.order_id} is already recorded")
        self._sales[sale.order_id] = sale

    def __iter__(self):
        return iter(self._sales.values())

book = Ledger()
book.add(Sale(7, 100))
book.add(Sale(8, 250))
print(revenue(book))
book.add(Sale(7, 100))
```

```text
350
ValueError: order 7 is already recorded
```

`revenue` did not change. It needs something it can loop over, and `Ledger` provides that.

## What a real system adds

This ledger lives in memory and disappears with the program. A real one is a database table. The rule becomes a unique constraint on `order_id`, because two tills may write at the same moment and a check in Python cannot see the other process.

## When this is too much

If a script runs once a day and prints one number, a function with a loop is enough. Separate the parts when they start to change at different times.

## Check your understanding

<details markdown="1">
<summary>Why does the ledger store sales and not totals?</summary>

You can calculate any total from the sales. You cannot get the sales back from a total.

</details>

<details markdown="1">
<summary>Which part would you test without a payment system?</summary>

The reports. They need only a list of `Sale` objects, which a test can write by hand.

</details>

**Change one requirement.** A guest returns an order. Will you delete the sale or add a new fact?

[SOLID: review a change request](solid_principles.md) · [CQRS and events](https://nikoriak.dev/python-architecture-patterns/en/architecture/cqrs_and_events/) · [All patterns](index.md)
