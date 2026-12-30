---
title: "Factory method in Python: alternative constructor with @classmethod"
description: "Use @classmethod as an alternative constructor in Python: Order.from_line builds an object from text, cls keeps subclasses working, checks stay in __init__."
---

# Factory method — construct an order from text

Iryna brought two printouts. The kitchen had two cups of tea on its list. The driver had five.

Maksym circled the fields in the new till record, `tea,5,2`.

“Five is the price. Two is the quantity. You updated the kitchen report, but the driver’s report still reads the second field as the quantity.”

“I’ll put the parsing in `Order.from_line`,” Anna said. “Both reports can read the quantity from the same order.”

**Try it on paper.** Start with yesterday’s two fields, `tea,2`. If the till adds a price between them, where will you update the parser?

**In short.** A class has one `__init__`, but it can have several ways in. An **alternative constructor** is a `@classmethod` that prepares the data and calls `cls(...)`. By convention its name starts with `from_`.

## The naive attempt: parse everywhere

```python
class Order:
    def __init__(self, item, count):
        self.item, self.count = item, count

line = "tea, 2"
item, count = line.split(",")
order = Order(item, count)
print(order.count * 3)
```

```text
 2 2 2
```

Three portions should make 6. The count stayed text, and each copy of the parsing code can forget `int` in its own way. Should `__init__` accept a line instead? Then code that already has an item and a number would have to build text first.

## Follow the decision

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    Line["'tea, 2'"] --> Parser["from_line"]
    Values["'tea', 2"] --> Init["__init__<br>checks the values"]
    Parser -->|"cls(...)"| Init
    Init --> Order["Order"]
    class Line,Values step
    class Parser warning
    class Init decision
    class Order success
```

```python
class Order:
    def __init__(self, item, count):
        if count <= 0:
            raise ValueError(f"count must be positive, got {count}")
        self.item, self.count = item, count

    @classmethod
    def from_line(cls, line):
        item, count = line.split(",")
        return cls(item.strip(), int(count))

order = Order.from_line("tea, 2")
print(order.item, order.count * 3)
Order.from_line("tea, 0")
```

```text
tea 6
ValueError: count must be positive, got 0
```

The rule lives in `__init__`, so it protects both ways in. `from_line` only translates text into values.

## Why `cls` and not `Order`

🤔 **Predict first.** `Pickup` inherits `from_line`. What type will it create?

```python
class Pickup(Order):
    pass

print(type(Pickup.from_line("tea,2")).__name__)
```

<details markdown="1">
<summary>Check yourself</summary>

```text
Pickup
```

`cls` is the class through which the method was called. If the method said `return Order(...)`, a pickup order would silently become an ordinary one.

</details>

## `classmethod`, `staticmethod` or a function?

| Method | First argument | Use it when |
|---|---|---|
| ordinary | `self`, the object | it works with one existing object |
| `@classmethod` | `cls`, the class | it creates an object |
| `@staticmethod` | nothing | it is a helper that needs neither |

## Where you have met it

```python
from datetime import date

print(date.fromisoformat("2026-12-25").year)
print(dict.fromkeys(["tea", "coffee"], 0))
```

```text
2026
{'tea': 0, 'coffee': 0}
```

In the classic book on patterns, **Factory Method** means something wider: a base class calls a creation method, and subclasses override it to choose the product. In Python, the alternative constructor is the form you will meet most often. When the choice depends on data, a dictionary of classes is usually enough.

## Check your understanding

<details markdown="1">
<summary>Why not put the check into <code>from_line</code>?</summary>

`Order("tea", 0)` would then skip it. A rule about the object belongs where every object passes.

</details>

<details markdown="1">
<summary>The till now also sends JSON. What do you add?</summary>

Another class method, for example `from_json`. `__init__` and `from_line` stay as they are.

</details>

**Change one requirement.** The line gets a third field, the price. Count the places you have to change.

[State machine: prevent a second collection](pattern_01_state_machine.md) · [Rules of a class](../01a_class_rules.ipynb) · [All patterns](index.md)
