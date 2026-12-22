---
description: "Explore readability, explicit names and error handling by refactoring Anna’s first receipt and trying import this in the Python REPL."
---

# The Zen of Python through a café receipt

[Українська](../../01_start/zen_of_python.md) · **English** · [Getting started](index.md)

At closing time, Iryna asks why a guest paid 145 hryvnias. Anna opens her program.

```python
print(55 + 70 + 20)
```

“The total is right,” she says. Maksym points at the last number. “Was that a tip, a delivery fee or a third item?”

## Read the Zen in Python

Open a Python prompt and enter the following line.

```python
import this
```

The first import prints a short collection of design principles by Tim Peters. They are recorded in [PEP 20](https://peps.python.org/pep-0020/). A second import in the same session usually prints nothing because the module has already loaded. Try a fresh session to see it again.

## Give the rule a name

Iryna confirms that the last 20 hryvnias covered delivery. Before looking at Anna’s revision, decide which part a future cashier might misunderstand.

```python
coffee_price = 55
cheesecake_price = 70
delivery_fee = 20
subtotal = coffee_price + cheesecake_price
print(subtotal + delivery_fee)
```

The receipt still totals 145. Now a reader can identify which amount to remove when the guest picks up an order. That is a practical way to test readability. Ask someone to change one rule without a verbal explanation.

## What should happen when a price is missing?

Anna considers replacing every missing price with zero. “Would you do the same for a complimentary coffee and a broken price import?” Maksym asks.

A complimentary coffee has a known price of zero. A missing price leaves the total uncertain. Anna decides to flag the receipt for review. Later, when you learn exceptions, return to this choice and decide where to handle the error.

## Try a change of your own

Add a ten-hryvnia discount on food and drinks. The delivery fee stays the same. State which value the discount applies to, then write the calculation. You should get 135. Would a percentage discount make the order of operations more important?

Choose one editor for the next step. [PyCharm](pycharm.md) and [VS Code](vscode.md) can both use the environment you already created.
