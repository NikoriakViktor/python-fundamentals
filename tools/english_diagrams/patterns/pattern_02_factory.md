# Function factory — configure a discount

Can a cashier select a voucher once and apply it to many baskets?

## Follow the decision

The outer call fixes the voucher value. The inner function keeps access to it through a closure. Each factory call gets a separate binding.

```mermaid
flowchart TD
Voucher -->|10| Small
Voucher -->|20| Large
Small --> Basket
Large --> Basket
```

## Run the example

```python
def voucher(value):
    def apply(total):
        return max(0, total - value)
    return apply

small, large = voucher(10), voucher(20)
assert (small(15), large(15)) == (5, 0)
```

## Change one requirement

Add an expiry check. Which values are known when the voucher is issued and which arrive at checkout?

[Callable object — a configurable surge fee](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/pattern_04_callable_object/) · [All patterns](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/)
