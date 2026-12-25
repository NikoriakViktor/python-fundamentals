---
title: "Custom container in Python: __len__, __iter__, __contains__"
description: "Write a container class in Python: __iter__, __len__, __contains__ and __getitem__, with an example that shows why storing an iterator fails."
---

# Container — browse a menu twice

The kitchen reads the menu, and then the cashier reads it. The cashier sees an empty menu. “Did the kitchen eat it?” laughs Iryna.

**In short.** A **container** is an object that holds items and answers simple questions: what is inside, how many, and is this one here. In Python these questions are special methods, so `for`, `len()` and `in` work with your class.

## The naive attempt: store an iterator

```python
class Menu:
    def __init__(self, items):
        self.items = iter(items)

    def __iter__(self):
        return self.items

menu = Menu(["tea", "cake"])
print("kitchen:", list(menu))
print("cashier:", list(menu))
```

```text
kitchen: ['tea', 'cake']
cashier: []
```

An iterator remembers its position and goes in one direction. The kitchen walked it to the end.

## Follow the decision

The menu stores its items and gives a fresh iterator for each reading.

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

        Menu["Menu: tuple of items"] -->|"iter()"| First["kitchen's iterator"]
        Menu -->|"iter()"| Second["cashier's iterator"]
        Menu -->|"len(), in"| Answers["answers"]
        class Menu warning
        class First,Second decision
        class Answers success
```

```python
class Menu:
    def __init__(self, items):
        self.items = tuple(items)

    def __iter__(self):
        return iter(self.items)

    def __len__(self):
        return len(self.items)

    def __contains__(self, name):
        return name.lower() in self.items

menu = Menu(["tea", "cake"])
print(list(menu), list(menu))
print(len(menu), "Tea" in menu)
```

```text
['tea', 'cake'] ['tea', 'cake']
2 True
```

`__contains__` knows a rule of the café: a guest may write “Tea” with a capital letter. A plain list does not know it.

🤔 **Predict first.** You delete `__contains__` from the class. Does `"tea" in menu` still work?

```python
class Plain:
    def __init__(self, items):
        self.items = tuple(items)

    def __iter__(self):
        return iter(self.items)

plain = Plain(["tea", "cake"])
print("tea" in plain, "Tea" in plain)
```

```text
True False
```

<details markdown="1">
<summary>Check yourself</summary>

Yes. Without `__contains__` Python goes through `__iter__` and compares the items one by one. The café’s own rule is gone, so “Tea” is not found.

</details>

## Which method answers which question

| You write | Python calls |
|---|---|
| `for item in menu` | `__iter__` |
| `len(menu)` | `__len__` |
| `"tea" in menu` | `__contains__`, or `__iter__` if it is missing |
| `menu[0]` | `__getitem__` |
| `if menu:` | `__bool__`, or `__len__` if it is missing |

The last row surprises people: an empty menu with `__len__` is false.

## When you do not need your own container

- **A list or a dictionary already answers your questions.** Use it.
- **You need a full list with one change.** Look at `collections.abc.Sequence`: write `__getitem__` and `__len__`, and it adds the rest.

## Check your understanding

<details markdown="1">
<summary>Why <code>tuple(items)</code> and not just <code>items</code>?</summary>

The menu gets its own copy. If the caller later changes the list, the menu stays the same. It also works when the caller passes a generator.

</details>

<details markdown="1">
<summary>What does <code>print(menu)</code> show?</summary>

Something like `<Menu object at 0x…>`. Printing is a separate question, and `__repr__` answers it.

</details>

**Change one requirement.** Iryna wants `menu["tea"]` to return the price. What would you store inside?

[Iterator: preview a shift log](pattern_01_iterator.md) · [Property and dunder methods](../07_property_dunder.ipynb) · [All patterns](index.md)
