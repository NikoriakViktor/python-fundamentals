---
title: "Python descriptors: where the value is stored, with a UML diagram"
description: "Python descriptors explained with two cars: why one shared descriptor mixes their readings, how to store values per instance, and __set_name__."
---

# Where a descriptor stores car readings

Two cars share one descriptor. Anna sets the reading of the second car, and the first one changes too. “One object for all cars,” says Maksym. “So where did you put the value?”

**In short.** A **descriptor** is an object in a class that controls access to an attribute through `__get__` and `__set__`. There is one descriptor for all instances. The values must be kept in the instances.

## The naive attempt: the value in the descriptor

```python
class Reading:
    def __get__(self, obj, owner=None):
        return self.value

    def __set__(self, obj, value):
        self.value = value

class Car:
    mpg = Reading()

a, b = Car(), Car()
a.mpg = 25
b.mpg = 40
print(a.mpg, b.mpg)
```

```text
40 40
```

`self` here is the descriptor, and it is one for the whole class. The second car overwrote the first.

## Follow the decision

```mermaid
classDiagram
class Car {
    +Reading mpg
}
class Reading {
    read returns obj._mpg
    write sets obj._mpg
}
class CarA {
    _mpg = 25
}
class CarB {
    _mpg = 40
}
Car --> Reading : one per class
CarA ..> Car : instance of
CarB ..> Car : instance of
```

Python passes the instance as `obj`. Store the value there:

```python
class Reading:
    def __get__(self, obj, owner=None):
        if obj is None:
            return self
        return obj._mpg

    def __set__(self, obj, value):
        if value <= 0:
            raise ValueError("the reading must be positive")
        obj._mpg = value

class Car:
    mpg = Reading()

a, b = Car(), Car()
a.mpg, b.mpg = 25, 40
print(a.mpg, b.mpg, vars(a))
```

```text
25 40 {'_mpg': 25}
```

The check is written once and works for every car. `obj is None` is the case `Car.mpg`, when there is no car to ask.

🤔 **Predict first.** You use the same descriptor for a second attribute, `tank`. What will `mpg` show?

```python
class Truck:
    mpg = Reading()
    tank = Reading()

t = Truck()
t.mpg = 25
t.tank = 60
print(t.mpg, t.tank)
```

```text
60 60
```

<details markdown="1">
<summary>Check yourself</summary>

60 for both. There are two descriptors now, but both write to the same key, `_mpg`. The name of the key must depend on the attribute.

</details>

## `__set_name__` tells the descriptor its name

```python
class Positive:
    def __set_name__(self, owner, name):
        self.name = name
        self.key = "_" + name

    def __get__(self, obj, owner=None):
        if obj is None:
            return self
        return getattr(obj, self.key)

    def __set__(self, obj, value):
        if value <= 0:
            raise ValueError(f"{self.name} must be positive")
        setattr(obj, self.key, value)

class Truck:
    mpg = Positive()
    tank = Positive()

t = Truck()
t.mpg, t.tank = 25, 60
print(vars(t))
t.tank = -1
```

```text
{'_mpg': 25, '_tank': 60}
ValueError: tank must be positive
```

Python calls `__set_name__` once for each attribute while it creates the class. The error message now names the right field.

## Descriptor or property?

| You have | Use |
|---|---|
| one attribute with a rule | `@property` |
| the same rule for several attributes or classes | a descriptor |
| no rule | a plain attribute |

Functions are descriptors too. That is how `car.method` gets its `self`: see [How an instance finds a method](classes_mental_model.md).

## Check your understanding

<details markdown="1">
<summary>What does <code>__set__</code> receive as <code>self</code> and as <code>obj</code>?</summary>

`self` is the descriptor, one for the class. `obj` is the car whose attribute is being set.

</details>

<details markdown="1">
<summary>Reading <code>t.mpg</code> before setting it fails with <code>AttributeError</code> about <code>_mpg</code>. Why this name?</summary>

The descriptor looks for its own key, and the reader has never heard of it. Catch the error in `__get__` and raise one with the public name, or set a value in `__init__`.

</details>

**Change one requirement.** The tank may be at most 100 litres. Would you add a parameter to `Positive` or write a second descriptor?

## Will the record survive a second edit?

Taras changes horsepower from 86 to 90. Iryna sees 90 miles per gallon.

“But I checked both numbers,” says Anna. “How do I test that one of them **stayed put**?”

Sketch the car after each write before opening the answer. Start at 25 miles per gallon.

<details markdown="1">
<summary>Maksym lays out both tickets from row seven</summary>

“Change the seat on my ticket. What happens to yours?”

“Nothing. So after editing horsepower I should check fuel economy too. Our descriptor remembers one key, so each field needs its own instance.”

</details>

In the [lab](../08_descriptors_lab.ipynb), change the weight of the second car in the two-car experiment. Which three numbers should stay put?


[Descriptor: one rule for several tariff fields](pattern_01_descriptor.md) · [Descriptors, the chapter](../07a_descriptors.ipynb) · [All patterns](index.md)
