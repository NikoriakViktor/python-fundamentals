# Passenger inheritance and lookup order

Training adds TEST to the label. Second supplies the zone B. Trace the search past Second to find the method that reads the zone.

## Follow the decision

Read each inheritance arrow towards the base. The method resolution order puts Training first here. Its super call continues through Second to Passenger.

```mermaid
classDiagram
Passenger <|-- Second
Second <|-- TrainingSecond
Training <|-- TrainingSecond
```

## Run the example

```python
class Passenger:
    def label(self):
        return self.zone
class Second(Passenger):
    zone = "B"
class Training:
    def label(self):
        return "TEST " + super().label()
class TrainingSecond(Training, Second):
    pass

assert TrainingSecond().label() == "TEST B"
```

## Change one requirement

Reverse the two bases. Print the method resolution order before predicting the new label.

[Mixin — trace a night surcharge](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/pattern_02_mixin/) · [All patterns](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/)
