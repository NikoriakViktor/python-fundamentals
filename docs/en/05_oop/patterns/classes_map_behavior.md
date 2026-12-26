---
title: "Python iterators, generators and context managers"
description: "Iterator vs iterable vs generator in Python, how yield, itertools and partial work, and what a context manager guarantees in a with statement."
---

# Python iterators, generators and context managers

**In short.** An iterable (`list`, `range`) can be walked through many times, an iterator (`map`, `zip`, a file) only once. A generator is an iterator created by a function with `yield`. A context manager is an object with `__enter__` and `__exit__`: `with` guarantees that the resource is closed even after an error.

Anna adds up the values of a `map(...)`, then walks through it once more to print the lines, and sees none. This never happened with a list. "Look at what this object has promised," Maksym advises.

> **The main question of this chapter:** which three promises does an object make, "you can call me", "you can walk through me" and "you have to close me", and where can we see them?

> Python classes from the inside, chapter 6 of 7 · 🔴 Advanced · previous: [Python data types](classes_map_data.md) · [all patterns](index.md)

The notation of the diagrams (`<<abc>>`, `<|..`, `<|--`) is the same as in [the previous chapter](classes_map_data.md).

---

## 1. Callable objects: function, method, `partial`, descriptors

**Functions, methods and other callable objects**

```mermaid
classDiagram
    direction BT
    class Callable {
        <<abc>>
        +#95;#95;call#95;#95;(*args)
    }
    class function {
        +#95;#95;name#95;#95;
        +#95;#95;defaults#95;#95;
        +#95;#95;closure#95;#95;
        +#95;#95;get#95;#95;(obj) method
    }
    class method {
        bound method
        +#95;#95;self#95;#95; the object
        +#95;#95;func#95;#95; the function
    }
    class builtin_function_or_method {
        len, print, sorted
    }
    class partial {
        <<functools>>
        +func
        +args
        +keywords
    }
    class _lru_cache_wrapper {
        <<functools>>
        +cache_info()
        +cache_clear()
    }
    Callable <|.. function
    Callable <|.. method
    Callable <|.. builtin_function_or_method
    Callable <|.. partial
    Callable <|.. _lru_cache_wrapper
    function ..> method : obj.f creates
```

**Descriptors**

```mermaid
classDiagram
    direction BT
    class property {
        <<descriptor>>
        +fget / fset
        +setter(f)
    }
    class classmethod {
        <<descriptor>>
        binds cls
    }
    class staticmethod {
        <<descriptor>>
        binds nothing
    }
    class cached_property {
        <<functools descriptor>>
        calculates once
    }
```

| What | Example | Result | Explanation |
|---|---|---|---|
| a function and a built-in function | `type(fare).__name__`, `type(len).__name__` | `function`, `builtin_function_or_method` | `len` is written in C |
| a method is a bound function | `type(c.m)`, `type(C.m)` | `method`, `function` | through **the class** it is a function, through **an object** it is a method |
| what is inside a method | `c.m.__self__ is c`, `c.m.__func__ is C.m` | `True True` | a method = a function + an object |
| what lies in the class | `type(C.__dict__["cm"])`, `["sm"]`, `["p"]` | `classmethod`, `staticmethod`, `property` | decorators put **descriptors** in the class |
| `classmethod` | `C.cm()`, `c.cm()` | `'C' 'C'` | the class comes first, both through the class and through an object |
| `cached_property` | `c.heavy` twice | "calculating heavy" is printed **once** | the result is put in `c.__dict__` |
| `partial` | `night = partial(fare, per_km=18)`; `night(5)` | `130` | a function prepared in advance with some of its arguments |
| `lru_cache` | `slow(2); slow(2); slow(3)`; `slow.cache_info()` | `hits=1, misses=2` | the second call with the same argument comes from the cache |
| `functools.wraps` | `price.__name__`, `price.__wrapped__` | `price`, the original | the decorator keeps the name and the documentation |

> **The main thing:** `@property`, `@classmethod`, `@staticmethod` and `@cached_property` are **descriptors** ([a more precise picture](classes_model_lifecycle.md), `Positive` on [the descriptor page](pattern_01_descriptor.md)). This is why they behave differently through a class and through an object.

---

## 2. Iterator vs iterable vs generator: what is the difference

This is the main topic of the chapter [on iterators in depth](../../03_functions/09_iterators_advanced.ipynb). There are two protocols:

- **an iterable** (`Iterable`) is something we can walk through: it has `__iter__`, which returns an iterator (usually a new one for collections);
- **an iterator** (`Iterator`) is a "bookmark": it has `__next__`, and its `__iter__` returns **itself**. We can walk through it **once**.

**Protocols, collections and a generator**

