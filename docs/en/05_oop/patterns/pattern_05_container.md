# Container — browse a menu twice

Why can the kitchen and the cashier each read the full menu?

## Follow the decision

The menu stores its items and supplies a fresh iterator for each traversal. Length and membership answer separate questions about the same data.

```mermaid
flowchart TD
Menu --> Items
Menu --> FirstCursor
Menu --> SecondCursor
```

## Run the example

```python
class Menu:
    def __init__(self, items):
        self.items = tuple(items)
    def __iter__(self):
        return iter(self.items)
    def __len__(self):
        return len(self.items)

menu = Menu(["tea", "cake"])
a, b = iter(menu), iter(menu)
assert next(a) == next(b) == "tea"
assert "cake" in menu and len(menu) == 2
```

## Change one requirement

Store iter(items) instead of tuple(items). Which operation fails or changes its meaning?

[Iterator — preview a shift log](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/pattern_01_iterator/) · [All patterns](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/)
