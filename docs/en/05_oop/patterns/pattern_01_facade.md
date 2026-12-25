---
title: "Facade pattern in Python: one simple method over several steps"
description: "The facade pattern in Python with an example: hide quoting, stock and formatting behind one method, keep the parts testable, avoid the god object."
---

# Facade — one request to the dispatcher

To take a delivery order, the till has to check the stock, calculate the price and format the receipt, in this order. The mobile app has to do the same. “Should the till have to remember the sequence?” asks Maksym.

**In short.** A **facade** is a class or function with a few simple operations in front of several parts. The caller says what it wants. The facade knows which parts to ask and in what order.

## The naive attempt: every caller does it all

```python
stock = {"tea": 1}

def quote(km):
    return 40 + 8 * km

def reserve(stock, item):
    if stock.get(item, 0) == 0:
        raise ValueError(f"{item} is out of stock")
    stock[item] -= 1

# the till
reserve(stock, "tea")
print(f"tea: {quote(3)} UAH")

# the app, written a month later
print(f"tea: {quote(3)} UAH")
print(stock)
```

```text
tea: 64 UAH
tea: 64 UAH
{'tea': 0}
```

There was one portion of tea, and two were sold. The app forgot one step, and no error appeared. The sequence lives in the memory of everyone who calls it.

## Follow the decision

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    Till["till"] --> Dispatcher["Dispatcher.order()"]
    App["app"] --> Dispatcher
    Dispatcher -->|1| Reserve["reserve"]
    Dispatcher -->|2| Quote["quote"]
    Dispatcher -->|3| Display["display"]
    class Till,App decision
    class Dispatcher warning
    class Reserve,Quote,Display step
```

```python
class Dispatcher:
    def __init__(self, stock, quote, display):
        self.stock, self.quote, self.display = stock, quote, display

    def order(self, item, km):
        reserve(self.stock, item)
        return self.display(item, self.quote(km))

desk = Dispatcher({"tea": 1}, quote, lambda item, price: f"{item}: {price} UAH")
print(desk.order("tea", 3))
desk.order("tea", 3)
```

```text
tea: 64 UAH
ValueError: tea is out of stock
```

Both callers now have one line, and neither can skip the stock. The parts come in through `__init__`. This is [dependency injection](pattern_01_dependency_injection.md), and it lets a test replace any of them.

## The parts stay available

A facade is a convenient door, not a wall. The price formula still has its own small test:

```python
print(quote(0), quote(3))
```

```text
40 64
```

🤔 **Predict first.** The app wants a shorter receipt, without the currency. How many pricing functions will you change?

<details markdown="1">
<summary>Check yourself</summary>

None. Create another desk with a different `display`:

```python
app = Dispatcher({"tea": 5}, quote, lambda item, price: f"{item} {price}")
print(app.order("tea", 3))
```

```text
tea 64
```

</details>

## Facades you already use

`requests.get(url)` stands in front of connections, encryption and the HTTP protocol. `subprocess.run(...)` hides the creation of a process, its pipes and the waiting. For rare cases the lower levels are still there.

| Pattern | Question it answers |
|---|---|
| Facade | how to make several parts *simple* to use |
| Adapter | how to make one part *fit* an interface someone expects |
| [Service](pattern_02_service_aggregate.md) | where the business operation lives |

## When a facade becomes a problem

- **It contains the rules itself.** If the price formula moves into `Dispatcher`, the class starts to grow and is hard to test. A facade coordinates.
- **It repeats every method of every part.** Then nothing became simpler.
- **There is only one part.** Call it directly.

## Check your understanding

<details markdown="1">
<summary>What did the facade protect: the data or the sequence?</summary>

The sequence. Someone can still call `reserve` or change `stock` directly. If that must be impossible, it is a question of [encapsulation](../05_encapsulation.ipynb).

</details>

<details markdown="1">
<summary><code>quote</code> fails after <code>reserve</code> succeeded. What is left behind?</summary>

One portion is reserved and nobody ordered it. Calculate the price first, or undo the reservation. Because the sequence is in one place, there is one place to correct.

</details>

**Change one requirement.** Add a delivery time to the receipt. Which callers have to change?

[ShopHub: separate checkout from reporting](analytics_architecture.md) · [All patterns](index.md)
