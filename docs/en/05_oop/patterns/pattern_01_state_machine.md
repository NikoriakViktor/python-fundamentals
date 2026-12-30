---
title: "State machine in Python: order status with allowed transitions"
description: "Build a simple state machine in Python: a table of allowed transitions, a read-only status property and a clear error for an impossible move."
---

# State machine — prevent a second collection

“I took Cancel off the screen once the customer pays,” Maksym said. “That should do it.”

“What if I call the method from another program?” Anna asked.

His finger hovered over the screen.

“I know I can’t tap it here. I have no idea what the order itself would do.”

**Predict the outcome.** Two tablets share one order. The first records payment. The second still shows Cancel. What state should remain after it tries to cancel?

<details>
<summary>Anna’s hint</summary>

Cover the buttons. Look at the row for `paid` in the table below. Can you find `cancelled` among its destinations?

</details>

“The order has to check the request itself,” Maksym said. “The button just shows what’s available. After a refusal the order should still be paid.”

This café counter uses a short pickup sequence. In [the delivery lesson](../05_states.ipynb) the cutoff is courier dispatch. Try both rules. What should happen when a second tablet tries to hand over an already collected bag?

**In short.** A **state machine** has a list of states and a table of allowed moves between them. An object is always in exactly one state, and a move that is not in the table is refused.

## The naive attempt: flags

```python
class Order:
    def __init__(self):
        self.is_paid = False
        self.is_collected = False
        self.is_cancelled = False

order = Order()
order.is_collected = True
order.is_cancelled = True
print(order.is_paid, order.is_collected, order.is_cancelled)
```

```text
False True True
```

An unpaid order was collected and cancelled at the same time. Three flags give eight combinations, and only four of them make sense: open, paid, collected after payment, cancelled. How can the program make the other four impossible?

## Follow the decision

```mermaid
stateDiagram-v2
    direction LR
    [*] --> open
    open --> paid
    open --> cancelled
    paid --> collected
    collected --> [*]
    cancelled --> [*]
```

One status replaces the flags. The arrows become a dictionary:

```python
class SafeOrder:
    TRANSITIONS = {
        "open": {"paid", "cancelled"},
        "paid": {"collected"},
        "collected": set(),
        "cancelled": set(),
    }

    def __init__(self):
        self._status = "open"

    @property
    def status(self):
        return self._status

    def move(self, target):
        if target not in self.TRANSITIONS[self._status]:
            raise ValueError(f"cannot go from {self._status} to {target}")
        self._status = target

order = SafeOrder()
order.move("paid")
order.move("collected")
print(order.status)
order.move("collected")
```

```text
collected
ValueError: cannot go from collected to collected
```

The check comes before the assignment. If the move is refused, the order keeps its previous status.

## Close the side door

🤔 **Predict first.** Anna forgets about `move` and writes `order.status = "open"`. What happens?

<details markdown="1">
<summary>Check yourself</summary>

```python
order.status = "open"
```

```text
AttributeError: property 'status' of 'SafeOrder' object has no setter
```

The property can be read but not written. `order._status = "open"` would still work: the underscore is an agreement, not a lock. But nobody writes it by accident.

</details>

## Add a state without touching `move`

The café starts to accept returns. The method does not change, only the table does:

```python
class ReturnableOrder(SafeOrder):
    TRANSITIONS = {
        **SafeOrder.TRANSITIONS,
        "collected": {"returned"},
        "returned": set(),
    }

order = ReturnableOrder()
for step in ("paid", "collected", "returned"):
    order.move(step)
print(order.status)
```

```text
returned
```

`self.TRANSITIONS` finds the table of the object’s own class, so ordinary orders still cannot be returned.

## Names for the states

Text is easy to misspell. With `enum.Enum` a wrong name fails where you wrote it:

```python
from enum import Enum

class Status(Enum):
    OPEN = "open"
    PAID = "paid"

print(Status("paid"), Status.PAID.value)
Status.PIAD
```

```text
Status.PAID paid
AttributeError: type object 'Status' has no attribute 'PIAD'
```

## Where it is useful

Orders, payments, support tickets, document approval: anything with a life cycle. If an object has two states and one move, a single Boolean is enough.

In a real system two tills may move the same order at the same moment. The table does not protect you there. The database has to check the old status and write the new one in a single step.

## Check your understanding

<details markdown="1">
<summary>Why is “cancelled” in the table, although it leads nowhere?</summary>

It is a final state. The empty set says so, and `self.TRANSITIONS[...]` does not fail with `KeyError`.

</details>

<details markdown="1">
<summary>What should a test check first?</summary>

The forbidden moves. Take each pair that is not in the table, and check that `move` raises an error and the status stays the same.

</details>

**Change one requirement.** Allow cancelling a paid order, but only with a refund. Is that one arrow or a new state?

[Service and aggregate: dispatch a paid order](pattern_02_service_aggregate.md) · [Encapsulation](../05_encapsulation.ipynb) · [All patterns](index.md)
