---
title: "Python iterator: __iter__, __next__ and a peekable example"
description: "How a Python iterator works: iterable vs iterator, __iter__ and __next__, StopIteration, why a second loop is empty, and how to peek at the next item."
---

# Iterator — preview a shift log

Iryna adds up the payments of a shift. Before she takes the next one, she wants to see it. “Can you look at the next payment without losing it from the total?” asks Maksym.

**In short.** An **iterable** is something you can walk through: it has `__iter__`. An **iterator** is the bookmark that remembers where you are: it has `__next__`. A `for` loop asks the iterable for an iterator and calls `next` until `StopIteration`.

## The naive attempt: look with `next`

```python
payments = iter([45, 70, 20])
print("next payment:", next(payments))
print("total:", sum(payments))
```

```text
next payment: 45
total: 90
```

The total should be 135. Looking at the payment consumed it: an iterator only moves forward. A list would allow `payments[0]`, but the log may come from a file or a network, and then there is no index.

## What `for` really does

```python
log = [45, 70]
bookmark = iter(log)
print(next(bookmark), next(bookmark))
next(bookmark)
```

```text
45 70
StopIteration
```

`for` does the same and treats `StopIteration` as “finished”.

🤔 **Predict first.** What do the two lines print?

```python
bookmark = iter(log)
print(list(log), list(log))
print(list(bookmark), list(bookmark))
```

<details markdown="1">
<summary>Check yourself</summary>

```text
[45, 70] [45, 70]
[45, 70] []
```

The list gives a new bookmark each time. An iterator *is* the bookmark, and after the first pass it stands at the end. Files, generators, `map` and `zip` behave like the second line. This is a common reason for “my loop runs only once”.

</details>

## Follow the decision

`Peekable` wraps any iterator and keeps one item in a buffer:

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    Log["log: 45, 70, 20"] --> Buffer["buffer<br>at most one item"]
    Buffer -->|"peek(): look"| Preview["45, stays"]
    Buffer -->|"next(): take"| Consumer["45, removed"]
    class Log step
    class Buffer warning
    class Preview decision
    class Consumer success
```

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

payments = Peekable([45, 70, 20])
print("next payment:", payments.peek(), payments.peek())
print("total:", sum(payments))
```

```text
next payment: 45 45
total: 135
```

The buffer is a list, so the class can tell “nothing stored” from “the stored item is `None`”. `__iter__` returns `self`, because an iterator is its own bookmark. That is all `sum` and `for` need.

## The short way: a generator

For your own iterable you rarely write `__next__` by hand. A method with `yield` creates a new iterator on every call:

```python
class ShiftLog:
    def __init__(self, lines):
        self.lines = lines

    def __iter__(self):
        for line in self.lines:
            yield int(line)

shift = ShiftLog(["45", "70", "20"])
print(sum(shift), max(shift))
```

```text
135 70
```

`ShiftLog` can be walked through twice. `Peekable` cannot.

| | Iterable | Iterator |
|---|---|---|
| method | `__iter__` | `__next__` and `__iter__` |
| second pass | starts again | empty |
| example | `list`, `dict`, `ShiftLog` | file, generator, `zip`, `Peekable` |

## Check your understanding

<details markdown="1">
<summary>What does <code>peek</code> do at the end of the log?</summary>

`next(self.rows)` raises `StopIteration`. For a caller that expects an empty log, an argument such as `peek(default=None)` is more convenient.

</details>

<details markdown="1">
<summary>Why does an iterator need less memory than a list?</summary>

It holds a position, not all the items. It can read a file larger than the memory line by line.

</details>

**Change one requirement.** Add `peek(default)`. How will you tell “no default was given” from “the default is `None`”?

[Container: browse a menu twice](pattern_05_container.md) · [Iterators and generators](../../03_functions/07_iterators_generators.ipynb) · [All patterns](index.md)
