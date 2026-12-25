---
title: "Encapsulation in Python with a UML diagram: a car example"
description: "Encapsulation in Python: keep the fuel rate and its formula in one class, check the value once and let a planner compare cars through one method."
---

# Car measurements and encapsulation

The café gets two delivery cars. The planner must choose the cheaper one for a trip. Anna writes the formula in the planner. Then the garage sends data in other units. “Who should know how a car counts its fuel?” asks Maksym.

**In short.** **Encapsulation** means that data and the rules for it live together, and others use a method instead of the raw number. In Python an underscore marks what is internal.

## The naive attempt: everyone knows the formula

```python
cars = [{"rate": 7}, {"rate": 9}, {"rate": -5}]

def cheapest(cars, km):
    return min(car["rate"] * km / 100 for car in cars)

print(cheapest(cars, 50))
```

```text
-2.5
```

A trip that *produces* fuel. The mistake in the data came from a file, and it appeared only in the final number. The report and the map have the same formula, and each of them would need the same check.

## Follow the decision

```mermaid
classDiagram
class Planner {
    +cheapest(fleet, km)
}
class Car {
    -float rate
    +litres_for(km) float
}
Planner --> Car : asks litres_for()
```

The minus next to `rate` means “internal”. The planner sees only `litres_for`.

```python
class Car:
    def __init__(self, name, litres_per_100km):
        if litres_per_100km <= 0:
            raise ValueError(f"{name}: the rate must be positive")
        self.name = name
        self._rate = litres_per_100km

    def litres_for(self, km):
        return self._rate * km / 100

def cheapest(fleet, km):
    return min(fleet, key=lambda car: car.litres_for(km))

fleet = [Car("Lanos", 7), Car("Kangoo", 9)]
best = cheapest(fleet, 50)
print(best.name, best.litres_for(50))
Car("typo", -5)
```

```text
Lanos 3.5
ValueError: typo: the rate must be positive
```

The wrong rate is now stopped where it enters the program, and the message names the car.

🤔 **Predict first.** An American car gives miles per gallon. How much of `cheapest` has to change?

```python
class AmericanCar:
    def __init__(self, name, mpg):
        self.name, self._mpg = name, mpg

    def litres_for(self, km):
        return km / 1.609344 / self._mpg * 3.785412

fleet.append(AmericanCar("Prius", 50))
best = cheapest(fleet, 50)
print(best.name, round(best.litres_for(50), 2))
```

```text
Prius 2.35
```

<details markdown="1">
<summary>Check yourself</summary>

Nothing. The planner asks for litres, and each car knows its own units. This is [polymorphism](../03_inheritance_polymorphism.ipynb), and it works because the formula was hidden.

</details>

## What the underscore really does

```python
car = Car("Lanos", 7)
car._rate = -5
print(car.litres_for(50))
```

```text
-2.5
```

Python does not forbid it. The underscore is an agreement: “if you touch this, you are on your own”. When a value must be checked after creation as well, use a [property](../07_property_dunder.ipynb).

## When a class is too much

For one calculation in a notebook, a function `litres(rate, km)` is enough. A class pays off when several places use the same data and rules.

## Check your understanding

<details markdown="1">
<summary>Why check the rate in <code>__init__</code> and not in <code>litres_for</code>?</summary>

The error appears where the wrong number came in, not an hour later in a report. And every existing car is known to be valid.

</details>

<details markdown="1">
<summary>Would a method <code>get_rate()</code> give the same protection?</summary>

No. The callers would take the number and write the formula again. Offer the answer they need, not the raw data.

</details>

**Change one requirement.** Decide who rejects a negative distance: the car or the planner. Write a test for your choice.

[Where a descriptor stores car readings](cars_uml_descriptors.md) · [Encapsulation, the chapter](../05_encapsulation.ipynb) · [All patterns](index.md)
