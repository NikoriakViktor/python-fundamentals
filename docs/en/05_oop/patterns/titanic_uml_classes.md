---
title: "UML class diagram and Python code: a passenger manifest"
description: "Read a UML class diagram next to Python code: a manifest that holds passengers, refuses duplicate numbers and shows aggregation and multiplicity."
---

# Passenger objects and a manifest

Maksym handed Anna a card marked “7, Anna”.

“Have I given you this number twice?”

“How would I know? You’re holding the other cards.”

He slid the pile across the table. She found another seven.

“Now I can tell. Give me the whole list and I’ll check each new number before I add it.”

In [the Titanic lab](../02_survival.ipynb), Anna needed the whole list to calculate a rate. Here she needs it to spot duplicates. We’ve made up the numbers for this exercise. The book’s CSV has no passenger ID column.

**In short.** An object should check what it can see. A passenger sees one person. Only the **manifest** sees all the numbers, so the rule “no duplicates” belongs there. A UML class diagram shows this division before you read the code.

## The naive attempt: a plain list

```python
from dataclasses import dataclass

@dataclass
class Passenger:
    number: int
    name: str

people = [Passenger(7, "Anna")]
people.append(Passenger(7, "Anna"))
print(len(people))
```

```text
2
```

The list did its job: it accepts everything. And `Passenger` cannot help, because it does not know about the others.

## Follow the decision

```mermaid
classDiagram
class Manifest {
    -dict people
    +add(passenger)
    +count() int
}
class Passenger {
    +int number
    +str name
}
Manifest "1" o-- "*" Passenger : holds
```

How to read it: the empty diamond stands next to the whole. `1` and `*` mean that one manifest holds any number of passengers. A plus marks what others may use, and a minus marks an internal detail.

```python
class Manifest:
    def __init__(self):
        self._people = {}

    def add(self, passenger):
        if passenger.number in self._people:
            raise ValueError(f"number {passenger.number} is already on the list")
        self._people[passenger.number] = passenger

    def count(self):
        return len(self._people)

book = Manifest()
book.add(Passenger(7, "Anna"))
book.add(Passenger(8, "Taras"))
print(book.count())
book.add(Passenger(7, "Maria"))
```

```text
2
ValueError: number 7 is already on the list
```

🤔 **Predict first.** After this error, who has number 7: Anna or Maria?

```python
print(book._people[7].name, book.count())
```

```text
Anna 2
```

<details markdown="1">
<summary>Check yourself</summary>

Anna. The check runs before the change. Without it, `self._people[7] = …` would silently replace the first passenger.

</details>

## From the diagram to the code

| In the diagram | In the code |
|---|---|
| a box with a name | `class` |
| `+int number` | a public attribute |
| `-dict people` | `self._people`, internal by agreement |
| `o--` with `*` | a dictionary or a list of objects |
| `+add(passenger)` | a method |

The empty diamond is *aggregation*: a passenger exists without the manifest. A filled diamond would be *composition*: the part does not outlive the whole. Python does not check the difference. The diagram tells people about it.

## When a class is not needed

If you only need to remove duplicates once, `{p.number: p for p in people}` is enough. Notice that it keeps the *last* record, not the first.

## Check your understanding

<details markdown="1">
<summary>Why a dictionary and not a list inside the manifest?</summary>

The question is “is this number here?” A dictionary answers it without looking through all the passengers.

</details>

<details markdown="1">
<summary>The same person came with two different numbers. Will the manifest notice?</summary>

No. It compares numbers only. A rule about people needs other data, and somebody has to decide which records mean the same person.

</details>

**Change one requirement.** Add `remove(number)`. What should it do with a number that is not on the list?

[Passenger inheritance and lookup order](titanic_uml_inheritance.md) · [UML for Python developers](https://nikoriak.dev/python-architecture-patterns/en/foundations/uml/) · [All patterns](index.md)
