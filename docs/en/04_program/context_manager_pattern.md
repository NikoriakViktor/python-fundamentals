---
title: "Python context manager class: __enter__ and __exit__"
description: "For a class to work with with, it needs two methods: __enter__ returns the object for as, and __exit__ cleans up and receives the data about the exception."
---

# Python context manager class: `__enter__` and `__exit__`

**In short.** For a class to work with `with`, it needs two methods: `__enter__` returns the object for `as`, and `__exit__` cleans up and receives the data about the exception. If `__exit__` returns `True`, the exception is suppressed.

Anna wants to reuse the “all or nothing” code from the [context managers chapter](07_context_managers.ipynb) when she imports a file. “What should survive after the block ends?” asks Maksym.

The answer differs from resource to resource. A list should keep its changes on success and forget them on failure. A file should be closed in both cases. The **pattern** is the same: put the promise about the end next to the beginning, and let `with` keep it.

## The naive version and its hole

🤔 **Predict first:** the second payment is damaged. Is the file closed after this function fails?

```python
from pathlib import Path
from tempfile import TemporaryDirectory

folder = TemporaryDirectory()
path = Path(folder.name) / "orders.txt"
path.write_text("45\nbad\n", encoding="utf-8")

opened = []

def total_naive(path):
    source = path.open(encoding="utf-8")
    opened.append(source)
    total = sum(int(row) for row in source)
    source.close()
    return total

try:
    total_naive(path)
except ValueError as error:
    print("ValueError:", error)
print("closed:", opened[0].closed)
opened[0].close()
```

```text
ValueError: invalid literal for int() with base 10: 'bad\n'
closed: False
```

The line with `close()` was never reached. `try` / `finally` would repair it, but every function that opens a file would have to repeat it, and one of them will forget.

## Two methods make a promise

An object works with `with` if its class has two methods:

- `__enter__` prepares the resource. What it returns goes into the name after `as`.
- `__exit__` runs on every way out of the block and receives information about the error, or three `None` values.

```mermaid
sequenceDiagram
    participant C as Your code
    participant M as Manager
    C->>M: with DataLoader(path) as rows
    M-->>C: #95;#95;enter#95;#95; returns the stream
    C->>C: the body of the block
    alt no exception
        C->>M: #95;#95;exit#95;#95;(None, None, None)
    else ValueError
        C->>M: #95;#95;exit#95;#95;(ValueError, error, traceback)
    end
    M-->>C: the stream is closed
```

```python
class DataLoader:
    def __init__(self, path):
        self.path = path

    def __enter__(self):
        self.source = self.path.open(encoding="utf-8")
        return self.source

    def __exit__(self, kind, error, traceback):
        self.source.close()
        print("closed, error:", kind.__name__ if kind else None)
        return False


try:
    with DataLoader(path) as rows:
        total = sum(int(row) for row in rows)
except ValueError as error:
    print("ValueError:", error)
print("closed:", rows.closed)
```

```text
closed, error: ValueError
ValueError: invalid literal for int() with base 10: 'bad\n'
closed: True
```

The order of the lines matters: first the clean-up, then the exception goes on to the caller. `return False` means “I did not handle the error”. Return `True` only if swallowing it is the purpose of the class, otherwise a damaged payment goes unnoticed.

## The same shape, another promise

`ListTransaction` gives the block a **working copy** and decides at the end what to do with it.

```python
class ListTransaction:
    def __init__(self, original):
        self.original = original

    def __enter__(self):
        self.copy = list(self.original)
        return self.copy

    def __exit__(self, kind, error, traceback):
        if kind is None:
            self.original[:] = self.copy
        return False


tray = [45]
with ListTransaction(tray) as draft:
    draft.append(55)
print("after success:", tray)

try:
    with ListTransaction(tray) as draft:
        draft.append(70)
        raise ConnectionError("the terminal went offline")
except ConnectionError as error:
    print("error:", error)
print("after failure:", tray)
```

```text
after success: [45, 55]
error: the terminal went offline
after failure: [45, 55]
```

`self.original[:] = ...` replaces the **contents** of the existing list, so everyone who holds this list sees the result. Writing `self.original = self.copy` would only move a name inside the manager.

| Decision | ListTransaction | DataLoader |
| --- | --- | --- |
| Who owns the resource? | the caller owns the list | the manager opens the file |
| What does `__enter__` return? | a working copy | an open stream |
| What happens on success? | the copy replaces the contents | the stream closes |
| What happens on failure? | the copy is forgotten | the stream closes |

🤔 **Predict first:** the copy is shallow. What happens to a nested list?

```python
tray = [["tea", 1]]
try:
    with ListTransaction(tray) as draft:
        draft[0][1] = 99
        raise ConnectionError
except ConnectionError:
    print("after failure:", tray)
```

```text
after failure: [['tea', 99]]
```

The outer list was protected, the inner one is shared by both copies. For nested data use `copy.deepcopy` or store tuples.

## The short form

For a simple pair “prepare, clean up” a generator is enough. The code before `yield` is `__enter__`, the code after it is `__exit__`:

```python
from contextlib import contextmanager

@contextmanager
def transaction(original):
    copy = list(original)
    yield copy
    original[:] = copy


tray = [45]
with transaction(tray) as draft:
    draft.append(55)
print(tray)

try:
    with transaction(tray) as draft:
        draft.append(70)
        raise ConnectionError
except ConnectionError:
    print(tray)
folder.cleanup()
```

```text
[45, 55]
[45, 55]
```

An error in the block is raised at the `yield`, so the last line is skipped, and that is the rollback. If something must run in both cases, such as closing a file, put `yield` inside `try` / `finally`.

## When a class is worth it

For ordinary file reading `path.open()` is already a context manager, so `with path.open() as rows:` does everything `DataLoader` does. Your own manager earns its place when it holds a rule you would otherwise repeat: commit or roll back, take and release a lock, switch a setting and restore it, start and stop a timer.

You will meet the pattern in `with lock:`, in `with session.begin():` in SQLAlchemy and in `with transaction.atomic():` in Django.

## 🧭 Check your understanding

<details markdown="1">
<summary>If <code>open</code> fails inside <code>__enter__</code>, does <code>__exit__</code> run?</summary>

No. The block was never entered, so there is nothing to leave. If `__enter__` takes two resources and the second fails, it must release the first one itself.
</details>

<details markdown="1">
<summary>What changes if <code>__exit__</code> returns True?</summary>

The exception disappears, and the program continues after the block as if all were well. `contextlib.suppress` does this on purpose for the types you name.
</details>

<details markdown="1">
<summary>Can one manager object be used in two blocks?</summary>

It depends on the class. Here each `__enter__` prepares a new resource, so one block after another works, but nesting the same object would overwrite `self.copy`. Creating a new manager for each block is the safe habit.
</details>

## Python documentation

- [contextlib](https://docs.python.org/3/library/contextlib.html): `contextmanager`, `suppress`, `closing`
- [With statement context managers](https://docs.python.org/3/reference/datamodel.html#context-managers): the protocol itself

[Follow the execution paths](context_manager_scheme.md) · [All patterns](../05_oop/patterns/index.md)