```mermaid
classDiagram
    direction BT
    class Iterable {
        <<abc>>
        +#95;#95;iter#95;#95;() Iterator
    }
    class Iterator {
        <<abc>>
        +#95;#95;next#95;#95;() item
        +#95;#95;iter#95;#95;() self
    }
    class Generator {
        <<abc>>
        +send(value) item
        +throw(exc) item
        +close() None
    }
    class Collection {
        <<abc>>
        +#95;#95;len#95;#95;()
        +#95;#95;contains#95;#95;(x)
    }
    class list
    class range
    class dict
    class generator {
        def ... yield
        or a generator expression
    }
    Iterable <|-- Iterator
    Iterator <|-- Generator
    Iterable <|-- Collection
    Collection <|.. list
    Collection <|.. range
    Collection <|.. dict
    Generator <|.. generator
```

**Concrete iterators**

```mermaid
classDiagram
    direction BT
    class Iterator
    class list_iterator
    class enumerate
    class zip
    class map
    class filter
    Iterator <|.. list_iterator
    Iterator <|.. enumerate
    Iterator <|.. zip
    Iterator <|.. map
    Iterator <|.. filter
```

**Iterating over a list, in reverse order and over a file**

```mermaid
classDiagram
    direction BT
    class Iterator
    class list
    class list_iterator
    class list_reverseiterator
    class TextIOWrapper {
        a file: line by line
    }
    Iterator <|.. list_iterator
    Iterator <|.. list_reverseiterator
    Iterator <|.. TextIOWrapper
    list ..> list_iterator : iter(list)
```

**Who is an iterator and who is not** (by `isinstance(obj, Iterator)`):

| Object | An iterator? | What it means |
|---|---|---|
| `[]`, `range(3)`, `{}.items()` | no | we can walk through it many times |
| `iter([])`, `enumerate(...)`, `zip(...)`, `map(...)`, `filter(...)`, `reversed(...)` | yes | **single use** |
| `(x for x in ...)`, the result of calling a function with `yield` | yes | single use, and they also have `send`/`throw`/`close` |
| an open file | yes | after it is exhausted we have to move the position back (`seek(0)`), if the file supports it |

```python
it = iter([1, 2])
print(next(it), next(it), next(it, "the end"))   # 1 2 the end

m = map(str, [1, 2])
print(list(m), list(m))                          # ['1', '2'] []  ← exhausted
```

**A generator is an iterator with a state.** A function with `yield` does not run at once: the call returns an object `generator`, which passes through four states.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> GEN_CREATED : g = counter()
    GEN_CREATED --> GEN_SUSPENDED : next(g)
    GEN_SUSPENDED --> GEN_RUNNING : next(g) / g.send(x)
    GEN_RUNNING --> GEN_SUSPENDED : yield
    GEN_RUNNING --> GEN_CLOSED : return → StopIteration
    GEN_SUSPENDED --> GEN_CLOSED : g.close()
    GEN_SUSPENDED --> GEN_RUNNING : g.throw(exc)
    GEN_RUNNING --> GEN_CLOSED : an unhandled exception
```

```python
from inspect import getgeneratorstate

def counter():
    total = 0
    while True:
        got = yield total            # yield gives out total and waits for send(...)
        if got is None:
            break
        total += got
    return f"the total is {total}"

g = counter()
print(getgeneratorstate(g), next(g), g.send(10), g.send(5), getgeneratorstate(g))
try:
    g.send(None)                     # break → return → StopIteration
except StopIteration as stop:
    print("StopIteration.value =", stop.value, getgeneratorstate(g))
