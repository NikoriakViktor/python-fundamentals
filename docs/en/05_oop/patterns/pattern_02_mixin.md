---
title: "Mixin in Python: how super() and the MRO work together"
description: "What a mixin is in Python: add a night surcharge to several classes, read the method resolution order and see why the mixin goes first."
---

# Mixin — trace a night surcharge

In [the night fare lesson](../03c_mro.ipynb), Anna added 30%. Here Iryna wants to try a flat 15 UAH instead. Maksym writes out a three-kilometre courier trip. At 8 UAH per kilometre the trip costs 24, so the total should be 39. Try the taxi next. Which part of that calculation stays the same?

A **mixin** adds a behaviour that several classes can share. Here it needs to find the original fare, so Anna puts it before the class that supplies the price.

## The naive attempt: a copy in each class

```python
class Courier:
    def cost(self, km):
        return km * 8

class Taxi:
    def cost(self, km):
        return 40 + km * 12

class NightCourier(Courier):
    def cost(self, km):
        return super().cost(km) + 15

class NightTaxi(Taxi):
    def cost(self, km):
        return super().cost(km) + 15

print(NightCourier().cost(3), NightTaxi().cost(3))
```

```text
39 91
```

The answers are right. The surcharge is written twice, and a third kind of delivery will bring a third copy. The two methods are identical except for the parent. What if the parent did not have to be known in advance?

## Follow the decision

```mermaid
classDiagram
    class NightMixin {
        <<mixin>>
        +cost(km) super + 15
    }
    class Courier {
        +cost(km)
    }
    class Taxi {
        +cost(km)
    }
    NightMixin <|-- NightCourier
    Courier <|-- NightCourier
    NightMixin <|-- NightTaxi
    Taxi <|-- NightTaxi
```

```python
class NightMixin:
    def cost(self, km):
        return super().cost(km) + 15

class NightCourier(NightMixin, Courier):
    pass

class NightTaxi(NightMixin, Taxi):
    pass

print(NightCourier().cost(3), NightTaxi().cost(3))
```

```text
39 91
```

`NightMixin` has no parent with a `cost` method. How can `super().cost(km)` work?

## The method resolution order

Inside `NightMixin`, `super().cost(km)` searches for the first implementation of `cost` after `NightMixin` in the actual object’s **method resolution order** (MRO). Read both lists below.

```python
print([c.__name__ for c in NightCourier.__mro__])
print([c.__name__ for c in NightTaxi.__mro__])
```

```text
['NightCourier', 'NightMixin', 'Courier', 'object']
['NightTaxi', 'NightMixin', 'Taxi', 'object']
```

After `NightMixin` comes `Courier` in one line and `Taxi` in the other. The same code continues in different places.

## The order of parents matters

🤔 **Predict first.** Anna writes the parents the other way round. What does a three-kilometre night delivery cost?

```python
class WrongNight(Courier, NightMixin):
    pass

print(WrongNight().cost(3))
```

<details markdown="1">
<summary>Check yourself</summary>

```text
24
```

Python finds `Courier.cost` first. It does not call `super()`, so the search ends there and the surcharge disappears. There is no error, only a lower price.

</details>

Alone, a mixin has nobody to pass the call to:

```python
NightMixin().cost(3)
```

```text
AttributeError: 'super' object has no attribute 'cost'
```

## Two mixins together

```python
class FragileMixin:
    def cost(self, km):
        return super().cost(km) * 2

class A(FragileMixin, NightMixin, Courier):
    pass

class B(NightMixin, FragileMixin, Courier):
    pass

print(A().cost(3), B().cost(3))
```

```text
78 63
```

In `A` the surcharge is doubled too: `(24 + 15) * 2`. In `B` it is not: `24 * 2 + 15`. Iryna has to decide which is right. The order of parents only carries out her decision.

## Mixin or composition?

| Choose | When |
|---|---|
| a mixin | the ability is chosen when you write the class and never changes |
| [composition](pattern_03_composition.md) | the ability is chosen for each object, or while the program runs |

Django uses mixins widely: `class NoteList(LoginRequiredMixin, ListView)`. The rule is the same, the mixin on the left.

## Check your understanding

<details markdown="1">
<summary>What happens if a mixin forgets <code>super()</code>?</summary>

The chain ends with it. The price of the delivery itself is lost, and only the mixin’s own value remains.

</details>

<details markdown="1">
<summary>Why should a mixin keep the signature <code>cost(self, km)</code>?</summary>

It does not know who comes next. Every class in the line has to accept the same arguments.

</details>

**Change one requirement.** The surcharge becomes 30 percent. How many classes do you change?

[Composition: combine delivery and discounts](pattern_03_composition.md) · [Inheritance and polymorphism](../03_inheritance_polymorphism.ipynb) · [All patterns](index.md)
