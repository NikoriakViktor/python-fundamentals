---
title: "How Python finds a method: self, bound methods and __func__"
description: "How Python finds a method on an instance: attribute lookup from the object to the class, bound methods, self, and what happens with class attributes."
---

# How an instance finds a method

Two tills, `front` and `kitchen`, belong to one class. Anna writes `front.close()`. “Where is `close` stored,” asks Maksym, “and how does it know which till to close?”

**In short.** Methods live in the class, and data lives in the instance. When you write `front.close`, Python finds the function in the class and ties it to `front`. This pair is called a **bound method**, and `front` becomes `self`.

## The naive guess: every object has its own copy

```python
class Shift:
    def __init__(self, name):
        self.name = name

    def close(self):
        self.closed = True

front, kitchen = Shift("front"), Shift("kitchen")
print(vars(front))
print("close" in vars(front), "close" in vars(Shift))
```

```text
{'name': 'front'}
False True
```

There is no `close` in the object. A thousand shifts share one function.

## Follow the decision

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

        Ask["front.close"] --> Own{"in vars(front)?"}
        Own -->|no| Class{"in vars(Shift)?"}
        Class -->|yes| Bind["bind: self = front"]
        Bind --> Call["close(front)"]
        Class -->|"no, not in parents either"| Error["AttributeError"]
        class Ask step
        class Own,Class decision
        class Bind warning
        class Call success
        class Error error
```

```python
print(front.close.__func__ is kitchen.close.__func__)
print(front.close.__self__ is front)
front.close()
print(vars(front))
print(vars(kitchen))
```

```text
True
True
{'name': 'front', 'closed': True}
{'name': 'kitchen'}
```

One function, two receivers. The call wrote `closed` into `front`, and `kitchen` did not change.

🤔 **Predict first.** What does `Shift.close(kitchen)` do, and is it different from `kitchen.close()`?

```python
Shift.close(kitchen)
print(vars(kitchen))
```

```text
{'name': 'kitchen', 'closed': True}
```

<details markdown="1">
<summary>Check yourself</summary>

It does the same. Through the class you get the plain function, so you pass `self` yourself. The dot after an instance does it for you.

</details>

## The trap: data in the class

The same search explains a well-known surprise. A list written in the class is one list for everybody:

```python
class Till:
    receipts = []

    def add(self, amount):
        self.receipts.append(amount)

a, b = Till(), Till()
a.add(100)
print(b.receipts, vars(a))
```

```text
[100] {}
```

`self.receipts` was not found in the object, so Python took it from the class. Create the list in `__init__`, and each till gets its own.

🤔 **Predict first.** And what if a method writes `self.count = self.count + 1`, where `count = 0` is in the class?

```python
class Counter:
    count = 0

    def add(self):
        self.count = self.count + 1

x, y = Counter(), Counter()
x.add()
print(x.count, y.count, Counter.count)
```

```text
1 0 0
```

<details markdown="1">
<summary>Check yourself</summary>

Only `x` changes. Reading finds the zero in the class, and assignment always writes into the object. `append` was different because it changed the shared list and assigned nothing.

</details>

## Check your understanding

<details markdown="1">
<summary>Why would a <code>@staticmethod</code> be awkward for <code>close</code>?</summary>

It receives no `self`, so it would not know which shift to close. A static method fits code that needs neither the object nor the class.

</details>

<details markdown="1">
<summary>You add a method to the class after creating <code>front</code>. Will <code>front</code> have it?</summary>

Yes. The search happens at every access, and the class already has the new method by then.

</details>

**Change one requirement.** Give `Shift` a parent class with a method `report`. At which step of the diagram is it found?

[Factory method: construct an order from text](pattern_01_factory_method.md) · [How Python looks up an attribute](../getattribute.md) · [All patterns](index.md)
