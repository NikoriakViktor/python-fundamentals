---
title: "Callback function in Python: explained with examples"
description: "What a callback function is in Python: pass a function without parentheses, let another function call it later. Examples with sorted, success and error."
---

# Callback — who decides what counts?

The cashier counts paid orders. The kitchen counts packed orders. Anna has written the first loop and is about to copy it. “What will differ in the copy?” asks Maksym. One comparison.

**In short.** A **callback** is a function that you pass to another function, so that it can call yours at the right moment. You pass the function itself, without parentheses: `count(rows, is_paid)`, not `count(rows, is_paid())`.

## The naive attempt: a mode

```python
def count_orders(rows, mode):
    total = 0
    for row in rows:
        if mode == "paid" and row == "paid":
            total += 1
        elif mode == "packed" and row == "packed":
            total += 1
    return total

print(count_orders(["paid", "packed", "paid"], "paid"))
```

```text
2
```

It works. Tomorrow the courier wants to count orders on the way, and the loop gets another `elif`. Every new question changes a function that already worked. What in it is about *counting*, and what is about *choosing*?

## Follow the decision

Let the caller supply the rule. The loop owns traversal and calls the rule once per row. The rule decides whether the row qualifies.

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    Caller["caller"] -->|supplies the rule| Counter["count"]
    Counter -->|one row| Rule["accepts(row)"]
    Rule -->|True or False| Counter
    class Caller decision
    class Counter step
    class Rule warning
```

```python
def count(rows, accepts):
    return sum(1 for row in rows if accepts(row))

def is_paid(status):
    return status == "paid"

rows = ["paid", "packed", "paid"]
print(count(rows, is_paid))
print(count(rows, lambda status: status == "packed"))
```

```text
2
1
```

`count` knows **when** to ask. The callback knows **what** to answer. A new question needs a new small function, and `count` stays as it is.

## With or without parentheses

🤔 **Predict first.** What happens if Anna writes `count(rows, print("checking"))`?

<details markdown="1">
<summary>Check yourself</summary>

```python
count(rows, print("checking"))
```

```text
checking
TypeError: 'NoneType' object is not callable
```

`print("checking")` runs at once and returns `None`. Then `count` tries to call that `None`.

</details>

| You write | What is passed |
|---|---|
| `is_paid` | the function, to be called later |
| `is_paid("paid")` | the result `True`, already calculated |

To fix an argument in advance, wrap the call: `lambda status: matches(status, "paid")`, or use `functools.partial`.

## Two callbacks: success and error

A function may finish in more than one way. Let the caller supply a reaction for each:

```python
def charge(amount, on_success, on_error):
    if amount <= 0:
        on_error(f"wrong amount: {amount}")
        return
    on_success(amount)

def show_receipt(amount):
    print(f"Receipt: {amount} UAH")

def warn(message):
    print("Call Iryna,", message)

charge(125, on_success=show_receipt, on_error=warn)
charge(0, on_success=show_receipt, on_error=warn)
```

```text
Receipt: 125 UAH
Call Iryna, wrong amount: 0
```

In a test you can pass `results.append` as `on_success` and look at the list. No screen, no printer.

## Callbacks you already use

`sorted` calls the function from `key` once for each element:

```python
words = ["banana", "fig", "apple", "date"]
print(sorted(words, key=len))
print(sorted(words, key=lambda word: word[-1]))
```

```text
['fig', 'date', 'apple', 'banana']
['banana', 'apple', 'date', 'fig']
```

The same idea is behind a button in Tkinter (`command=on_click`), `df["price"].apply(...)` in pandas and routes in web frameworks. The library was written before your code. It cannot know your reaction, so it leaves a place for it.

## When a callback is a bad choice

- **There is only one rule.** Write the condition in the loop.
- **The callback needs data that `count` never passes.** Then the contract is wrong, not the callback.
- **Callbacks call callbacks.** When the order is hard to follow, return a value and let the caller decide the next step.

## Check your understanding

<details markdown="1">
<summary>How many times is the callback called for an empty list?</summary>

Never. The loop has no rows to ask about, and `count` returns 0.

</details>

<details markdown="1">
<summary>Is a callback always asynchronous?</summary>

No. `sorted` calls `key` immediately, before it returns. A button calls its callback later. What they share is that someone else makes the call.

</details>

**Change one requirement.** Replace the rule with a function that also records each visit in a list. Compare the length of the list with the result of `count`.

[Function factory: configure a discount](pattern_02_factory.md) · [Functions as objects](../../03_functions/04_first_class_functions.ipynb) · [All patterns](index.md)
