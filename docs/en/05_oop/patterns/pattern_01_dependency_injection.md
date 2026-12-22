# Dependency injection — test an SMS gateway offline

How can Anna prove that the correct message would be sent without contacting a customer?

## Follow the decision

Pass a gateway into the notifier. A test double can record calls locally. The test checks the request that reached the gateway. Delivery confirmation would need a separate integration test.

```mermaid
flowchart TD
Notifier --> Gateway
Test --> Recorder
Recorder --> Calls
```

## Run the example

```python
class RecordingGateway:
    def __init__(self):
        self.calls = []
    def send(self, text):
        self.calls.append(text)

def notify(gateway, number):
    gateway.send(f"Order {number} ready")

fake = RecordingGateway()
notify(fake, 7)
assert fake.calls == ["Order 7 ready"]
```

## Change one requirement

Make send raise an exception. Should the order remain ready if its notification failed?

[Service and aggregate — dispatch a paid order](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/pattern_02_service_aggregate/) · [All patterns](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/)
