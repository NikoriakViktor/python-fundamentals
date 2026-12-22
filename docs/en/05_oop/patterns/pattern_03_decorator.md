# Decorator — record a successful quote

Where can Anna record the result without teaching every pricing function about logs?

## Follow the decision

A wrapper forwards the call and returns its result. Logging after the call records only completed quotes. The position of the logging statement defines what an event means.

```mermaid
flowchart TD
Caller --> Wrapper
Wrapper --> Quote
Quote -->|result| Wrapper
Wrapper --> Log
```

## Run the example

```python
from functools import wraps
events = []
def record(fn):
    @wraps(fn)
    def run(*args, **kwargs):
        result = fn(*args, **kwargs)
        events.append(result)
        return result
    return run

@record
def quote(km):
    return 8 * km

assert quote(km=2) == 16 and events == [16]
```

## Change one requirement

Raise an error for negative distance. Would an audit of attempted calls require a different wrapper?

[Pipeline — why step order matters](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/pattern_04_pipeline/) · [All patterns](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/)

## From a wrapper to web middleware

Iryna wants every request logged, including rejected ones. “If the permission check stops a request, which layers still see it?” Maksym asks. Trace the calls before reading the assertions.

Every layer accepts a request and returns a response. An object with `__call__` can occupy the same position as a function. Composition decides the order. A decorator adds behaviour around the next call. A chain of responsibility lets a handler stop the request early. The integers below stand in for responses.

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
assert app({"allowed": True}) == 200
assert events == ["log in", "timer in", "view", "timer out", "log out"]
events.clear()
assert app({"allowed": False}) == 403
assert events == ["log in", "log out"]
```

**Change one thing.** Move gate outside log. Which rejected requests disappear from the log?

Django’s synchronous middleware receives get_response and builds a callable that takes a request and returns an HttpResponse. In FastAPI, a pure ASGI middleware wraps an ASGI application. Both expose `async __call__(scope, receive, send)`. The response travels through send, so observing the status means wrapping send and inspecting the http.response.start message. Treat non-HTTP scopes separately. Revisit this after [asyncio](../../07_concurrency/06_asyncio.ipynb).
