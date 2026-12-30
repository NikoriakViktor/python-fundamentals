---
title: "Python MRO and multiple inheritance with a UML diagram"
description: "Method resolution order in Python explained with a UML class diagram: two base classes, super() that goes to a sibling, and the order of bases."
---

# Passenger inheritance and lookup order

Anna prints cabin labels. For a training exercise every label must start with TEST. She adds a second base class, and it works. She swaps two names in the brackets, and TEST disappears. “Which class did Python ask first?” says Maksym.

In [the four-card experiment](../04_mro.ipynb), each class supplied its own method. Here one card has no `label` method. Cross it out for this lookup and see where the search continues.

## The naive attempt: copy the method

```python
class Passenger:
    zone = "?"

    def label(self):
        return self.zone

class Second(Passenger):
    zone = "B"

class TrainingSecondCopy(Second):
    def label(self):
        return "TEST " + self.zone

print(Second().label(), TrainingSecondCopy().label())
```

```text
B TEST B
```

It works for the second class. The first and the third need the same copy, and a change of the word TEST has to be made three times.

## Follow the decision

```mermaid
classDiagram
class Passenger {
    +label() str
}
class Second {
    +str zone
}
class Training {
    +label() str
}
Passenger <|-- Second
Second <|-- TrainingSecond
Training <|-- TrainingSecond
```

Read each arrow from the child to the parent. `TrainingSecond` has two parents. The diagram does not show which one is asked first. The code does.

```python
class Training:
    def label(self):
        return "TEST " + super().label()

class TrainingSecond(Training, Second):
    pass

print(TrainingSecond().label())
print([c.__name__ for c in TrainingSecond.__mro__])
```

```text
TEST B
['TrainingSecond', 'Training', 'Second', 'Passenger', 'object']
```

Start just after `Training` in the printed order. `Second` defines the zone but has no `label` of its own. The search reaches `Passenger.label`, which reads `self.zone` on the very same object. That gives us B. Back in `Training`, Anna adds TEST.

🤔 **Predict first.** Swap the bases: `class Swapped(Second, Training)`. Which label do you get?

```python
class Swapped(Second, Training):
    pass

print([c.__name__ for c in Swapped.__mro__])
print(Swapped().label())
```

```text
['Swapped', 'Second', 'Passenger', 'Training', 'object']
B
```

<details markdown="1">
<summary>Check yourself</summary>

Just “B”. Now `Passenger` comes before `Training`. Its `label` answers and does not call `super()`, so nobody asks `Training`.

</details>

## Training alone

```python
Training().label()
```

```text
AttributeError: 'super' object has no attribute 'label'
```

A class like `Training` is a [mixin](pattern_02_mixin.md): it adds a piece of behaviour and needs another class next to it.

## When to avoid two parents

- **Both parents hold data and have their own `__init__`.** It is easy to skip one of them.
- **You need only one combination.** Write a function that adds TEST to a label, or use [composition](pattern_03_composition.md).

## Check your understanding

<details markdown="1">
<summary>Why does <code>Training</code> stand on the left in <code>TrainingSecond</code>?</summary>

It must be asked first to add its word, and then pass the question on. Classes that wrap others go to the left of the class they wrap.

</details>

<details markdown="1">
<summary>What will Python say about <code>class Broken(Passenger, Second)</code>?</summary>

`TypeError`: it cannot build a consistent order. You ask for the parent before its own child, and the MRO always puts a child first.

</details>


## Two ticks on a napkin

“I checked both boats,” Anna said. “Two people in each, just as we agreed.”

Maksym turned the napkin towards her. The first boat listed 1 and 2. The second listed 2 and 4.

“Where’s card 3?”

“Four seats, four entries …” Her pencil brushed his hand and stopped. “I was about to tick both boxes and hand you this report. What did I actually check?”

**Cover the boat on the right.** Can you spot the problem from the left boat alone? Uncover both. What would you check if the queue was 1, 2, 3, 4?

<details>
<summary>A hint from Maksym</summary>

“Imagine they’re cinema tickets. I tear off the stub as you walk in. How many stubs from ticket 2 can I have?”

</details>

“One. Give me the whole queue. I’ll check how many times each card appears across both boats. If anyone’s still waiting, I’ll include that list too.”

“You’ve just stated an **invariant**. It’s a condition that must hold after each boarding operation. A boat can check its own capacity. The coordinator can check all the lists.”

```python
from collections import Counter

queue = [1, 2, 3, 4]
left, right = [1, 2], [2, 4]
print(Counter(queue) - Counter(left + right))  # Counter({3: 1})
print(Counter(left + right) - Counter(queue))  # Counter({2: 1})
```

**Try it at the café.** One courier lists orders 11 and 12, the other lists 12 and 14. Order 13 is still at the till. What would you correct if each order from 11 to 14 must be with one courier or still at the till?

[Check Anna’s two lists](../04c_manifest.ipynb) · [Who gets the last seats?](../04e_boarding_rules.ipynb)

**Change one requirement.** Add a class `Third` with zone C and a training version of it. How many methods do you write?

[Mixin: trace a night surcharge](pattern_02_mixin.md) · [Inheritance and polymorphism](../03_inheritance_polymorphism.ipynb) · [All patterns](index.md)
