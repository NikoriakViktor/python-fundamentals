# Where a descriptor stores car readings

If two cars share one descriptor, why does changing one reading leave the other alone?

## Follow the decision

The descriptor belongs to the class. It writes each value to the receiving instance. A shared descriptor attribute holding the latest reading would make the two cars interfere.

```mermaid
classDiagram
Car --> Reading : class attribute
CarInstanceA --> Car : instance of
CarInstanceB --> Car : instance of
```

## Run the example

```python
class Reading:
    def __get__(self, obj, owner=None):
        return self if obj is None else obj._mpg
    def __set__(self, obj, value):
        obj._mpg = value

class Car:
    mpg = Reading()

a, b = Car(), Car()
a.mpg, b.mpg = 25, 40
assert vars(a) == {"_mpg": 25} and b.mpg == 40
```

## Change one requirement

Add tank capacity using the same descriptor class. Why would a fixed storage key overwrite mpg?

[Descriptor — one rule for several tariff fields](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/pattern_01_descriptor/) · [All patterns](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/)
