---
title: "Dependency injection in Python: a simple example with tests"
description: "Dependency injection in Python without a framework: pass the SMS gateway as an argument, replace it with a fake or Mock in tests, know when to stop."
---

# Dependency injection — test an SMS gateway offline

When an order is ready, the café sends an SMS. Anna writes a test, runs it five times and gets five messages on her own phone, each of them paid for. “How can you prove that the correct message would be sent, without sending it?” asks Maksym.

**In short.** **Dependency injection** means that a function or an object *receives* what it needs instead of creating it. In Python an argument is enough. The program passes the real gateway, the test passes a fake one.

## The naive attempt: create it inside

```python
class SmsGateway:
    def send(self, phone, text):
        raise ConnectionError("no network in this example")

def notify(phone, number):
    gateway = SmsGateway()
    gateway.send(phone, f"Order {number} is ready")

notify("+380000000000", 7)
```

```text
ConnectionError: no network in this example
```

`notify` has made two decisions: *what* to send and *through whom*. The test is interested only in the first, and cannot get to it without the second.

## Follow the decision

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    Program["program"] -->|SmsGateway| Notify["notify(gateway, ...)"]
    Test["test"] -->|FakeGateway| Notify
    Notify --> Send["gateway.send(...)"]
    class Program,Test decision
    class Notify step
    class Send success
```

```python
class FakeGateway:
    def __init__(self):
        self.sent = []

    def send(self, phone, text):
        self.sent.append((phone, text))

def notify(gateway, phone, number):
    gateway.send(phone, f"Order {number} is ready")

fake = FakeGateway()
notify(fake, "+380000000000", 7)
print(fake.sent)
```

```text
[('+380000000000', 'Order 7 is ready')]
```

`FakeGateway` has no common parent with the real one. It only has a method `send` with the same arguments. The test looks into the list: no network, no bill.

## What if the gateway fails?

A real network fails sometimes. Without injection such a moment is hard to reproduce. With it, one more small class is enough:

```python
class BrokenGateway:
    def send(self, phone, text):
        raise ConnectionError

def notify_safely(gateway, phone, number):
    try:
        gateway.send(phone, f"Order {number} is ready")
    except ConnectionError:
        return False
    return True

print(notify_safely(fake, "+380000000000", 7), notify_safely(BrokenGateway(), "+380000000000", 7))
```

```text
True False
```

The order stays ready even if the message was not sent. Now that is a decision with a test, not an accident.

## A ready-made fake: `Mock`

```python
from unittest.mock import Mock

gateway = Mock()
notify(gateway, "+380000000000", 7)
gateway.send.assert_called_once_with("+380000000000", "Order 7 is ready")
print(gateway.send.call_count)
```

```text
1
```

🤔 **Predict first.** `notify` has a typo and calls `gateway.sned(...)`. Will an ordinary `Mock()` complain?

<details markdown="1">
<summary>Check yourself</summary>

Not by itself. `Mock` accepts any method name. Only the check of `gateway.send` afterwards would fail. Give it the real class, and a wrong name fails at once:

```python
strict = Mock(spec=SmsGateway)
strict.sned("+380000000000", "Order 7 is ready")
```

```text
AttributeError: Mock object has no attribute 'sned'
```

</details>

## Inject into an object

If several methods need the gateway, pass it once:

```python
class Notifier:
    def __init__(self, gateway):
        self.gateway = gateway

    def ready(self, phone, number):
        self.gateway.send(phone, f"Order {number} is ready")

    def delayed(self, phone, number, minutes):
        self.gateway.send(phone, f"Order {number}: {minutes} more minutes")

fake = FakeGateway()
Notifier(fake).delayed("+380000000000", 7, 10)
print(fake.sent[0][1])
```

```text
Order 7: 10 more minutes
```

The real gateway is then created in one place, where the program starts. Frameworks can do the passing for you: in FastAPI you write `Depends(...)`. The idea is the same.

## What to inject and what not

| Inject | Leave inside |
|---|---|
| network, database, files | pure calculations |
| current time, random numbers | `len`, `sorted`, formatting |
| paid or slow services | constants that never vary |

A fake proves that your code *asked* for the right message. Whether the operator delivers it needs a separate check with the real service.

## Check your understanding

<details markdown="1">
<summary>Is a framework necessary?</summary>

No. An argument of a function or of `__init__` is dependency injection.

</details>

<details markdown="1">
<summary>A function calls <code>datetime.now()</code> inside. What makes it hard to test?</summary>

The result depends on the moment of the run. Pass the time as an argument, and the test can choose it.

</details>

**Change one requirement.** Send the same message by email too. Does `notify` need to know?

[Service and aggregate: dispatch a paid order](pattern_02_service_aggregate.md) · [Testing with pytest](../../04_program/09_pytest.ipynb) · [All patterns](index.md)
