# SOLID — review a change request

Iryna wants a printable receipt and a second notification provider. Which decisions must change together?

## Follow the decision

Review five concrete questions. Single responsibility asks why a class changes. Open–closed asks whether another implementation can be added through an existing contract. Liskov substitution asks whether it honours that contract. Interface segregation keeps each caller dependent only on the operations it uses. Dependency inversion lets the checkout policy depend on an abstraction such as a callable.

```mermaid
flowchart TD
Checkout --> ReceiptText
ReceiptText --> Output
Output --> Printer
Output --> Recorder
```

## Run the example

```python
def publish(amount, output):
    output(f"Paid {amount} UAH")

recorded = []
publish(90, recorded.append)
assert recorded == ["Paid 90 UAH"]
```

## Change one requirement

An alternative provider accepts only bytes. Write an adapter that preserves the text contract. Which principle explains why changing every caller would be expensive?

[Dependency injection — test an SMS gateway offline](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/pattern_01_dependency_injection/) · [All patterns](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/)
