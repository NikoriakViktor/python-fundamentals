# Car measurements and encapsulation

Anna and Maksym have an hour before the film. Try the rental calculator below. For the next example, assume both hire fees and fuel prices are identical.

## Follow the decision

Keep the measurement and formula together. The planner can compare vehicles through a common operation while each vehicle owns its conversion.

```mermaid
classDiagram
class Planner
class Car {
-float rate
+litres_for(km)
}
Planner --> Car : requests volume
```

## Run the example

```python
class Car:
    def __init__(self, litres_per_100km):
        if litres_per_100km <= 0:
            raise ValueError("Invalid rate")
        self._rate = litres_per_100km
    def litres_for(self, km):
        return self._rate * km / 100

fleet = [Car(7), Car(9)]
assert min(c.litres_for(50) for c in fleet) == 3.5
```

## Change one requirement

Decide who rejects negative distances. Write a test that exercises the chosen boundary.

[Where a descriptor stores car readings](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/cars_uml_descriptors/) · [All patterns](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/)
