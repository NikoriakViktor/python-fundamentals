---
title: "Value object in Python: frozen dataclass with equality and hash"
description: "Make a value object in Python with @dataclass(frozen=True): compare by value, use it in sets and dicts, refuse to add money to minutes."
---

# Value object — compare money by meaning

## One bowl or two?

Two identical messages arrived in Smachno. Both showed borscht for 95 UAH.

“I’ll delete the second one,” Anna said. “I don’t want a lost connection to make us cook an extra portion.”

“What if I ordered the same thing?” Maksym turned his phone towards her.

Anna stopped.

“The dish, the price, even the time can’t tell me whether it’s your order or another attempt to send mine. What am I actually comparing?”

[Open the kitchen screen](../../interactive/pattern_02_value_object.html). Predict what a resend will do, then confirm a fresh order with identical contents.

<details markdown="1">
<summary>Maksym’s hint</summary>

Two photos of one cinema ticket or two tickets for adjacent seats? What will they check at the door?

</details>

“I can replace an amount with an equal amount. But I’ll find a ticket by its number even after the kitchen marks it ready.”

“We call the price a **value object** and the order an **entity**. A price needs an amount and a currency. An order needs a stable identifier.”

**Try a different screen.** Iryna sold two gift vouchers worth 500 UAH each. One guest forwarded their voucher twice. How many vouchers can be redeemed and what is their total value?

<details markdown="1">
<summary>Anna’s check</summary>

```python
vouchers = {"A": 500, "B": 500}
received = ["A", "A", "B"]
codes = set(received)
assert len(codes) == 2
assert sum(vouchers[code] for code in codes) == 1000
```

</details>

[Back to orders and baskets](../07a_dataclass_value_entity.ipynb).

**In short.** A **value object** is a small immutable object that is equal to another one when their contents are equal. In Python the shortest way to write it is `@dataclass(frozen=True)`.

## The naive attempt: a plain class

```python
class Money:
    def __init__(self, units, currency):
        self.units, self.currency = units, currency

a = Money(100, "UAH")
b = Money(100, "UAH")
print(a == b, len({a, b}))
```

```text
False 2
```

By default Python compares objects by identity: are they the same object in memory? For two banknotes of a hundred that is the wrong question. The guest does not care which one they get back.

## Follow the decision

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    A["receipt A<br>100 UAH"] --> Eq{"same units,<br>same currency?"}
    B["receipt B<br>100 UAH"] --> Eq
    Eq -->|yes| Same["equal"]
    Eq -->|no| Diff["not equal"]
    class A,B step
    class Eq decision
    class Same success
    class Diff warning
```

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Money:
    units: int
    currency: str

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        if other.currency != self.currency:
            raise ValueError(f"cannot add {other.currency} to {self.currency}")
        return Money(self.units + other.units, self.currency)

a = Money(100, "UAH")
b = Money(100, "UAH")
print(a == b, a is b, len({a, b, Money(100, "EUR")}))
print(a + Money(25, "UAH"))
```

```text
True False 2
Money(units=125, currency='UAH')
```

The decorator wrote `__init__`, `__eq__`, `__hash__` and a readable `__repr__`. Anna wrote only the rule for addition.

## Now the mistake is visible

```python
a + 20
```

```text
TypeError: unsupported operand type(s) for +: 'Money' and 'int'
```

`return NotImplemented` tells Python: “I cannot do this, ask the other operand.” If nobody can, Python raises `TypeError`. Currencies are protected too:

```python
a + Money(5, "EUR")
```

```text
ValueError: cannot add EUR to UAH
```

## Why it must not change

🤔 **Predict first.** What does `a.units = 1` do?

<details markdown="1">
<summary>Check yourself</summary>

```python
a.units = 1
```

```text
dataclasses.FrozenInstanceError: cannot assign to field 'units'
```

</details>

A set and a dictionary find an object by its hash. If the content could change after the object was stored, the hash would no longer match, and the object would be lost inside its own set. To get another value, create another object:

```python
from dataclasses import replace

print(replace(a, units=90), a)
```

```text
Money(units=90, currency='UAH') Money(units=100, currency='UAH')
```

`frozen=True` protects the fields, not what is inside them. A field with a list can still be changed with `append`, and such an object cannot be hashed. Use a tuple.

## Value or entity?

| | Value object | Entity |
|---|---|---|
| equal when | the contents are equal | the identifier is the same |
| changes | never, you create a new one | over time |
| example | money, date, address, coordinates | order, guest, employee |

You know several value objects already: `str`, `date`, `Decimal`, `Path`.

Keep money in whole units, for example in kopiykas, or in `Decimal`. With `float`, `0.1 + 0.2` is not exactly `0.3`.

## Check your understanding

<details markdown="1">
<summary>Two orders cost 100 hryvnias each. Are they interchangeable?</summary>

No. The prices are equal, the orders are not. An order is an entity, so it needs its own number.

</details>

<details markdown="1">
<summary>What would <code>@dataclass</code> without <code>frozen=True</code> change?</summary>

Objects would still compare by content. But the fields could be reassigned, and the class would not be hashable: `{a, b}` would raise `TypeError`.

</details>

**Change one requirement.** Add multiplication by a whole number of portions. Should `Money * Money` work?

[Factory method: construct an order from text](pattern_01_factory_method.md) · [Python `dataclass` example: a shopping cart with money](../07a_dataclass_value_entity.ipynb) · [All patterns](index.md)
