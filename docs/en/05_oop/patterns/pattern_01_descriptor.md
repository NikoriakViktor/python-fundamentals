---
title: "Python descriptor: __get__, __set__ and __set_name__ explained"
description: "How a Python descriptor works: one validation rule for several fields, __get__, __set__ and __set_name__, and the mistake that shares a value."
---

# Descriptor — one rule for several tariff fields

## Why did the day rate change at night?

“I’ll set the night rate to eighteen,” Anna said. “Daytime will stay at twelve.”

Iryna saw 18 on both cards in the Smachno test app.

“I didn’t touch the day tariff. I even checked `day is night` and got `False`. How did one edit reach both?”

**Reproduce the problem.** [Open the two tariffs](../../interactive/pattern_01_descriptor.html), select shared storage and save the night rate. Compare trips of 2 km and then 10 km. Why does the short trip hide the mistake?

<details markdown="1">
<summary>Maksym’s hint</summary>

One cloakroom attendant took two coats and remembered only the last number. Where should each number go to keep the first one safe?

</details>

“One rule, but the number belongs on each tariff’s own card. I wrote to `self` in `__set__`. I needed `obj`.”

“Here `self` is the **descriptor**, and `obj` is the tariff instance you’re editing.”

**A new case.** Switch to separate storage and try saving zero. Which previous rate should survive? Check both tariffs against the diagram below.

**In short.** A **descriptor** is an object with a `__get__` or `__set__` method, stored as a *class* attribute. When you read or assign that attribute on an instance, Python calls those methods. One class with a rule can then guard many fields.

## The naive attempt: a property for each field

```python
class Tariff:
    def __init__(self, start, rate):
        self.start, self.rate = start, rate

    @property
    def start(self):
        return self._start

    @start.setter
    def start(self, value):
        if value <= 0:
            raise ValueError("start must be positive")
        self._start = value

    @property
    def rate(self):
        return self._rate

    @rate.setter
    def rate(self, value):
        if value <= 0:
            raise ValueError("start must be positive")
        self._rate = value

Tariff(30, -8)
```

```text
ValueError: start must be positive
```

The start is fine, the rate is wrong. Anna copied the setter and forgot to change the message. With a property for every field, such mistakes are a matter of time. What differs between the two setters? Only the name.

## Follow the decision

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    Assign["t.rate = 8"] --> Class{"does the class have<br>a descriptor rate?"}
    Class -->|yes| Set["Positive.__set__(t, 8)"]
    Set --> Check{"8 > 0?"}
    Check -->|yes| Store["t._rate = 8"]
    Check -->|no| Error["ValueError"]
    class Assign step
    class Class,Check decision
    class Set warning
    class Store success
    class Error error
```

```python
class Positive:
    def __set_name__(self, owner, name):
        self.name = name
        self.key = "_" + name

    def __get__(self, obj, owner=None):
        return self if obj is None else getattr(obj, self.key)

    def __set__(self, obj, value):
        if value <= 0:
            raise ValueError(f"{self.name} must be positive, got {value}")
        setattr(obj, self.key, value)

class Tariff:
    start = Positive()
    rate = Positive()

    def __init__(self, start, rate):
        self.start, self.rate = start, rate

    def cost(self, km):
        return self.start + self.rate * km

t = Tariff(30, 8)
print(t.cost(3), vars(t))
Tariff(30, -8)
```

```text
54 {'_start': 30, '_rate': 8}
ValueError: rate must be positive, got -8
```

The check is written once, and the message names the right field.

## Who calls these methods?

| You write | Python calls |
|---|---|
| the body of `class Tariff` ends | `Positive.__set_name__(descriptor, Tariff, "rate")` |
| `t.rate = 8` | `Positive.__set__(descriptor, t, 8)` |
| `t.rate` | `Positive.__get__(descriptor, t, Tariff)` |
| `Tariff.rate` | `Positive.__get__(descriptor, None, Tariff)` |

In the last case there is no instance. Returning `self` is a common convention.

## The mistake that shares a value

🤔 **Predict first.** What if the descriptor keeps the value in itself?

```python
class Shared:
    def __get__(self, obj, owner=None):
        return self.value

    def __set__(self, obj, value):
        self.value = value

class Tariff2:
    rate = Shared()

day, night = Tariff2(), Tariff2()
day.rate = 8
night.rate = 12
print(day.rate, night.rate)
```

<details markdown="1">
<summary>Check yourself</summary>

```text
12 12
```

The descriptor belongs to the class, and there is one for all tariffs. The night rate overwrote the day rate. That is why `Positive` stores the value in `obj`, the particular tariff.

</details>

A second mistake is to create the descriptor in `__init__`: `self.rate = Positive()`. Python looks for descriptors only in the class, so this one would be an ordinary value.

## Property or descriptor?

| Situation | Use |
|---|---|
| one field with a rule | `@property` |
| the same rule for several fields or classes | a descriptor |
| a class with many typed fields | a library such as Pydantic |

`property` is itself a descriptor, and so are `classmethod` and ordinary functions: that is how a method receives `self`. Fields of Django models rely on the same mechanism.

## Check your understanding

<details markdown="1">
<summary>Does the descriptor also protect values assigned in <code>__init__</code>?</summary>

Yes. `self.rate = rate` is an ordinary assignment, so it goes through `__set__`.

</details>

<details markdown="1">
<summary>Why does the value live under <code>_rate</code> and not <code>rate</code>?</summary>

`getattr(obj, "rate")` would find the descriptor again and call `__get__` without end.

</details>

**Change one requirement.** Pickup has a starting fee of zero. Will you change `Positive` or give it a setting, `AtLeast(0)`?

[Container: browse a menu twice](pattern_05_container.md) · [Descriptors in detail](../07a_descriptors.ipynb) · [All patterns](index.md)
