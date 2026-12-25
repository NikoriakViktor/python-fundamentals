---
title: "Service and aggregate in Python: who checks the rule?"
description: "Service layer and aggregate in Python with one example: the order protects its own rules, and the service coordinates the order and the couriers."
---

# Service and aggregate — dispatch a paid order

A courier delivered an order that nobody had paid for. Anna finds the check in the web page. The Telegram bot never had it. “Who should know that an unpaid order cannot leave?” asks Maksym.

**In short.** An **aggregate** is an object that protects its own rules: no one can put it into a wrong state. A **service** coordinates several objects to finish one task. It decides the order of steps, not the rules.

## The naive attempt: every caller checks

```python
order = {"paid": False, "courier": None}

def from_website(order, name):
    if order["paid"]:
        order["courier"] = name

def from_bot(order, name):
    order["courier"] = name

from_website(order, "Taras")
print(order)
from_bot(order, "Taras")
print(order)
```

```text
{'paid': False, 'courier': None}
{'paid': False, 'courier': 'Taras'}
```

The rule was written correctly in one place and forgotten in the other. The order itself could not defend itself.

## Follow the decision

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

        Site["website"] --> Service["DeliveryService.dispatch()"]
        Bot["bot"] --> Service
        Service -->|1| Lookup["find a courier"]
        Service -->|2| Order["order.assign()"]
        Order --> Rule{"paid and<br>still free?"}
        Rule -->|yes| Assigned["assigned"]
        Rule -->|no| Error["ValueError"]
        class Site,Bot,Lookup step
        class Service,Order warning
        class Rule decision
        class Assigned success
        class Error error
```

```python
class Order:
    def __init__(self, paid):
        self.paid, self.courier = paid, None

    def assign(self, name):
        if not self.paid:
            raise ValueError("the order is not paid")
        if self.courier is not None:
            raise ValueError(f"already assigned to {self.courier}")
        self.courier = name

class DeliveryService:
    def __init__(self, find_courier):
        self.find_courier = find_courier

    def dispatch(self, order):
        name = self.find_courier()
        order.assign(name)
        return f"{name} is on the way"

service = DeliveryService(lambda: "Taras")
print(service.dispatch(Order(paid=True)))
service.dispatch(Order(paid=False))
```

```text
Taras is on the way
ValueError: the order is not paid
```

The website and the bot now call the same service. Even a caller that skips the service meets the rule, because it lives in `Order`.

🤔 **Predict first.** The same paid order is dispatched twice. Which line stops it, and who is the courier afterwards?

```python
order = Order(paid=True)
service.dispatch(order)
try:
    service.dispatch(order)
except ValueError as error:
    print("ValueError:", error)
print(order.courier)
```

```text
ValueError: already assigned to Taras
Taras
```

<details markdown="1">
<summary>Check yourself</summary>

The second `if` in `assign`. The courier is still the first one: the check runs before the change, so a refused call leaves the order as it was.

</details>

## Who answers which question

| Question | Object |
|---|---|
| May this order get a courier? | `Order`, the aggregate |
| Who is free now? | the lookup |
| What happens first and what second? | `DeliveryService` |
| How do we show the answer? | the website or the bot |

## What this example leaves out

Here the lookup only reads. If finding a courier also *reserved* them, a refused order would leave a courier waiting for nothing. Then the service has to release the reservation, or save both changes together. This is the job of a [Unit of Work](https://nikoriak.dev/python-architecture-patterns/en/architecture/repository/).

## Check your understanding

<details markdown="1">
<summary>Why not put the check of payment into the service?</summary>

Then code that calls `order.assign()` directly would skip it. A rule about one order belongs to the order.

</details>

<details markdown="1">
<summary>When is a separate service unnecessary?</summary>

When the task touches one object. `order.assign("Taras")` is clear without a class around it.

</details>

**Change one requirement.** A courier may carry at most two orders. Can `Order` check this? Who sees all the orders of one courier?

[Facade: one request to the dispatcher](pattern_01_facade.md) · [Services in Django](https://nikoriak.dev/notes_chat_app/en/06_application_architecture/services_selectors/) · [All patterns](index.md)
