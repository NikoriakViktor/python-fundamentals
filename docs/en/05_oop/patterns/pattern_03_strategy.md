# Strategy — choose a discount at checkout

Must checkout know the name of every promotion?

## Follow the decision

Give each discount the same contract. The cashier selects a rule and checkout applies it. This choice is useful when promotions change independently of payment processing.

```mermaid
flowchart TD
Cashier --> Rule
Rule --> Checkout
Basket --> Checkout
```

## Run the example

```python
def checkout(amount, discount):
    return discount(amount)

def regular(n):
    return n

def member(n):
    return n * 90 // 100

assert checkout(200, regular) == 200
assert checkout(200, member) == 180
```

## Change one requirement

Add a fixed voucher with a zero floor. Which tests can all three strategies share?

[Composition — combine delivery and discounts](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/pattern_03_composition/) · [All patterns](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/)
