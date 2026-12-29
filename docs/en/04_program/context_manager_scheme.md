---
title: "How the Python with statement works when an error happens"
description: "Python first calls __enter__, then runs the body of with, and then always calls __exit__, which decides whether an exception goes further."
---

# How the Python `with` statement works when an error happens

**In short.** Python first calls `__enter__`, then runs the body of `with`, and then always calls `__exit__`. If an exception happened in the body, `__exit__` receives it and decides whether it goes further.

When Anna wrote her first `__exit__` method, she got lost in the order of events. Who calls `__enter__`? When does `__exit__` run? And why does an exception sometimes go further and sometimes disappear? Maksym drew this diagram for her.

> 🧭 **Interactive diagram:** [The life of a with block](https://nikoriak.dev/python-fundamentals/en/interactive/flow_04_program_with.html). It shows the same sequence, and you can go through it step by step. There are three scenarios: "Success", "Body fails" and "Entry fails". In the last one the block never starts, so there is no call to `__exit__`.

What exactly does Python do when it sees `with manager as resource:`? And at which point is it decided whether an exception goes further or is suppressed? The diagram answers these questions step by step. The code for each step is in the chapter [Python context manager: `with`, `__enter__`, `__exit__`](07_context_managers.ipynb).

## A visual model of how `with` runs

```mermaid
flowchart TD
    A[Start] --> B[Evaluate the expression]
    B --> C[manager = expression]

    C --> D["Call manager.__enter__"]
    D --> E["resource = the result of enter"]

    E --> F[Run the body of with]

    F --> G{Was there an exception?}

    G -- no --> H["manager.__exit__ without an error"]
    G -- yes --> I["manager.__exit__ with the error"]

    I --> J{Did exit return True?}

    J -- yes --> K[The exception is suppressed]
    J -- no --> L[The exception goes further]

    H --> M[End]
    K --> M
    L --> M

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class A,B,C,D,E,F,M step;
    class G,J decision;
    class H,K success;
    class L error;
    class I warning;
```

---

## Python documentation

- [The `with` statement](https://docs.python.org/3/reference/compound_stmts.html#the-with-statement): the same steps in words, that is, `__enter__`, the body, and `__exit__` with the information about the exception.
- [With Statement Context Managers](https://docs.python.org/3/reference/datamodel.html#context-managers): what `True` or `False` returned from `__exit__` means.
- [`contextlib`](https://docs.python.org/3/library/contextlib.html): ready-made managers from the standard library, including `suppress` (the branch "The exception is suppressed").

## Next

This is an extra page for the chapter about context managers. Next in the menu is [the practice for this part](../practice/04_program/index.md): seven notebooks with automatic checks, from modules to types. After it the story moves on to classes. Anna already has tests, but the data and the rules of the service still live apart, and anyone can add an order to the list and go around the rules. That is the chapter [Python class vs function: where to keep the state](../05_oop/01b_delivery_service.ipynb).

[Compare the two implementations](context_manager_pattern.md) · [Run the lesson](07_context_managers.ipynb) · [Українська](https://nikoriak.dev/python-fundamentals/04_program/context_manager_scheme/)
