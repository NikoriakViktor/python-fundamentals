---
title: "Encapsulation in Python with a UML diagram: a car example"
description: "Encapsulation in Python: keep the fuel rate and its formula in one class, check the value once and let a planner compare cars through one method."
---

# Car measurements and encapsulation

## Two keys on table seven

An hour until Friday’s film. Iryna needs to return one key. Anna backs the blue car. It saves two litres every hundred kilometres.

Maksym unfolds the rental agreement. Blue costs an extra 100 UAH for the evening. Petrol is 50 UAH per litre for both.

“Now I have two winners,” Anna says. “One at the pump, one at the rental desk. I don’t even know where to draw the line.”

**Predict first.** How far must the courier drive to recover the entire extra fee in fuel savings?

<details markdown="1">
<summary>A hint on the ticket envelope</summary>

Maksym writes `100 / 50`.

“How many litres can you buy with the difference in hire fees?”

</details>

“Two. Exactly what blue saves in a hundred kilometres! And if the rental desk changes its prices, I can keep the same car in the program. I’ll replace the offer.”

“An `Offer` holds a car as part of the offer. That’s **composition**. It **delegates** the fuel calculation to the car.”

[Change the distance and petrol price](../../interactive/cars_uml_encapsulation.html). Anna tried 80 km at 60 UAH per litre. Will the savings cover the fee?

```mermaid
classDiagram
    class Offer {
        +fee
        +total(km, price)
    }
    class Car {
        -rate
        +litres_for(km)
    }
    Offer --> Car : litres_for(km)
```

<details markdown="1">
<summary>Anna’s check</summary>

```python
blue = 300 + 6 * 80 / 100 * 60
white = 200 + 8 * 80 / 100 * 60
assert (blue, white) == (588, 584)
```

White saves 4 UAH. [Run the scene in Python](../06_cars_lab.ipynb).

</details>

For the next exercise the hire fees and petrol prices are identical. We can now compare litres alone. Anna writes the formula in the planner. Then the garage sends data in other units. “Who should know how a car counts its fuel?” asks Maksym.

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

Python does not forbid it. The underscore is an agreement: “if you touch this, you are on your own”. When a value must be checked after creation as well, use a [property](../07c_property.ipynb).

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

## Who changed the mileage in the log?

“Remember [the kitchen log](../05a_property_scope.ipynb)?” Anna showed Maksym the service records. “I’m returning a tuple again. We can hand it to the mechanic.”

“Can I correct one number in my copy?”

**Before running this**, decide whether Anna will see 12000, 12 or an error.

```python
class ServiceLog:
    def __init__(self):
        self._visits = [{"km": 12000}]

    @property
    def visits(self):
        return tuple(self._visits)


log = ServiceLog()
copy = log.visits
copy[0]["km"] = 12
print(log.visits)
```

“Twelve?! I can prove nobody replaced a tuple item. And I can see the mileage has changed. What exactly did I copy?”

**Test your guess.** Will `copy is log.visits` and `copy[0] is log.visits[0]` give the same answer?

<details markdown="1">
<summary>Maksym’s napkin</summary>

Maksym unfolded the napkin with their names on it and laid it between two menus.

“We each have a menu. How many napkins do we have?”

</details>

“Two tuples, one dictionary! In the kitchen we had strings. Here I can change the number in the dictionary while the dictionary stays right where it was.”

“That’s how a **shallow copy** works. When we build a tuple from a list, the new container holds references to the same items.”

Iryna asked for mileage readings for a chart. Anna picked what to expose herself. **Try writing the `readings` getter first.**

<details markdown="1">
<summary>Anna’s test</summary>

```python
class ChartLog:
    def __init__(self):
        self._visits = []

    def record(self, km):
        if type(km) is not int or km < 0:
            raise ValueError(km)
        self._visits.append({"km": km})

    @property
    def readings(self):
        return tuple(visit["km"] for visit in self._visits)


chart = ChartLog()
chart.record(12000)
first = chart.readings
chart.record(13500)
assert first == (12000,)
assert chart.readings == (12000, 13500)
```

“The chart only needs numbers.” Anna closed the menus. “And I’m keeping the napkin.”

“I was starting to worry you’d send it back with the bill.”

</details>
