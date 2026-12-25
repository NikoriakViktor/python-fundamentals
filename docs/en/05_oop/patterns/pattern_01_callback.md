---
title: "Callback function in Python: pass behavior as an argument"
description: "What a callback is in Python: pass a function to another function, let the caller choose the rule and keep the loop in one place."
---

# Callback — who decides what counts?

The cashier counts paid orders. The kitchen counts packed orders. Should Anna copy the loop?

## Follow the decision

Let the caller supply a predicate. The loop owns traversal and calls the predicate once per row. The predicate decides whether the row qualifies.

```mermaid
flowchart TD
Caller -->|supplies rule| Counter
Counter -->|one row| Predicate
Predicate -->|boolean| Counter
```

## Run the example

```python
def count(rows, accepts):
    return sum(1 for row in rows if accepts(row))

rows = ["paid", "packed", "paid"]
assert count(rows, lambda status: status == "paid") == 2
```

## Change one requirement

Replace the predicate with a function that records each visit. How many calls happen for an empty list?

[Function factory — configure a discount](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/pattern_02_factory/) · [All patterns](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/)
