---
title: "Design patterns in Python: where to start"
description: "What a design pattern is and when you need one: a Python example that turns if/elif into a dictionary of functions, and a table from problem to pattern."
---

# Choosing a design pattern

[Українська](../../05_oop/design_patterns.md) · **English**

## Two vouchers for one dinner

Anna had picked a table by the window at Smachno. When Maksym reached for the bill, she put her hand over his.

“Remember who asked whom out?”

“I do. I was checking whether we could still afford pie.”

Iryna put two vouchers on the table. One took 10 hryvnias off the bill. The other took 10% off, rounding the discount down to a whole hryvnia. They could use one.

“Either will do,” said Anna. “I tried both yesterday on a hundred. You pay ninety.”

Maksym unfolded the bill for two. It came to 200 hryvnias.

**Choose a voucher before running the code.** How much would you pay with each?

```python
def fixed(amount):
    return min(10, amount)

def tenth(amount):
    return amount // 10

for bill in (100, 200):
    print(bill - fixed(bill), bill - tenth(bill))
```

```text
90 90
190 180
```

Anna slid the percentage voucher towards Iryna.

“I know which is better tonight. But yesterday both checks passed. If I’d wired both buttons to the same discount, I wouldn’t even have noticed. **What did I actually test?**”

Find another amount that would hide the mistake and one that would expose it.

<details markdown="1">
<summary>Maksym slides the menu over</summary>

“Add one hryvnia to a hundred. A tenth rounded down is still ten. Now add ten instead. Which part of the calculation would change if Iryna brought in a 15% voucher tomorrow?”

</details>

“I tested one point where the rules agree. I’ll keep subtraction at the till and pass in the rule separately. Each function will return **the discount amount**. Then the till always knows what to do with that number.”

“That’s called a **strategy**. A plain Python function can be a strategy.”

```python
def due(amount, discount):
    return amount - discount(amount)

assert due(101, fixed) == due(101, tenth) == 91
assert due(110, fixed) == 100
assert due(110, tenth) == 99
assert due(200, tenth) == 180
```

Anna paid and put her phone face down.

“So, what about that pie?”

“Already ordered. One slice and two forks.”

## A different job for the same idea

The next day, Smachno + Taxi asked for a night rate. The same five kilometres should cost one and a half times the regular distance fare. The partner still charges a flat 60 hryvnias.

Anna opened the old code. Try separating the choice of tariff from the calculation before reading her version.

```python
def cost(kind, km):
    if kind == "distance":
        return 40 + 12 * km
    elif kind == "partner":
        return 60
    else:
        raise ValueError(f"unknown tariff: {kind}")

print(cost("distance", 5), cost("partner", 5))
```

“Here the function returns **the full fare**. If I pass it to `due`, the till will subtract the fare as a discount. I’ll give tariffs their own dictionary.”

```python
def by_distance(km):
    return 40 + 12 * km

def partner(km):
    return 60

def night(km):
    return by_distance(km) * 1.5

TARIFFS = {"distance": by_distance, "partner": partner, "night": night}

print(TARIFFS["distance"](5), TARIFFS["partner"](5), TARIFFS["night"](5))
```

```text
100 60 150.0
```

Anna added the night formula and registered it under `night`. A **pattern** names a way to solve a problem that you can recognise in a different setting. Here the recurring idea is choosing among functions that agree on what their result means.

Just then Iryna sent a photo of an empty printer tray. [How do you issue another copy when dinner is already paid for?](patterns/solid_principles.md)

## From a problem to a pattern

Look for your problem on the left, not for a nice name on the right.

| What hurts | Pattern | In this book | Full chapter |
|---|---|---|---|
| `if/elif` chooses a formula | Strategy | [choose a discount](patterns/pattern_03_strategy.md) | [Strategy](https://nikoriak.dev/python-architecture-patterns/en/behavioral/strategy/) |
| every method checks a status | State | [state machine](patterns/pattern_01_state_machine.md) | [State](https://nikoriak.dev/python-architecture-patterns/en/behavioral/state/) |
| ten places build an object from raw text | Factory Method | [factory method](patterns/pattern_01_factory_method.md) | [Factory Method](https://nikoriak.dev/python-architecture-patterns/en/creational/factory_method/) |
| a function needs a log, a cache or a check | Decorator | [decorator](patterns/pattern_03_decorator.md) | [Decorator](https://nikoriak.dev/python-architecture-patterns/en/structural/decorator/) |
| the steps keep their order, the details differ | Template Method | [template method](patterns/pattern_01_template_method.md) | [Template Method](https://nikoriak.dev/python-architecture-patterns/en/behavioral/template_method/) |
| one event, many reactions | Observer | [callback](patterns/pattern_01_callback.md) | [Observer](https://nikoriak.dev/python-architecture-patterns/en/behavioral/observer/) |
| a complex system needs a simple entrance | Facade | [facade](patterns/pattern_01_facade.md) | [Facade](https://nikoriak.dev/python-architecture-patterns/en/structural/facade/) |
| rules are mixed with the database and SMS | ports and adapters | [dependency injection](patterns/pattern_01_dependency_injection.md) | [Clean architecture](https://nikoriak.dev/python-architecture-patterns/en/foundations/clean_architecture/) |

If no row looks like your code, you do not need a pattern yet. A plain function is better than the right pattern without a problem.

## The full story is a separate book

The material of this page has grown into the book [**Architecture and Patterns in Python**](https://nikoriak.dev/python-architecture-patterns/en/). There the same service, "Smachno + Taxi", goes from one tangled function to clear layers:

- [clean architecture](https://nikoriak.dev/python-architecture-patterns/en/foundations/clean_architecture/), [UML](https://nikoriak.dev/python-architecture-patterns/en/foundations/uml/) and [SOLID](https://nikoriak.dev/python-architecture-patterns/en/foundations/solid/) with code;
- all 23 GoF patterns: [creational](https://nikoriak.dev/python-architecture-patterns/en/creational/), [structural](https://nikoriak.dev/python-architecture-patterns/en/structural/) and [behavioral](https://nikoriak.dev/python-architecture-patterns/en/behavioral/);
- [architecture patterns](https://nikoriak.dev/python-architecture-patterns/en/architecture/): Repository, Unit of Work, events;
- [refactoring the service step by step](https://nikoriak.dev/python-architecture-patterns/en/refactoring/smachno_taxi/) and [how to choose a pattern](https://nikoriak.dev/python-architecture-patterns/en/choosing/how_to_choose/).

## Check your understanding

<details markdown="1">
<summary>Why is a dictionary of functions easier to extend than <code>if/elif</code>?</summary>

A new tariff adds a function and a dictionary entry. The code of the old tariffs does not change, so it is harder to break it by accident.

</details>

<details markdown="1">
<summary>What happens if you ask for a tariff that is not in the dictionary?</summary>

`TARIFFS["weekend"]` raises `KeyError`. The old function gave a clear message, so a real program should bring that check back.

</details>

<details markdown="1">
<summary>When is <code>if/elif</code> better than Strategy?</summary>

When there are two options and they rarely change. Then the whole choice is visible in one place.

</details>

## Next

Practise with [pattern exercises](../practice/05_oop/07_patterns.ipynb), or open the [patterns by problem](patterns/index.md). The Python documentation explains [functions as values](https://docs.python.org/3/howto/functional.html).
