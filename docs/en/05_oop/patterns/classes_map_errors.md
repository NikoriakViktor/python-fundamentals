---
title: "Python exception hierarchy, Mock, threads and coroutines"
description: "The Python exception hierarchy in diagrams: what except Exception misses, KeyError and LookupError, raise from; plus Mock, Thread, Lock, Future, coroutines."
---

# Python exception hierarchy, `Mock`, threads and coroutines

**In short.** All Python exceptions inherit from `BaseException`, and ordinary errors inherit from its child `Exception`. This is why `except Exception` catches `ValueError` and `KeyError` but not Ctrl+C (`KeyboardInterrupt`). Catch the narrowest class that you can handle.

The night report of the dispatch office did not fail. It just silently skipped half of the orders, because somebody had written `except Exception: pass`. Maksym asks Anna to draw what exactly was hiding behind this word.

> **The main question of this chapter:** how does the class of an error, of a test double or of a thread tell us what to do with it?

> Python classes from the inside, chapter 7 of 7 · 🔴 Advanced · previous: [iterators, generators and context managers](classes_map_behavior.md) · [all patterns](index.md)

The notation of the diagrams is the same as in [the chapter on data](classes_map_data.md).

---

## 1. The exception hierarchy: what `except Exception` catches

🤔 **Predict first:** will `except Exception` catch Ctrl+C?

**The main branches of exceptions**

```mermaid
classDiagram
    direction BT
    class BaseException {
        +args
        +#95;#95;cause#95;#95;
        +add_note(s)
    }
    class Exception
    class KeyboardInterrupt
    class GeneratorExit
    class SystemExit
    BaseException <|-- Exception
    BaseException <|-- KeyboardInterrupt
    BaseException <|-- GeneratorExit
    BaseException <|-- SystemExit
```

**Errors of data and access**

```mermaid
classDiagram
    direction BT
    class Exception
    class ValueError
    class TypeError
    class LookupError
    class KeyError
    class IndexError
    class AttributeError
    class EmptyError {
        data structures
    }
    Exception <|-- ValueError
    Exception <|-- TypeError
    Exception <|-- LookupError
    LookupError <|-- KeyError
    LookupError <|-- IndexError
    LookupError <|-- EmptyError
    Exception <|-- AttributeError
```

**Calculation, execution and input/output**

```mermaid
classDiagram
    direction BT
    class Exception
    class ArithmeticError
    class ZeroDivisionError
    class StopIteration {
        +value
    }
    class NotImplementedError
    class RuntimeError
    class OSError
    class ConnectionError
    class FileNotFoundError
    Exception <|-- ArithmeticError
    ArithmeticError <|-- ZeroDivisionError
    Exception <|-- StopIteration
    Exception <|-- RuntimeError
    RuntimeError <|-- NotImplementedError
    Exception <|-- OSError
    OSError <|-- ConnectionError
    OSError <|-- FileNotFoundError
```

| Fact | Check | Consequence |
|---|---|---|
| `KeyError` is a `LookupError` | `KeyError.__mro__` → `KeyError, LookupError, Exception, BaseException, object` | `except LookupError` catches `KeyError`, `IndexError` and our `EmptyError` |
| `KeyboardInterrupt` and `GeneratorExit` are **not** `Exception` | `KeyboardInterrupt.__mro__` → `KeyboardInterrupt, BaseException, object` | `except Exception` does not prevent stopping the program with Ctrl+C and closing a generator |
| a chain of causes | `raise ValueError("no such district") from e` | `e.__cause__` → `KeyError('x')`; the traceback shows **both** errors |

**The rule:** catch the narrowest exception that you can handle. `except Exception:` belongs only at the border of the program (a log + an answer to the user).

---

## 2. `Mock` in tests, threads, `Future` and coroutines

**Testing**

```mermaid
classDiagram
    direction BT
    class TestCase {
        <<unittest>>
        +setUp() / tearDown()
        +setUpClass()$
        +assertEqual(a, b)
        +assertRaises(exc)
    }
    class Mock {
        <<unittest.mock>>
        +return_value
        +side_effect
        +call_count
        +assert_called_once_with(...)
    }
```

**Threads and a pool of workers**

```mermaid
classDiagram
    direction BT
    class Thread {
        <<threading>>
        +start()
        +join()
    }
    class Lock {
        <<threading>>
        +acquire() / release()
        with lock
    }
    class ThreadPoolExecutor {
        <<concurrent.futures>>
        +submit(fn, *args) Future
        +map(fn, items)
    }
    class Future {
        +result() value
        +done() bool
    }
    ThreadPoolExecutor ..> Future : submit returns
    Thread ..> Lock : shared data
```

