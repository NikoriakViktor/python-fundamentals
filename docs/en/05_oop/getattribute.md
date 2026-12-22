# How Python looks up an attribute

Anna sees a value in vars(order), but order.total returns a different number. Maksym asks her to inspect the class before changing the dictionary.

## Predict the winner

For ordinary instance lookup, the default `object.__getattribute__` first looks for a matching class attribute through the method resolution order. A data descriptor with a getter takes priority over the instance dictionary. Next comes the instance dictionary, followed by a non-data descriptor or ordinary class value. If lookup raises AttributeError, normal dot access can fall back to `__getattr__`.

```python
class Order:
    currency = "UAH"

    @property
    def total(self):
        return 90

    def `__getattr__`(self, name):
        if name == "label":
            return f"{self.total} {self.currency}"
        raise AttributeError(name)

order = Order()
vars(order).update(total=1, currency="EUR")
assert order.total == 90
assert order.currency == "EUR"
assert order.label == "90 EUR"
```

The property is a data descriptor even without a public setter. The currency is an ordinary class value. The example deliberately changes the label without converting the amount.

## Avoid a recursive lookup

Inside a custom `__getattribute__`, reading self.name starts another lookup. Delegate through `super().__getattribute__(name)` to follow the normal path. Prefer `__getattr__` when only missing names need special treatment.

[Inspect descriptor storage](patterns/cars_uml_descriptors.md)
