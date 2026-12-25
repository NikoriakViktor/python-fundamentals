---
title: "Decorator pattern in Python: functions, @wraps and middleware"
description: "The decorator pattern in Python with examples: log a call without touching the function, keep its name with functools.wraps, and grow into web middleware."
---

# Decorator — record a successful quote

Iryna wants to know which delivery quotes the program gave today. There are three pricing functions, and next month there will be five. “Will you write the same log line in each of them?” asks Maksym.

**In short.** A **decorator** is a function that takes a function and returns a new one with extra behaviour around the call. The original code does not change.

## The naive attempt: a log line in every function

```python
events = []

def courier(km):
    result = 40 + 8 * km
    events.append(("courier", result))
    return result

def taxi(km):
    return 60 + 12 * km

print(courier(2), taxi(2))
print(events)
```

```text
56 84
[('courier', 56)]
```

The taxi quote is missing from the log, and nothing warned Anna. The log line must be repeated everywhere, and one day somebody forgets it.

## Follow the decision

A wrapper forwards the call and returns its result. The place of the log line decides what an event means: after the call, it records only completed quotes.

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

        Caller["caller"] --> Wrapper["run()"]
        Wrapper -->|1| Quote["original function"]
        Quote -->|2: result| Wrapper
        Wrapper -->|3| Log["events"]
        class Caller,Quote step
        class Wrapper warning
        class Log success
```

```python
from functools import wraps

events = []

def record(fn):
    @wraps(fn)
    def run(*args, **kwargs):
        result = fn(*args, **kwargs)
        events.append((fn.__name__, result))
        return result
    return run

@record
def courier(km):
    return 40 + 8 * km

@record
def taxi(km):
    if km < 0:
        raise ValueError("km must not be negative")
    return 60 + 12 * km

print(courier(2), taxi(km=2))
print(events)
```

```text
56 84
[('courier', 56), ('taxi', 84)]
```

`@record` above `def taxi` means the same as `taxi = record(taxi)`. The name `taxi` now points to the wrapper.

🤔 **Predict first.** The next call is `taxi(-1)`. Will the log get a third event?

```python
try:
    taxi(-1)
except ValueError as error:
    print("ValueError:", error)
print(len(events))
```

```text
ValueError: km must not be negative
2
```

<details markdown="1">
<summary>Check yourself</summary>

No. The exception leaves `run` before the line with `append`. To record attempts as well, write an event before the call, or use `try` and `finally`.

</details>

## Why `@wraps` matters

Without it the wrapper keeps its own name, and every log and error message talks about `run`:

```python
def bare(fn):
    def run(*args, **kwargs):
        return fn(*args, **kwargs)
    return run

@bare
def pickup(km):
    return 0

print(pickup.__name__, courier.__name__)
```

```text
run courier
```

## From a wrapper to web middleware

Iryna wants every request logged, including rejected ones. “If the permission check stops a request, which layers still see it?” Maksym asks. Trace the calls before reading the output.

Every layer accepts a request and returns a response. An object with `__call__` can take the same place as a function. Composition decides the order. A decorator adds behaviour around the next call. A chain of responsibility lets a handler stop the request early. The integers below stand in for responses.

```python
events = []

class Layer:
    def __init__(self, name, inner):
        self.name = name
        self.inner = inner

    def __call__(self, request):
        events.append(self.name + " in")
        try:
            return self.inner(request)
        finally:
            events.append(self.name + " out")

def view(request):
    events.append("view")
    return 200

def gate(inner):
    def handle(request):
        if not request["allowed"]:
            return 403
        return inner(request)
    return handle

app = Layer("log", gate(Layer("timer", view)))
print(app({"allowed": True}), events)
events.clear()
print(app({"allowed": False}), events)
```

```text
200 ['log in', 'timer in', 'view', 'timer out', 'log out']
403 ['log in', 'log out']
```

The rejected request reached the log and stopped at the gate. Move `gate` outside `log`, and rejected requests disappear from the log.

Django’s synchronous middleware receives `get_response` and builds a callable that takes a request and returns an `HttpResponse`. In FastAPI, a pure ASGI middleware wraps an ASGI application. Both expose `async __call__(scope, receive, send)`. The response travels through `send`, so observing the status means wrapping `send` and inspecting the `http.response.start` message. Treat non-HTTP scopes separately. Come back to this after [asyncio](../../07_concurrency/06_asyncio.ipynb).

## When you do not need a decorator

- **One function needs the behaviour.** Write it inside that function.
- **The extra step changes the meaning of the result.** A discount hidden behind `@` surprises the reader. Put it in the code as a visible [pipeline](pattern_04_pipeline.md) step.

## Check your understanding

<details markdown="1">
<summary>Why does <code>run</code> accept <code>*args, **kwargs</code>?</summary>

The wrapper does not know the parameters of the function it wraps. This way `taxi(2)` and `taxi(km=2)` both work.

</details>

<details markdown="1">
<summary>What happens if <code>run</code> forgets <code>return result</code>?</summary>

The caller gets `None`. The price is calculated and logged, and then lost.

</details>

**Change one requirement.** Record how long each quote took. Which function do you change, and which ones stay as they are?

[Pipeline: why step order matters](pattern_04_pipeline.md) · [Decorators, the chapter](../../03_functions/05_decorators.ipynb) · [The Decorator pattern with objects](https://nikoriak.dev/python-architecture-patterns/en/structural/decorator/) · [All patterns](index.md)
