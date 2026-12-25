---
title: "Function factory and closure in Python: explained with examples"
description: "A function that returns a function: how a Python closure remembers a value, how to configure a discount once, and the late binding mistake in loops."
---

# Function factory — configure a discount

Iryna wants three discounts: 10, 20 and 50 hryvnias. Anna copies a function twice and changes one number. “What will you do when the total must never go below zero?” asks Maksym. Correct it three times.

**In short.** A **function factory** is a function that creates and returns another function. The inner one remembers the values from the call that created it. This memory is called a **closure**.

## The naive attempt: twins

```python
def minus_10(total):
    return total - 10

def minus_20(total):
    return total - 20

print(minus_20(15))
```

```text
-5
```

The café now owes the guest money, and the correction is needed in every copy. Why not one function `discount(total, value)`? Often that is enough. But [a callback](pattern_01_callback.md) is called with *one* argument, the total. Who would supply the second?

## Follow the decision

The outer call fixes the value. The inner function waits for the total.

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    Voucher["voucher(value)"] -->|10| Small["small<br>remembers 10"]
    Voucher -->|20| Large["large<br>remembers 20"]
    Small --> Basket["total from the till"]
    Large --> Basket
    class Voucher warning
    class Small,Large success
    class Basket step
```

```python
def voucher(value):
    def apply(total):
        return max(0, total - value)
    return apply

small, large = voucher(10), voucher(20)
print(small(15), large(15))
```

```text
5 0
```

`return apply` has no parentheses: the factory returns the function, not a result. The rule about zero is written once.

## Where does the value live?

By the time you call `small(15)`, the call `voucher(10)` has ended. Yet 10 is still there. Python keeps it with the inner function:

```python
print(small.__closure__[0].cell_contents, large.__closure__[0].cell_contents)
print(small is large)
```

```text
10 20
False
```

Every call of the factory creates a new function with its own memory.

## The mistake in a loop

🤔 **Predict first.** Anna creates three discounts in a loop. What will this print?

```python
discounts = []
for value in (10, 20, 50):
    discounts.append(lambda total: total - value)

print([d(100) for d in discounts])
```

<details markdown="1">
<summary>Check yourself</summary>

```text
[50, 50, 50]
```

A closure remembers the *variable*, not a copy of its value. All three functions look at the same `value`, and after the loop it is 50. The factory solves this, because each call has its own variable:

```python
discounts = [voucher(value) for value in (10, 20, 50)]
print([d(100) for d in discounts])
```

```text
[90, 80, 50]
```

</details>

## Changing the remembered value

To assign to the outer variable, the inner function must say `nonlocal`:

```python
def voucher_with_limit(value, uses):
    def apply(total):
        nonlocal uses
        if uses == 0:
            return total
        uses -= 1
        return max(0, total - value)
    return apply

gift = voucher_with_limit(30, uses=1)
print(gift(100), gift(100))
```

```text
70 100
```

## Factory, `partial` or class?

| You need | Use |
|---|---|
| fix an argument of an existing function | `functools.partial` |
| a small rule with one or two settings | a function factory |
| several operations on the same data | a class, or [a callable object](pattern_04_callable_object.md) |

You have probably met factories already: a [decorator](pattern_03_decorator.md) with parameters is one.

## Check your understanding

<details markdown="1">
<summary>What does <code>voucher(10)(15)</code> return?</summary>

5. The first call creates the function, the second one calls it.

</details>

<details markdown="1">
<summary>Two tills use the same <code>gift</code>. What could go wrong?</summary>

They share one counter. If each till should have its own, call the factory once for each.

</details>

**Change one requirement.** Add an expiry date. Which values are known when the voucher is issued, and which arrive at checkout?

[Decorator: record a successful quote](pattern_03_decorator.md) · [Namespaces and scope](../../03_functions/03_namespaces_legb.ipynb) · [All patterns](index.md)