```

```text
GEN_CREATED 0 10 15 GEN_SUSPENDED
StopIteration.value = the total is 15 GEN_CLOSED
```

| Method of a generator | What it does | Example |
|---|---|---|
| `next(g)` | runs to the next `yield` | the first `next` always "starts the engine" of the generator |
| `g.send(x)` | passes `x` into the generator: `got = yield ...` receives `x` | `g.send(10)` → `10` |
| `g.throw(exc)` | raises an exception **inside** the generator at the place of `yield` | `g.throw(ValueError("stop"))` → `ValueError` comes out, `finally` has run |
| `g.close()` | closes it: `GeneratorExit` is raised inside, `finally` runs | after `close()` the state is `GEN_CLOSED` |
| `yield from it` | gives out all the elements of `it` in turn | `list(chain2([1], (2, 3)))` → `[1, 2, 3]` |
| `return value` | finishes; the value is in `StopIteration.value` | `"the total is 15"` |

**`itertools` is a set of ready iterators:**

| Function | Example | Result |
|---|---|---|
| `count(start, step)` + `islice` | `list(islice(count(10, 5), 3))` | `[10, 15, 20]`: it is endless, so we cut it |
| `chain(a, b)` | `list(chain([1], [2]))` | `[1, 2]` |
| `accumulate` | `list(accumulate([100, 50, 20]))` | `[100, 150, 170]`, a running total |
| `pairwise` | `list(pairwise("abc"))` | `[('a', 'b'), ('b', 'c')]` |
| `groupby` | `groupby(["Podil", "Podil", "Obolon", "Podil"])` | `Podil×2, Obolon×1, Podil×1`: it groups only **neighbors**, so sort first |
| `takewhile` / `dropwhile` | `[1, 2, 5, 1]`, the condition `x < 3` | `[1, 2]` / `[5, 1]` |
| `combinations` | `list(combinations("abc", 2))` | `[('a', 'b'), ('a', 'c'), ('b', 'c')]` |
| `zip_longest` | `zip_longest([1, 2], "a", fillvalue="-")` | `[(1, 'a'), (2, '-')]`: `zip` would cut to the shorter one |

---

## 3. Context manager and `with`: a file, `contextmanager`, `suppress`, `Lock`

```mermaid
classDiagram
    direction BT
    class AbstractContextManager {
        <<abc>>
        +#95;#95;enter#95;#95;() resource
        +#95;#95;exit#95;#95;(exc_type, exc, tb) bool
    }
    class TextIOWrapper {
        a file from open()
        +read() / readline()
        +write(s)
        +closed: bool
    }
    class StringIO {
        «a "file" in memory
        +getvalue() str
    }
    class _GeneratorContextManager {
        from @contextmanager
        the code before yield = enter
        the code after = exit
    }
    class suppress {
        swallows the given exceptions
    }
    class redirect_stdout {
        print → to another file
    }
    class Lock {
        <<threading>>
        +acquire() / release()
    }
    AbstractContextManager <|.. TextIOWrapper
    AbstractContextManager <|.. StringIO
    AbstractContextManager <|.. _GeneratorContextManager
    AbstractContextManager <|.. suppress
    AbstractContextManager <|.. redirect_stdout
    AbstractContextManager <|.. Lock
```

```python
from contextlib import contextmanager, suppress

@contextmanager
def timer(name):
    print(f"start {name}")
    try:
        yield name.upper()          # the value for `as`
    finally:
        print(f"stop {name}")       # always runs

with timer("report") as v:
    print("inside", v)

with suppress(KeyError):
    {}["missing"]
print("after suppress")
```

```text
start report
inside REPORT
stop report
after suppress
```

| Class | What `__exit__` does | Where in the book |
|---|---|---|
| a file (`open`) | closes the file; after `with` `f.closed` → `True` | files and JSON, classes |
| `@contextmanager` | runs the code after `yield` (in `finally`) | [Context managers](../../04_program/07_context_managers.ipynb) |
| `suppress(KeyError)` | returns `True` for a `KeyError`, so the exception is swallowed | context managers |
| `redirect_stdout(buf)` | returns `print` back to the console | context managers: `buf.getvalue()` → `'to the buffer\n'` |
| `Lock` | releases the lock even after an exception | concurrency |

---

## 🧭 Check your understanding

<details markdown="1">
<summary>Why can we walk through <code>range(3)</code> twice, but not through <code>map(str, [1, 2])</code>?</summary>

`range` is an iterable: every `for` gets a new iterator from it. `map` is an iterator itself and returns itself, so the second pass continues from the end.

</details>

<details markdown="1">
<summary>Why do we call <code>next(g)</code> before <code>g.send(10)</code>?</summary>

A generator that has just been created has not reached any `yield` yet, so there is nobody to receive the value. `next(g)` brings it to the first `yield`.

</details>

<details markdown="1">
<summary>Why is the code after <code>yield</code> in <code>@contextmanager</code> put in <code>finally</code>?</summary>

An exception from the block `with` is raised exactly at the place of `yield`. Without `finally` the cleanup would not run.

</details>

<details markdown="1">
<summary><code>groupby</code> returned the district "Podil" twice. Is this an error?</summary>

No, it groups only neighboring elements. Sort by the same key first.

</details>

## Practice

- [Functional Python](../../practice/03_functions/index.md): decorators, generators and `itertools` with automatic checks.
- [Programs: files and context managers](../../practice/04_program/index.md): `with` and your own managers.

## Python documentation

- [`collections.abc`](https://docs.python.org/3/library/collections.abc.html): the table of promises, which methods every protocol needs.
- [`itertools`](https://docs.python.org/3/library/itertools.html): all the ready iterators with recipes.
- [`contextlib`](https://docs.python.org/3/library/contextlib.html): `contextmanager`, `suppress`, `redirect_stdout`.

## Next

**Growth point.** `with` will close a file even after an error, but the error itself will go further. Which exception should we catch, how do we check code without a real network, and what changes when four threads touch the same object: [the exception hierarchy, `Mock` and threads](classes_map_errors.md).

[The exception hierarchy, `Mock` and threads](classes_map_errors.md) · [Python data types](classes_map_data.md) · [All patterns](index.md)
