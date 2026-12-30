---
title: "Template method pattern in Python with an abstract base class"
description: "The template method pattern in Python: a base class fixes the order of steps, subclasses fill in one step, abc catches a forgotten method early."
---

# Template method — share the order of operations

Maksym enters −2 km on two slips. The courier rejects the distance. Pickup accepts it and prints a zero fee. “I checked the fare,” Anna says. “I forgot that both slips have to go through the same distance check.” In [the delivery report](../03b_polymorphism.ipynb), each delivery supplied a price. Here Anna tries putting the check before that step.

**In short.** In the **template method** pattern the base class writes the sequence of steps and leaves one or more of them empty. Subclasses fill in the empty steps and do not touch the sequence.

## The naive attempt: two similar methods

```python
class Courier:
    def quote(self, km):
        if km < 0:
            raise ValueError("distance cannot be negative")
        return f"Courier: {8 * km} UAH"

class Taxi:
    def quote(self, km):
        return f"Taxi: {40 + 12 * km} UAH"

print(Taxi().quote(-3))
```

```text
Taxi: 4 UAH
```

A ride of minus three kilometres for four hryvnias. The check was forgotten in the copy. What is the same in both methods? Check, calculate, format. What differs? One formula and one name.

## Follow the decision

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    Quote["quote(km)<br>base class"] --> Validate["check the distance"]
    Validate --> Cost["cost(km)<br>empty step"]
    Cost --> Format["format the text"]
    Courier["Courier: 8 * km"] -.-> Cost
    Taxi["Taxi: 40 + 12 * km"] -.-> Cost
    class Quote decision
    class Validate,Format step
    class Cost warning
    class Courier,Taxi success
```

```python
from abc import ABC, abstractmethod

class Delivery(ABC):
    name = "Delivery"

    def quote(self, km):
        if km < 0:
            raise ValueError("distance cannot be negative")
        return f"{self.name}: {self.cost(km)} UAH"

    @abstractmethod
    def cost(self, km):
        """Return the price in hryvnias."""

class Courier(Delivery):
    name = "Courier"

    def cost(self, km):
        return 8 * km

class Taxi(Delivery):
    name = "Taxi"

    def cost(self, km):
        return 40 + 12 * km

for option in (Courier(), Taxi()):
    print(option.quote(3))
Taxi().quote(-3)
```

```text
Courier: 24 UAH
Taxi: 76 UAH
ValueError: distance cannot be negative
```

`quote` is the template. It calls `self.cost`, and Python finds the version of the object’s own class.

## Forget a step

🤔 **Predict first.** Anna adds `Drone` and forgets `cost`. When will she find out?

```python
class Drone(Delivery):
    name = "Drone"

Drone()
```

<details markdown="1">
<summary>Check yourself</summary>

```text
TypeError: Can't instantiate abstract class Drone without an implementation for abstract method 'cost'
```

At once, when the object is created. Without `ABC` the program would run until the first guest asked for a drone.

</details>

## Optional steps

Not every step has to be abstract. A step with a sensible default is often called a **hook**:

```python
class PoliteDelivery(Delivery):
    def quote(self, km):
        return super().quote(km) + self.note()

    def note(self):
        return ""

class Pickup(PoliteDelivery):
    name = "Pickup"

    def cost(self, km):
        return 0

    def note(self):
        return ", see you at the counter"

print(Pickup().quote(2))
```

```text
Pickup: 0 UAH, see you at the counter
```

`super().quote(km)` extends the template and keeps its check. If a subclass replaces `quote` completely, the check disappears with it.

## Template method or strategy?

| | Template method | [Strategy](pattern_03_strategy.md) |
|---|---|---|
| what varies | a step inside a sequence | the whole rule |
| connected by | inheritance | an argument |
| chosen | when the class is written | for each call or object |

If there is only one empty step and no shared state, a function with a parameter is simpler than a hierarchy.

## Check your understanding

<details markdown="1">
<summary>Who calls <code>cost</code>: you or the base class?</summary>

The base class. Your subclass supplies the step and waits to be called. Test frameworks and web frameworks work the same way.

</details>

<details markdown="1">
<summary>A subclass returns <code>"free"</code> from <code>cost</code>. What breaks?</summary>

This `quote` would print “free UAH”. Code that adds prices would fail. A subclass has to keep the promise of the base class: the same arguments and the same kind of result.

</details>

**Change one requirement.** Add a maximum distance that is different for each option. Is it a new step or a class attribute?

## Which buttons should Iryna see?

“Each subclass works out its fare,” Anna says. “So how did I offer Iryna a drone when I can’t even create one?”

Picture three cards at the till. A bike costs 25 hryvnias, a locker costs 15, and the drone still has an abstract method. Predict two counts for the screen, one for registered classes and one for available options.

<details markdown="1">
<summary>Maksym hands back last night’s report</summary>

“When you count entries in a directory, how many constructors do you call?”

“None. Three classes registered, two I can instantiate. Even if I teach the class itself to answer `len`, I have to decide which list it counts.”

</details>

Now add free pickup. Why would filtering for a nonzero price hide a valid choice? Check your answer in [abstract classes](../08a_abstract_classes.ipynb) and [metaclasses](../08b_metaclasses.ipynb).


[Analytics template: a shared filter](pattern_template_method_analytics.md) · [Inheritance and polymorphism](../03_inheritance_polymorphism.ipynb) · [All patterns](index.md)
