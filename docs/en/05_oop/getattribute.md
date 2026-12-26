---
title: "How Python looks up an attribute: __getattribute__, __getattr__"
description: "For obj.attr Python checks in turn: a data descriptor in the class, the dictionary obj.__dict__, an ordinary attribute or a method of the class by the MRO."
---

# How Python looks up an attribute: `__getattribute__`, `__getattr__`

**In short.** For `obj.attr` Python checks in turn: a data descriptor in the class, the dictionary `obj.__dict__`, an ordinary attribute or a method of the class by the MRO. If nothing was found, it calls `__getattr__`, and without it gives `AttributeError`.

Anna sees `total: 1` in `vars(order)`, but `order.total` returns 90. She is about to edit the dictionary. Maksym stops her: “First find out **where** Python looked.”

Behind every dot there is a fixed search. Once you know its order, properties, methods, class constants and `__getattr__` stop being separate rules.

## The order of the search

For `obj.attr` Python calls `__getattribute__`. The standard version goes through these steps and stops at the first success:

```mermaid
flowchart TD
    A["obj.attr"] --> B{"data descriptor<br>in the class?"}
    B -- yes --> B1["call __get__"]
    B -- no --> C{"in the instance<br>dictionary?"}
    C -- yes --> C1["return the value"]
    C -- no --> D{"non-data<br>descriptor?"}
    D -- yes --> D1["call __get__"]
    D -- no --> E{"in the class<br>or its parents?"}
    E -- yes --> E1["return the value"]
    E -- no --> F["AttributeError,<br>then __getattr__"]
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    class A step;
    class B,C,D,E decision;
    class B1,C1,D1,E1 success;
    class F error;
```

Two terms are needed to read it:

- A **descriptor** is an object stored in a class that has a `__get__` method.
- A **data descriptor** also has `__set__` or `__delete__`. `property` is one, even if you wrote no setter. An ordinary function is a non-data descriptor, and that is how `obj.method` gets its `self`.

“In the class” always means the class and its parents, in the order of `type(obj).__mro__`.

## Predict the winner

🤔 **Predict first:** the instance dictionary contains both `total` and `currency`. Which of them wins over the class?

```python
class Order:
    currency = "UAH"

    @property
    def total(self):
        return 90

    def __getattr__(self, name):
        if name == "label":
            return f"{self.total} {self.currency}"
        raise AttributeError(name)


order = Order()
vars(order).update(total=1, currency="EUR")

print(vars(order))
print("total:   ", order.total)
print("currency:", order.currency, "| class still has", Order.currency)
print("label:   ", order.label)
```

```text
{'total': 1, 'currency': 'EUR'}
total:    90
currency: EUR | class still has UAH
label:    90 EUR
```

- `total` is a property, a data descriptor. It beats the instance dictionary, so the stored `1` is unreachable through the dot.
- `currency` is an ordinary class value. The instance dictionary comes earlier and hides it.
- `label` exists nowhere. The search ended with `AttributeError`, and Python gave `__getattr__` a last chance.

That is the answer to Anna’s puzzle. Editing the dictionary would have changed nothing.

## A method can be hidden, a property cannot

🤔 **Predict first:** a method is found in the class too. What happens if the instance gets a value with the same name?

```python
class Courier:
    def describe(self):
        return "a courier"

    @property
    def zone(self):
        return "centre"


taras = Courier()
print(taras.describe())

taras.describe = lambda: "on holiday"
print(taras.describe())

try:
    taras.zone = "suburbs"
except AttributeError as error:
    print("AttributeError:", error)
```

```text
a courier
on holiday
AttributeError: property 'zone' of 'Courier' object has no setter
```

A function has no `__set__`, so the instance dictionary comes first and the new value wins, for this one courier. Tests use the trick to replace a method. The property controls writing as well as reading, and it refused.

## `__getattr__` and `__getattribute__`

The names differ by a few letters, the jobs differ a lot.

| | `__getattr__` | `__getattribute__` |
| --- | --- | --- |
| Called | only after the usual search failed | for **every** `obj.attr` |
| Typical use | names calculated on demand, wrappers | almost never: tracing, special proxies |
| Danger | hides a typo if it does not raise `AttributeError` | endless recursion |

Here is the recursion. Reading `self.name` inside `__getattribute__` starts the same search again:

```python
class Broken:
    def __init__(self):
        self.name = "till"

    def __getattribute__(self, attr):
        return self.name


class Traced:
    def __init__(self):
        self.name = "till"

    def __getattribute__(self, attr):
        print("looking for", attr)
        return super().__getattribute__(attr)


try:
    Broken().name
except RecursionError as error:
    print("RecursionError")

print(Traced().name)
```

```text
RecursionError
looking for name
till
```

`super().__getattribute__(attr)` hands the request to the standard search. If you only need to react to missing names, choose `__getattr__`.

There is one more catch: an `AttributeError` raised **inside a property** also triggers `__getattr__`, and the real mistake is replaced by a message about something else. If a property seems not to exist, call its code directly and look at the original error.

## Where to look when the value is a surprise

```python
name = "total"
print("in the instance:", name in vars(order))
print("in the class:   ", [c.__name__ for c in type(order).__mro__ if name in vars(c)])
print("data descriptor:", hasattr(type(vars(Order)[name]), "__set__"))
```

```text
in the instance: True
in the class:    ['Order']
data descriptor: True
```

Three questions, in the order of the search. `vars` shows what is really stored, without starting the search itself.

Special methods are an exception. For `len(obj)` or `obj + other` Python looks only in the **class**, so adding `__len__` to an instance has no effect.

## 🧭 Check your understanding

<details markdown="1">
<summary>Why did <code>order.total</code> ignore the value in the instance dictionary?</summary>

A property is a data descriptor in the class, and data descriptors are checked before the instance dictionary.
</details>

<details markdown="1">
<summary>You write <code>order.currency = "USD"</code>. Does it change the other orders?</summary>

No. The assignment creates an entry in this instance’s dictionary. The class value stays the same, and other orders still see it.
</details>

<details markdown="1">
<summary>Why must <code>__getattr__</code> raise AttributeError for unknown names?</summary>

`hasattr` and `getattr` with a default rely on it. Without it every misspelled name would seem to exist and return `None`.
</details>

## Python documentation

- [Descriptor guide](https://docs.python.org/3/howto/descriptor.html): the search order with a version in pure Python
- [Customizing attribute access](https://docs.python.org/3/reference/datamodel.html#customizing-attribute-access): the exact rules for `__getattr__` and `__getattribute__`

[Inspect descriptor storage](patterns/cars_uml_descriptors.md)
