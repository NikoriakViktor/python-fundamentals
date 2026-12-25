---
title: "Design patterns in Python: where to start"
description: "What a design pattern is and when you need one: a Python example that turns if/elif into a dictionary of functions, and a table from problem to pattern."
---

# Choosing a design pattern

[Українська](../../05_oop/design_patterns.md) · **English**

Anna can write classes by now, but each one comes out "however it comes out". Today the dispatch office of "Smachno + Taxi" asks for a night tariff, and Anna opens the function where all the prices live together.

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

```text
100 60
```

"I will add one more `elif`," says Anna. Maksym asks: "How many times have you opened this function already? And what breaks if you slip in someone else's tariff?"

> 🤔 **Predict first:** what changes in this function with every new tariff, and what stays the same?

## Follow the decision

The formula changes. Choosing a tariff by its name stays. So each formula becomes its own function, and the choice becomes a dictionary.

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

The night tariff added one function and one dictionary entry. Nobody touched the old formulas. Maksym smiles: "You have just written a Strategy."

A **pattern** is a name for a solution that keeps coming back. It is not a library or ready-made code. It is an agreement about roles: who knows what, and what can be replaced. The name helps twice: a colleague understands your idea from one word, and you know the price in advance.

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
