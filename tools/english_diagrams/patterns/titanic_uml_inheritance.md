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

## Step: Two boats, four entries

```python
queue = [1, 2, 3, 4]
left, right = [1, 2], [2, 4]
print(len(left) + len(right) == len(queue))
```

“Both boats are full,” says Anna. “Then where is card 3?” asks Maksym. Anna checks both counts again. What did that True actually establish?

## Step: A hint from Maksym

```python
from collections import Counter
aboard = Counter(left + right)
expected = Counter(queue)
```

Cross each number off the queue once. Which number do you try to cross off twice? Predict what remains if you subtract the counts in each direction.

## Step: Check the lists

```python
print(expected - aboard)  # Counter({3: 1})
print(aboard - expected)  # Counter({2: 1})
```

“Card 3 is missing. Card 2 appears twice. I need to check everyone across both boats.” That condition is an invariant. Now try orders 11 to 14. Two couriers list [11, 12] and [12, 14]. Order 13 is at the till. Which entry is extra?

[Mixin — trace a night surcharge](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/pattern_02_mixin/) · [All patterns](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/)
