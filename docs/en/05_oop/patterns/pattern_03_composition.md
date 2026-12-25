---
title: "Composition over inheritance in Python: a delivery example"
description: "Composition over inheritance in Python: combine a discount rule and a delivery rule in one object instead of writing a subclass for every combination."
---

# Composition — combine delivery and discounts

Iryna offers pickup and courier delivery. Both allow a regular or a member price. Will a third delivery option need two new subclasses?

**In short.** **Composition** means that an object holds other objects or functions and combines their answers. Inheritance says “is a kind of”. Composition says “has”.

## The naive attempt: a subclass for every combination

```python
class Pickup:
    def quote(self, basket, km):
        return basket

class Courier(Pickup):
    def quote(self, basket, km):
        return basket + 10 * km

class MemberPickup(Pickup):
    def quote(self, basket, km):
        return basket * 90 // 100

class MemberCourier(Courier):
    def quote(self, basket, km):
        return super().quote(basket, km) * 90 // 100

print(Courier().quote(200, 3), MemberCourier().quote(200, 3))
```

```text
230 207
```

There are two problems. A taxi means two more classes, and a student price means one more for every kind of delivery. And 207 is wrong: the member discount also cut the courier’s fee. Iryna wants the courier to receive the full 30.

## Predict the receipt

“Which part of the price changes if we move the customer three kilometres away?” Maksym asks. The goods cost 200 UAH. Members pay 90% for goods. The courier charges 10 UAH per kilometre.

| Customer | Pickup | Courier, 3 km |
| --- | ---: | ---: |
| Regular | 200 | 230 |
| Member | 180 | 210 |

The goods determine the discount. The distance determines the fee. These decisions change independently, so each one gets its own function.

## Follow the decision

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

        Basket["basket"] --> Discount["discount(basket)"]
        Distance["km"] --> Transport["transport(km)"]
        Discount --> Total["total"]
        Transport --> Total
        class Basket,Distance step
        class Discount,Transport decision
        class Total success
```

```python
class ComposedDelivery:
    def __init__(self, discount, transport):
        self.discount = discount
        self.transport = transport

    def quote(self, basket, km):
        return self.discount(basket) + self.transport(km)

def regular(basket):
    return basket

def member(basket):
    return basket * 90 // 100

def pickup(km):
    return 0

def courier(km):
    return 10 * km

for rule in (regular, member):
    print(rule.__name__, [ComposedDelivery(rule, mode).quote(200, 3) for mode in (pickup, courier)])
```

```text
regular [200, 230]
member [180, 210]
```

The four numbers match the table. No class knows about a combination.

🤔 **Predict first.** A taxi costs 30 to start and 8 per kilometre. How many classes do you add, and what are the two new totals?

```python
def taxi(km):
    return 30 + 8 * km

print([ComposedDelivery(rule, taxi).quote(200, 3) for rule in (regular, member)])
```

```text
[254, 234]
```

<details markdown="1">
<summary>Check yourself</summary>

No classes, one function. The fee is 30 + 24 = 54, so the totals are 254 and 234.

</details>

## Count before you choose

| Rules | Subclasses for every pair | Functions with composition |
|---|---:|---:|
| 2 discounts, 2 deliveries | 4 | 4 |
| 3 discounts, 4 deliveries | 12 | 7 |
| 5 discounts, 6 deliveries | 30 | 11 |

Inheritance multiplies, and composition adds. With two small rules there is no difference yet.

## When inheritance is still right

- **The new class really is a kind of the old one** and keeps all its promises. See [Inheritance](../03_inheritance_polymorphism.ipynb).
- **A framework expects a subclass**, as `unittest.TestCase` does.

## Check your understanding

<details markdown="1">
<summary>Why did inheritance give 207 and composition 210?</summary>

`super().quote()` returns one number, where the goods and the fee are already mixed. Composition keeps the two parts separate until the last step.

</details>

<details markdown="1">
<summary>Members now get free delivery. Can this version do it?</summary>

Not directly: `transport` sees only the distance. Pass it more information, or choose `pickup` pricing for members where the delivery is created.

</details>

**Change one requirement.** Add a student price of 80%. Which existing lines do you touch?

[Strategy: choose a discount at checkout](pattern_03_strategy.md) · [The Bridge pattern](https://nikoriak.dev/python-architecture-patterns/en/structural/bridge/) · [All patterns](index.md)
