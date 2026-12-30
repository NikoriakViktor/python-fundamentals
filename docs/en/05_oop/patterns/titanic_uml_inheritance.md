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

**Change one requirement.** Add a class `Third` with zone C and a training version of it. How many methods do you write?

[Mixin: trace a night surcharge](pattern_02_mixin.md) · [Inheritance and polymorphism](../03_inheritance_polymorphism.ipynb) · [All patterns](index.md)
