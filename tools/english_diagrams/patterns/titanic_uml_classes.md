# Passenger objects and a manifest

Anna has one card numbered 7. Maksym hands her the rest of the pile and she finds another 7. Which object in the diagram can see both cards?

## Follow the decision

A passenger describes one person. The manifest sees all identifiers and can enforce uniqueness across rows. These sample records are illustrative.

```mermaid
classDiagram
class Manifest {
+add(passenger)
}
class Passenger {
+int number
}
Manifest "1" o-- "*" Passenger : indexes
```

## Run the example

```python
from dataclasses import dataclass
@dataclass
class Passenger:
    number: int

class Manifest:
    def __init__(self):
        self.people = {}
    def add(self, passenger):
        if passenger.number in self.people:
            raise ValueError("Duplicate ID")
        self.people[passenger.number] = passenger

book = Manifest()
book.add(Passenger(7))
assert book.people[7].number == 7
```

## Change one requirement

Try inserting a second Passenger(7). What should happen to the first record?

[Passenger inheritance and lookup order](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/titanic_uml_inheritance/) · [All patterns](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/)