**Asynchronous execution**

```mermaid
classDiagram
    direction BT
    class coroutine {
        async def ...
        +send() / close()
    }
    class Task {
        <<asyncio>>
        a wrapper of a coroutine in the event loop
    }
    Task o-- coroutine : runs
```

| Class | Example | Result | Explanation |
|---|---|---|---|
| `Mock` | `mk.send("+380", "text")`; `mk.send.assert_called_once_with("+380", "text")` | no error; `call_count == 1` | any attribute of a `Mock` is a `Mock` too; it records the calls |
| `Thread` + `Lock` | 4 threads × 10,000 times `with lock: total += 1` | `40000` | without a `Lock` some of the additions can be lost |
| `ThreadPoolExecutor` | `ex.submit(pow, 2, 10).result()`; `list(ex.map(abs, [-1, -2]))` | `1024 [1, 2]` | `submit` returns a `Future` at once, a "receipt" for a future result |
| a coroutine | `type(cook("tea", 0))` | `coroutine` | the call of an `async def` does **not** run the code, it only creates an object |
| `Task` | `asyncio.create_task(cook("borshch", 0.01))`; `gather(...)` | `['borshch', 'tea']` | a `Task` puts a coroutine in the event loop, and it runs concurrently |

**A coroutine is similar to a generator:** both pause (`yield` / `await`) and have `send`/`close`. The difference is who "drives" them: a generator is driven by your `for`, a coroutine by the event loop of `asyncio`.

---

## 3. A summary: one question for every class

| Question | How to check it | What it gives |
|---|---|---|
| What is my class? | `type(x)` | which diagram of these chapters to read |
| Whom does it inherit from? | `type(x).__mro__` | where the methods will be looked up |
| Which promise does it keep? | `isinstance(x, collections.abc.Iterator)` and so on | whether we can walk through it twice, whether it has `len`, whether we can change it |
| Is it mutable? | whether it has methods that return `None` (`append`, `sort`, `add`) | whether we can put it in a `set` or use it as a key of a `dict` |
| What lies in the class, and what in the object? | `vars(type(x))`, `vars(x)` | where the descriptors are and where the data is |

---

## 🧭 Check your understanding

<details markdown="1">
<summary>Why does <code>EmptyError</code> inherit from <code>LookupError</code> and not from <code>Exception</code>?</summary>

An empty structure is a failed search for an element. Code that already catches `LookupError` for lists and dictionaries will catch it too.

</details>

<details markdown="1">
<summary>Why write <code>raise ValueError(...) from e</code>?</summary>

The user gets a clear error, and the traceback keeps the real cause. Without `from e` the link between the two errors is not stated directly.

</details>

<details markdown="1">
<summary>A test with <code>Mock</code> passed, although the name of the gateway method has a typo. How is this possible?</summary>

Any attribute of a `Mock` is a `Mock` too, so it will accept a name that does not exist. `Mock(spec=Gateway)` allows only real methods.

</details>

<details markdown="1">
<summary>Anna called <code>cook("borshch", 1)</code>, and nothing happened. Why?</summary>

The call of an `async def` only creates a coroutine. It is run by `await`, `asyncio.run` or `asyncio.create_task`.

</details>

## Practice

- [Exceptions, files, tests](../../practice/04_program/index.md): a narrow `except`, your own exceptions and pytest.
- [Patterns](../../practice/05_oop/07_patterns.ipynb): exercises where the classes of this map work together.

## Python documentation

- [The exception hierarchy](https://docs.python.org/3/builtins/exceptions.html#exception-hierarchy): the full tree in one place.
- [`unittest.mock`](https://docs.python.org/3/library/unittest.mock.html): `spec`, `side_effect` and checks of calls.
- [`concurrent.futures`](https://docs.python.org/3/library/concurrent.futures.html): pools and `Future`.

## Next

**Growth point.** The ready classes of Python are now on the map, but Anna's own classes are not: how many of them are there, who holds whom, and why exactly so? The first diagram is made from other people's data, not from the cafe: [passenger objects and a manifest](titanic_uml_classes.md). All the roles of classes together are in [the list of patterns](index.md).

[Passenger objects and a manifest](titanic_uml_classes.md) · [Iterators, generators and context managers](classes_map_behavior.md) · [All patterns](index.md)
