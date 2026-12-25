# Iterator — preview a shift log

Can Iryna inspect the next payment without losing it from the total?

## Follow the decision

Peekable buffers one row on demand. A separate list tracks whether the buffer is full, so even None can be a valid cached value.

```mermaid
flowchart TD
ShiftLog --> Cursor
Cursor --> Buffer
Buffer --> Preview
Buffer --> Consumer
```

## Run the example

```python
class Peekable:
    def __init__(self, rows):
        self.rows, self.buffer = iter(rows), []
    def peek(self):
        if not self.buffer:
            self.buffer.append(next(self.rows))
        return self.buffer[0]
    def __iter__(self):
        return self
    def __next__(self):
        return self.buffer.pop() if self.buffer else next(self.rows)

log = Peekable([45, 70])
assert log.peek() == log.peek() == 45
assert sum(log) == 115
```

## Change one requirement

Call peek after exhaustion. Should the caller catch StopIteration or should the interface offer a default?

[Container — browse a menu twice](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/pattern_05_container/) · [All patterns](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/)
