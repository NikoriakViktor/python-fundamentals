---
title: "Pipeline pattern in Python: a list of functions, step by step"
description: "The pipeline pattern in Python: apply a list of functions one after another, see why the order of steps matters, and reuse steps in tests."
---

# Pipeline — why step order matters

Two tills print 210 and 207 for the same order. Both take 10% off, and both add 30 for delivery. “Which amount was discounted?” asks Maksym.

**In short.** A **pipeline** is a list of steps, where each step receives the result of the one before. The order becomes data that you can read, test and change.

## The naive attempt: the order hides in a formula

```python
def till_a(basket):
    return basket * 90 // 100 + 30

def till_b(basket):
    return (basket + 30) * 90 // 100

print(till_a(200), till_b(200))
```

```text
210 207
```

The two formulas differ by a pair of brackets. Nobody notices it in a review.

## Follow the decision

```mermaid
flowchart LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

        Basket["200"] --> Discount["discount"]
        Discount -->|180| Fee["fee"]
        Fee -->|210| Receipt["receipt"]
        class Basket step
        class Discount,Fee decision
        class Receipt success
```

```python
def apply(amount, steps):
    for step in steps:
        amount = step(amount)
    return amount

def discount(amount):
    return amount * 90 // 100

def fee(amount):
    return amount + 30

print(apply(200, [discount, fee]))
print(apply(200, [fee, discount]))
```

```text
210
207
```

Now the difference between the tills is visible in one line, and Iryna can choose: the courier must receive the full 30, so the discount goes first.

## Watch every step

A list of steps is easy to trace. Nothing inside the steps changes:

```python
def trace(amount, steps):
    print("start", amount)
    for step in steps:
        amount = step(amount)
        print(step.__name__, amount)
    return amount

trace(200, [discount, fee])
```

```text
start 200
discount 180
fee 210
```

🤔 **Predict first.** What does `apply(200, [])` return?

```python
print(apply(200, []))
```

```text
200
```

<details markdown="1">
<summary>Check yourself</summary>

200. With no steps the amount goes straight through. This is useful for a till without any rules, and no `if` is needed.

</details>

## Pipelines you already use

`sum(x for x in rows if x > 0)` is a pipeline of a source, a filter and a total. In pandas you chain methods, and in a shell you write `cat log | grep error | wc -l`. [Generators](../../03_functions/07_iterators_generators.ipynb) let the steps work on one item at a time.

## When a pipeline does not fit

- **A step needs an earlier value.** “Free delivery if the *original* basket is over 500” cannot be answered after the discount. Pass an order object along the steps instead of one number.
- **There are two fixed steps.** One clear function is shorter.

## Check your understanding

<details markdown="1">
<summary>Why must every step accept and return the same kind of value?</summary>

The next step does not know what came before it. If one step returned a text, the next one would fail on `*` or `+`, or give a wrong result.

</details>

<details markdown="1">
<summary>When does the order of two steps not matter?</summary>

When both orders give the same result for every input, such as adding 30 and adding 5. Multiplying and adding do not commute.

</details>

**Change one requirement.** Add a rule that rounds the total down to tens. Where does it belong, and what changes if it goes first?

[Pure functions and immutable orders](pattern_05_pure_functions.md) · [Chain of Responsibility](https://nikoriak.dev/python-architecture-patterns/en/behavioral/chain_of_responsibility/) · [All patterns](index.md)
