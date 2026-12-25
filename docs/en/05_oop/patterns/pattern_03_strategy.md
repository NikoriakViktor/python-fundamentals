---
title: "Strategy pattern in Python: replace if/elif with a function"
description: "The strategy pattern in Python with a working example: replace a growing if/elif with interchangeable functions, choose one from a dict and test it."
---

# Strategy — choose a discount at checkout

Iryna adds a discount for members, then a voucher, then a night price. Each time Anna opens `checkout` and adds an `elif`. “Must checkout know the name of every promotion?” asks Maksym.

**In short.** The **strategy** pattern puts each variant of a rule into its own function or class with the same signature. The code that needs the rule receives one and calls it, without asking which one it is.

## The naive attempt: a growing `if`

```python
def checkout(amount, discount):
    if discount == "regular":
        return amount
    elif discount == "member":
        return amount * 90 // 100
    elif discount == "voucher":
        return amount - 50

print(checkout(200, "member"), checkout(200, "membr"))
```

```text
180 None
```

The misspelled name went through silently and produced `None` instead of a price. And the receipt, which prints the name of the discount, needs the same chain of `if` again. What stays the same in all branches? An amount goes in, an amount comes out.

## Follow the decision

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    Cashier["cashier"] -->|chooses| Rule["discount rule"]
    Basket["amount 200"] --> Checkout["checkout"]
    Rule --> Checkout
    Checkout --> Total["total"]
    class Cashier decision
    class Rule warning
    class Basket,Checkout step
    class Total success
```

```python
def regular(amount):
    return amount

def member(amount):
    return amount * 90 // 100

def voucher(amount):
    return max(0, amount - 50)

def checkout(amount, discount):
    return discount(amount)

for rule in (regular, member, voucher):
    print(rule.__name__, checkout(200, rule))
```

```text
regular 200
member 180
voucher 150
```

A new promotion is a new function. `checkout` does not change, so its tests do not change either.

## Choose a strategy by name

The till still sends text. Keep the choice in one place, a dictionary:

```python
DISCOUNTS = {"regular": regular, "member": member, "voucher": voucher}

def checkout_by_name(amount, name):
    return checkout(amount, DISCOUNTS[name])

print(checkout_by_name(200, "member"))
checkout_by_name(200, "membr")
```

```text
180
KeyError: 'membr'
```

The typo is now visible at once.

## When a class is better

A strategy sometimes needs settings or more than one operation. Then use objects with the same methods:

```python
class CardPayment:
    def pay(self, amount):
        return f"card: {amount} UAH"

class CashPayment:
    def __init__(self, change_from):
        self.change_from = change_from

    def pay(self, amount):
        return f"cash: {amount} UAH, change {self.change_from - amount}"

for payment in (CardPayment(), CashPayment(change_from=500)):
    print(payment.pay(checkout(300, member)))
```

```text
card: 270 UAH
cash: 270 UAH, change 230
```

The two classes have no common parent. It is enough that both have `pay(amount)`. This is called **duck typing**. If you want the type checker to verify the agreement, describe it with `typing.Protocol`.

## Strategies you already use

The `key` of `sorted` is a strategy: the algorithm stays, the rule of comparison is yours. Django’s `AUTHENTICATION_BACKENDS` lists interchangeable ways to check a user.

| Pattern | What changes |
|---|---|
| Strategy | the *whole rule*, supplied from outside |
| [Template method](pattern_01_template_method.md) | *one step* of a fixed sequence, in a subclass |
| [State machine](pattern_01_state_machine.md) | the allowed actions, as the object’s status changes |

## When you do not need it

Two branches that never change are easier to read as an `if`. The pattern pays off when variants are added, or when the same choice is repeated in several functions.

## Check your understanding

<details markdown="1">
<summary>What must all strategies have in common?</summary>

The contract: the same arguments and the same kind of result. If one returned text, `checkout` would break only for that discount.

</details>

<details markdown="1">
<summary>Which test can every discount share?</summary>

For any amount, the result is not negative and not larger than the amount. Run the same test for each function in `DISCOUNTS`.

</details>

**Change one requirement.** Combine a member discount with a voucher. Does the order matter? Calculate both before you run them.

[Composition: combine delivery and discounts](pattern_03_composition.md) · [All patterns](index.md)
