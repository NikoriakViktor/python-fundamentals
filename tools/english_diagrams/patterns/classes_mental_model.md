# How an instance finds a method

When Anna calls front.close(), where does Python find close and who receives the call?

## Follow the decision

The function lives on the class. Access through an instance binds that instance to the function. Both tills use the same function with different receivers.

```mermaid
flowchart TD
Front --> Shift
Kitchen --> Shift
Shift --> CloseMethod
```

## Run the example

```python
class Shift:
    def close(self):
        self.closed = True

a, b = Shift(), Shift()
assert a.close.__func__ is b.close.__func__
assert a.close.__self__ is a
a.close()
assert "closed" not in vars(b)
```

## Change one requirement

Call Shift.close(b) directly. Compare vars(a) and vars(b). Why would a static method be awkward here?

[Factory method — construct an order from text](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/pattern_01_factory_method/) · [All patterns](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/)
