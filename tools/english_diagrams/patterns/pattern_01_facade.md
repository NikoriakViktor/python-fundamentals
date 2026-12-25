# Facade — one request to the dispatcher

Should the till have to remember the sequence of quoting and formatting?

## Follow the decision

A facade offers a small public entry point. It delegates each decision to a collaborator. Keep the underlying operations accessible for focused tests.

```mermaid
flowchart TD
Till --> Dispatcher
Dispatcher --> Quote
Dispatcher --> Format
```

## Run the example

```python
class Dispatcher:
    def __init__(self, quote, display):
        self.quote, self.display = quote, display
    def preview(self, km):
        return self.display(self.quote(km))

desk = Dispatcher(lambda km: km * 8, lambda n: f"{n} UAH")
assert desk.preview(3) == "24 UAH"
```

## Change one requirement

Add a second output format. How many pricing functions changed?

[ShopHub — separate checkout from reporting](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/analytics_architecture/) · [All patterns](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/)
