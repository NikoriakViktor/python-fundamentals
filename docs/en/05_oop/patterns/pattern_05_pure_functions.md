---
title: "Pure functions in Python: no side effects, with examples"
description: "Pure functions in Python: the same input gives the same output and nothing outside changes. Mutable arguments, tuples, and where side effects belong."
---

# Pure functions and immutable orders

A guest asks how much the order would cost with a cake. The cashier previews it, and the guest says no. A minute later the kitchen brings the cake. “Who ordered it?” asks Iryna.

**In short.** A **pure function** returns a result that depends only on its arguments and changes nothing outside. You can call it as many times as you like.

## The naive attempt: a preview that orders

```python
def preview(order, item):
    order.append(item)
    return order

order = ["tea"]
preview(order, "cake")
print(order)
```

```text
['tea', 'cake']
```

`preview` changed the list that the kitchen reads. The name promised a question, and the code gave an order.

## Follow the decision

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

        Original["original order"] --> Preview["add()"]
        Item["cake"] --> Preview
        Preview --> New["new order"]
        Original --> Kitchen["kitchen"]
        class Original,Item step
        class Preview decision
        class New,Kitchen success
```

```python
def add(order, item):
    return order + (item,)

original = ("tea",)
with_cake = add(original, "cake")
print(original, with_cake)
print(add(original, "cake") == add(original, "cake"))
```

```text
('tea',) ('tea', 'cake')
True
```

Two versions exist side by side. The kitchen keeps the first one, and the cashier shows the second. A tuple also stops an accidental `append`.

🤔 **Predict first.** Now each item is a dictionary with a price. Does the outer tuple protect the price?

```python
menu_item = {"name": "tea", "price": 45}
order = (menu_item,)
copy = add(order, {"name": "cake", "price": 70})
copy[0]["price"] = 0
print(order[0]["price"])
```

```text
0
```

<details markdown="1">
<summary>Check yourself</summary>

No. The tuple protects only the list of references. Both orders point to the same dictionary. Use a frozen dataclass for the item, as in [Value object](pattern_02_value_object.md).

</details>

## Keep the effects at the edge

A program without effects is useless: somebody has to print the receipt and save it. Keep the calculation pure, and do the effects around it.

```python
def total(prices, percent_off):
    return sum(prices) * (100 - percent_off) // 100

def print_receipt(prices, percent_off):
    print("Total:", total(prices, percent_off))

print_receipt([45, 70], 10)
```

```text
Total: 103
```

The test of `total` needs no printer, no file and no clock.

| Not pure | Why |
|---|---|
| reads `datetime.now()` inside | the answer depends on when you call it |
| changes a list from its arguments | the caller sees the change |
| writes to a file or prints | something outside changes |

## When purity is not worth it

- **Millions of small changes to one large list.** Copying each time is slow. Change a local list inside the function and return it: from outside the function is still pure.
- **The whole job is an effect**, such as sending a message.

## Check your understanding

<details markdown="1">
<summary>Why is a pure function easy to cache?</summary>

The same arguments always give the same result, so `functools.cache` may return the saved one. With a hidden clock inside, the saved answer would become wrong.

</details>

<details markdown="1">
<summary>The night tariff depends on the hour. How do you keep the function pure?</summary>

Pass the hour as an argument. The code at the edge reads the clock, and a test passes any hour it needs.

</details>

**Change one requirement.** Remove an item from an order without changing the original. What should happen if the item is not there?

[Value object: compare money by meaning](pattern_02_value_object.md) · [Functions instead of classes](https://nikoriak.dev/python-architecture-patterns/en/foundations/functions_instead_of_classes/) · [All patterns](index.md)
