# Pure functions and immutable orders

Can the kitchen keep the original order while a cashier previews an extra item?

## Follow the decision

A pure transformation returns a result determined by its inputs and leaves external state alone. Here both versions can safely share immutable strings.

```mermaid
flowchart TD
Original --> Preview
Item --> Preview
Preview --> NewOrder
Original --> Kitchen
```

## Run the example

```python
def add(order, item):
    return order + (item,)

original = ("tea",)
preview = add(original, "cake")
assert original == ("tea",) and preview == ("tea", "cake")
```

## Change one requirement

Replace the string with a dictionary and mutate a price inside it. What protection does the outer tuple actually provide?

[Value object — compare money by meaning](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/pattern_02_value_object/) · [All patterns](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/)
