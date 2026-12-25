# Callable object — a configurable surge fee

Can a pricing rule remember a setting and still be called like a function?

## Follow the decision

Python dispatches a call to the type’s `__call__` method. An instance can expose its configuration and support additional operations if the rule grows.

```mermaid
flowchart TD
Checkout --> Surge
Surge --> Multiplier
Surge --> Quote
```

## Run the example

```python
class Surge:
    def __init__(self, factor):
        self.factor = factor
    def __call__(self, amount):
        return amount * self.factor

night = Surge(2)
assert night(40) == 80
```

## Change one requirement

Write a closure with the same result. Which version would make displaying the current factor easier?

[Function factory — configure a discount](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/pattern_02_factory/) · [All patterns](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/)
