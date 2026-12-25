# Pipeline — why step order matters

Two tills print 210 and 207 for identical orders. Which amount was discounted?

## Follow the decision

Each step consumes the preceding result. Discounts and fixed fees do not generally commute. Write down the rule before rearranging steps.

```mermaid
flowchart TD
Basket --> Discount
Discount --> Fee
Fee --> Receipt
```

## Run the example

```python
def apply(amount, steps):
    for step in steps:
        amount = step(amount)
    return amount

discount = lambda n: n * 90 // 100
fee = lambda n: n + 30
assert apply(200, [discount, fee]) == 210
assert apply(200, [fee, discount]) == 207
```

## Change one requirement

Add a threshold based on the original basket. Which stage still knows that amount?

[Pure functions and immutable orders](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/pattern_05_pure_functions/) · [All patterns](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/)
