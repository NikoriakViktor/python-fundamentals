# Descriptor — one rule for several tariff fields

Can the starting fee and distance rate use the same validation code without sharing a value?

## Follow the decision

Create one descriptor per field. Python calls __set_name__ when creating the owner class. Save the storage key there and check each value before assignment.

```mermaid
flowchart TD
Tariff --> StartField
Tariff --> RateField
StartField --> StartValue
RateField --> RateValue
```

## Run the example

```python
class Positive:
    def __set_name__(self, owner, name):
        self.key = "_" + name
    def __get__(self, obj, owner=None):
        return self if obj is None else vars(obj)[self.key]
    def __set__(self, obj, value):
        if type(value) is not int or value <= 0:
            raise ValueError(self.key)
        vars(obj)[self.key] = value

class Tariff:
    start = Positive()
    rate = Positive()

t = Tariff()
t.start, t.rate = 30, 8
assert t.start + t.rate * 3 == 54
```

## Change one requirement

Should pickup allow a zero starting fee? Define the rule before reusing Positive.

[Container — browse a menu twice](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/pattern_05_container/) · [All patterns](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/)
