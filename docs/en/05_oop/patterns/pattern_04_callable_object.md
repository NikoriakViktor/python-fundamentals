---
title: "Callable objects in Python: the __call__ method explained"
description: "Callable objects in Python: use __call__ to make a pricing rule that remembers its settings, and compare it with a closure and functools.partial."
---

# Callable object — a configurable surge fee

On a rainy evening Iryna raises the delivery fee. How much depends on the day, and the checkout must not care. “Can a rule remember a number and still be called like a function?” asks Anna.

**In short.** A **callable object** is an instance of a class with a `__call__` method. You use it with brackets, like a function, and it keeps its settings in attributes.

## The naive attempt: a global setting

```python
factor = 2

def surge(amount):
    return amount * factor

print(surge(40))
factor = 3
print(surge(40))
```

```text
80
120
```

The same call gave two answers. If two cities need two factors at once, one global name is not enough.

## Follow the decision

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

        Checkout["checkout"] -->|"rule(40)"| Call["Surge.__call__"]
        Factor["self.factor"] --> Call
        Call --> Price["price"]
        class Checkout,Factor step
        class Call warning
        class Price success
```

```python
class Surge:
    def __init__(self, factor):
        self.factor = factor

    def __call__(self, amount):
        return amount * self.factor

    def __repr__(self):
        return f"Surge({self.factor})"

def checkout(amount, rule):
    return rule(amount)

rain, night = Surge(2), Surge(3)
print(checkout(40, rain), checkout(40, night), checkout(40, abs))
print(rain, callable(rain))
```

```text
80 120 40
Surge(2) True
```

`checkout` does not know whether it got a class instance or the built-in `abs`. Both answer to brackets.

🤔 **Predict first.** What does `rain.factor = 5` change: `rain`, `night` or both?

```python
rain.factor = 5
print(rain(40), night(40))
```

```text
200 120
```

<details markdown="1">
<summary>Check yourself</summary>

Only `rain`. Each instance has its own `factor`. That is exactly what the global version could not do.

</details>

## The same with a closure

A function inside a function also remembers a value:

```python
from functools import partial

def make_surge(factor):
    def rule(amount):
        return amount * factor
    return rule

def surge(amount, factor):
    return amount * factor

print(make_surge(2)(40), partial(surge, factor=2)(40))
```

```text
80 80
```

| Form | Good when |
|---|---|
| closure | one setting and one action |
| `functools.partial` | the function already exists |
| class with `__call__` | you want to read or change the setting, print it, or add more methods |

## When you do not need it

- **The rule has no settings.** A plain function is enough.
- **The object does several things.** Give the methods names: `tariff.quote(40)` says more than `tariff(40)`.

## Check your understanding

<details markdown="1">
<summary>Where does Python look for <code>__call__</code>: on the instance or on its class?</summary>

On the class. A `__call__` stored in the instance itself does not make the object callable.

</details>

<details markdown="1">
<summary>Which version makes it easier to show the current factor on the screen?</summary>

The class: `rain.factor`, or simply `print(rain)`. In the closure the value is hidden inside the function.

</details>

**Change one requirement.** Count how many times the rule was used today. Where will the counter live?

[Function factory: configure a discount](pattern_02_factory.md) · [Function objects](../../03_functions/04_function_objects.ipynb) · [The Command pattern](https://nikoriak.dev/python-architecture-patterns/en/behavioral/command/) · [All patterns](index.md)
