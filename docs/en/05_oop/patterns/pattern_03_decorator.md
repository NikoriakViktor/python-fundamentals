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
