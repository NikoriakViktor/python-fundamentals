---
title: "Python data types: mutable vs immutable, dataclass"
description: "Python built-in data types in tables: mutable vs immutable, float vs Decimal, list, tuple, dict, set, defaultdict and deque, dataclass vs NamedTuple."
---

# Python data types: mutable vs immutable, collections, `dataclass`

**In short.** The immutable data types of Python are `int`, `float`, `bool`, `str`, `tuple`, `range` and `frozenset`. The mutable ones are `list`, `dict`, `set` and `deque`. Methods of mutable types change the object itself and often return `None`, while methods of immutable types return a new value.

Anna adds up two bills and gets `0.30000000000000004`. Then she sorts a list and gets `None`. There is no error in either case: the classes did exactly what they had promised.

> **The main question of this chapter:** how can we predict what will happen to the data from the class of a value?

> Python classes from the inside, chapter 5 of 7 · 🔴 Advanced · previous: [`__new__` vs `__init__` and MRO](classes_model_lifecycle.md) · [all patterns](index.md)

The previous four chapters showed **the mechanism**: the object, the class, `type`, methods, the MRO. This chapter and the next two are **a map of the concrete classes** that you work with in the book: numbers, collections, functions, iterators and generators, context managers, exceptions, classes for describing data, tests and concurrency. For every class there are its main methods and a simple example with real output (Python 3.12).

The book's own classes (`Order`, `Delivery`, `Passenger`, `Car`, `Dispatcher`…) as architectural patterns are on the `pattern_*` pages of this section. The list of them is in [the index of patterns](index.md), and SOLID is on [its own page](solid_principles.md).

How to read the diagrams of these chapters:

- `<<protocol>>` / `<<abc>>` is not a concrete class but **a promise**: "it has these methods". In Python such promises live in `collections.abc`;
- `<|..` means that a class **keeps** the promise (a check: `issubclass(list, Sequence)` → `True`);
- `<|--` is real inheritance (it is in `__mro__`).

## 1. Python built-in classes: nine families

These are groups by topic, not classes in Python. The table shows which types and tools belong to each family.

| Family | Where in the book | The main question | Examples |
|---|---|---|---|
| Numbers | first-class functions, classes | why `0.1 + 0.2 != 0.3` and what to do about it | `int`, `bool`, `float`, `Decimal` |
| Collections | first-class functions, classes, iterators, data structures | what changes in place and what returns something new | `str`, `list`, `tuple`, `range`, `dict`, `set`, `frozenset`, `Counter`, `defaultdict`, `deque` |
| Everything callable | first-class functions, classes, `@property` and dunder methods | how a function differs from a method and from `partial` | `function`, `method`, `partial`, `property`, `classmethod`, `staticmethod` |
| Iteration | iterators | why we can walk through a `map` only once, and through a `list` as often as we like | `Iterable`, `Iterator`, `Generator`, `map`, `zip`, `enumerate`, `itertools` |
| Context managers | context managers, concurrency | who guarantees that a resource is closed | a file, `contextmanager`, `Lock` |
| Exceptions | exceptions, classes, pytest | which exception to catch and why not `Exception` | `BaseException`, `Exception` |
| Describing data | first-class functions, `@property` and dunder methods, greedy algorithms | when to take `dataclass`, `NamedTuple` or `TypedDict` | `dataclass`, `NamedTuple`, `TypedDict` |
| Tests | pytest | how to check code that goes to the network | `TestCase`, `Mock` |
| Concurrency | concurrency | a thread, a pool, a coroutine: which one does what | `Thread`, `Lock`, `Future`, `coroutine`, `Task` |

---

## 2. Numeric data types: `int`, `bool`, `float`, `Decimal`

```mermaid
classDiagram
    direction BT
    class object
    class int {
        +bit_length() int
        +to_bytes(n, order) bytes
        +#95;#95;add#95;#95;(other) int
        +#95;#95;floordiv#95;#95;(other) int
        +#95;#95;mod#95;#95;(other) int
    }
    class bool {
        True == 1, False == 0
    }
    class float {
        +is_integer() bool
        +as_integer_ratio() tuple
        +#95;#95;round#95;#95;(n) float
    }
    class Decimal {
        <<decimal>>
        exact decimal arithmetic
        +quantize(exp) Decimal
    }
    object <|-- int
    int <|-- bool
    object <|-- float
    object <|-- Decimal
```

| What | Example | Result | Explanation |
|---|---|---|---|
| `bool` is a subclass of `int` | `type(True).__mro__` | `(bool, int, object)` | this is why `True + True == 2` |
| the error of `float` | `0.1 + 0.2` | `0.30000000000000004` | a binary fraction cannot write `0.1` exactly |
| exact money | `Decimal("0.1") + Decimal("0.2")` | `0.3` | `Decimal` counts in the decimal system; create it **from a string** |
| the number of bits | `(7).bit_length()` | `3` | `7 = 0b111` |
| whole or not | `3.7.is_integer()` | `False` | |
| a fraction | `(2.5).as_integer_ratio()` | `(5, 2)` | |
| banker's rounding | `round(2.5), round(3.5)` | `2 4` | `.5` is rounded to the **even** number |

**All numbers are immutable.** `x += 1` does not change the number. It binds the name `x` to an object with a new value ([labels, not boxes](classes_mental_model.md)).

---

## 3. String, list, tuple and `range`: mutable vs immutable

🤔 **Predict first:** what will `prices = [3, 1, 2].sort()` save?

```mermaid
classDiagram
    direction BT
    class Sequence {
        <<abc>>
        +#95;#95;getitem#95;#95;(i)
        +#95;#95;len#95;#95;()
        +#95;#95;contains#95;#95;(x)
        +#95;#95;iter#95;#95;()
        +index(x) int
        +count(x) int
    }
    class MutableSequence {
        <<abc>>
        +#95;#95;setitem#95;#95;(i, x)
        +append(x)
        +insert(i, x)
        +pop(i)
    }
    class str {
        immutable
        +split(sep) list
        +join(items) str
        +strip() str
        +startswith(p) bool
        +find(s) int
        +format(...) str
    }
    class tuple {
        immutable
        +count(x) int
        +index(x) int
    }
    class range {
        immutable, lazy
        +start, stop, step
    }
    class list {
        mutable
        +append(x) None
        +extend(items) None
        +sort(key) None
        +copy() list
    }
    Sequence <|-- MutableSequence
    Sequence <|.. str
    Sequence <|.. tuple
    Sequence <|.. range
    MutableSequence <|.. list
```

| Class | Example | Result | Explanation |
|---|---|---|---|
| `str` | `"a,b".split(",")`, `"-".join(["a", "b"])` | `['a', 'b'] a-b` | `split` and `join` are the reverse of each other |
| `str` | `"Podil".startswith("Po")`, `"borshch".find("s")` | `True 3` | `find` returns `-1` if there is no match (unlike `index`) |
| `list` | `[3, 1, 2].sort()` | `None` | **changes** the list in place and returns nothing |
| `list` | `sorted([3, 1, 2])` | `[1, 2, 3]` | returns a **new** list |
| `tuple` | `(1, 2, 2).count(2)` | `2` | a tuple has only two methods: `count` and `index` |
| `range` | `r = range(0, 10, 3)`; `list(r), len(r), 6 in r, r[1]` | `[0, 3, 6, 9] 4 True 3` | the numbers are not stored, they are calculated; `in` works instantly |

**`range` is a sequence, not an iterator.** `isinstance(range(3), Sequence)` → `True`, `isinstance(range(3), Iterator)` → `False`. This is why we can walk through a `range` as many times as we like (see [the next chapter](classes_map_behavior.md)).

---

## 4. Dictionaries and sets: `dict`, `set`, `Counter`, `defaultdict`, `deque`

**Dictionaries and their special kinds**

```mermaid
classDiagram
    direction BT
    class Mapping {
        <<abc>>
        +#95;#95;getitem#95;#95;(k)
        +keys() KeysView
        +items() ItemsView
        +get(k, default)
    }
    class dict {
        +setdefault(k, v)
        +pop(k)
        +update(other)
        +#95;#95;or#95;#95;(other) dict
    }
    class Counter {
        <<collections>>
        +most_common(n) list
        +#95;#95;add#95;#95;(other) Counter
    }
    class defaultdict {
        <<collections>>
        +default_factory
        +#95;#95;missing#95;#95;(k)
    }
    class OrderedDict {
        <<collections>>
        +move_to_end(k)
        +popitem(last)
    }
    Mapping <|.. dict
    dict <|-- Counter
    dict <|-- defaultdict
    dict <|-- OrderedDict
```

**Sets**

```mermaid
classDiagram
    direction BT
    class Set {
        <<abc>>
        +#95;#95;or#95;#95; union
        +#95;#95;and#95;#95; intersection
        +#95;#95;sub#95;#95; difference
    }
    class set {
        mutable, not hashable
        +add(x)
        +discard(x)
    }
    class frozenset {
        immutable, hashable
    }
    Set <|.. set
    Set <|.. frozenset
```

**A double-ended queue**

```mermaid
classDiagram
    direction BT
    class deque {
        <<collections>>
        +append(x) / appendleft(x)
        +pop() / popleft()
        +rotate(n)
        +maxlen
    }
```

| Class | Example | Result | Explanation |
|---|---|---|---|
| `dict` | `d.get("Irpin", 0)` | `0` | no `KeyError` if there is no such key |
| `dict` | `d.setdefault("Irpin", 120)` | `120` | returns the value and **adds** it if the key was not there |
| `dict` | `d \| {"Lisovyi": 70}` | a new dictionary | `\|` (Python 3.9+) merges without changing `d` |
| `dict_keys` | `ks = d.keys(); d["Obolon"] = 80; ks` | `dict_keys(['Podil', 'Obolon'])` | it is a **live window** into the dictionary, not a copy |
| `set` | `{1, 2} \| {2, 3}`, `{1, 2} & {2, 3}`, `{1, 2} - {2, 3}` | `{1, 2, 3} {2} {1}` | union, intersection, difference |
| `set` / `frozenset` | `set.__hash__`, `hash(frozenset({1}))` | `None`, a number | a `set` is mutable and cannot be a key of a dictionary; a `frozenset` can |
| `Counter` | `Counter("borshch borshch tea".split()).most_common(1)` | `[('borshch', 2)]` | frequencies in one line (data structures) |
| `defaultdict` | `dd = defaultdict(list); dd["Olia"].append("#1")` | `{'Olia': ['#1']}` | `__missing__` creates `[]` for a new key |
| `defaultdict` | `dd["missing"]` | `[]`, and the key **has appeared** | a trap: even reading creates a key |
| `OrderedDict` | `od.move_to_end("a")` | the order `['b', 'a']` | the basis of an LRU cache (data structures) |
| `deque` | `deque([1, 2, 3], maxlen=3).append(4)` | `deque([2, 3, 4], maxlen=3)` | with the limit `maxlen` old elements fall out of the other end |
| `deque` | then `.appendleft(0)`, `.popleft()`, `.rotate(1)` | `[0, 2, 3]` → `0` → `[3, 2]` | both ends in O(1), a queue (data structures) |

**`heapq` and `bisect` are not classes but functions that work on an ordinary `list`.** `heapq.heappush(h, x)` keeps a list as a heap (the minimum is in `h[0]`), and `bisect.bisect(sorted_list, x)` finds a place with binary search. In `Dispatcher` (see [the package of data structures](../../06_algorithms/17d_dispatch_package.ipynb)) they are turned into classes such as `MinHeap`: see [the facade](pattern_01_facade.md).

---

## 5. `dataclass` vs `NamedTuple` vs `TypedDict`: which one to choose

```mermaid
classDiagram
    direction BT
    class tuple
    class dict
    class Delivery_nt["Delivery(NamedTuple)"] {
        +district: str
        +fare: int = 60
        +_replace(**kw) Delivery
        +_asdict() dict
    }
    class Ride_td["Ride(TypedDict)"] {
        district: str
        km: float
        at run time it is an ordinary dict
    }
    class Item_dc["@dataclass Item"] {
        +price: int
        +dish: str
        +tags: list = field(default_factory=list)
        +#95;#95;init#95;#95; / #95;#95;repr#95;#95; / #95;#95;eq#95;#95; are generated
        +#95;#95;post_init#95;#95;() checks
    }
    tuple <|-- Delivery_nt
    dict <.. Ride_td : only a type hint
```

| | `NamedTuple` | `TypedDict` | `@dataclass` |
|---|---|---|---|
| what it is at run time | **a tuple** (`__mro__[1]` → `tuple`) | **an ordinary `dict`** (`type(ride)` → `dict`) | an ordinary class |
| does it change? | no | yes | yes; with `frozen=True` no |
| does it check types? | no | no, only for mypy | no; write the checks in `__post_init__` |
| access | `d.fare`, `d[0]` | `ride["km"]` | `item.price` |
| when to take it | a small immutable record | JSON-like dictionaries (first-class functions) | a model of the domain with behavior (`@property` and dunder methods) |

```python
from dataclasses import dataclass, field
from typing import NamedTuple

class Delivery(NamedTuple):
    district: str
    fare: int = 60

@dataclass(order=True)
class Item:
    price: int
    dish: str = field(compare=False)
    tags: list = field(default_factory=list, compare=False)

d = Delivery("Podil")
print(d, d.fare, d[0], d._replace(fare=80), d._asdict())
print(Item(95, "varenyky"), Item(95, "a") == Item(95, "b"), min(Item(95, "varenyky"), Item(20, "tea")).dish)
```

```text
Delivery(district='Podil', fare=60) 60 Podil Delivery(district='Podil', fare=80) {'district': 'Podil', 'fare': 60}
Item(price=95, dish='varenyky', tags=[]) True tea
```

**Details that break code if you do not know them:**

- `field(default_factory=list)` gives **every** object its own list. Python forbids `tags: list = []` in a dataclass: one list shared by all objects is a classic mistake.
- `@dataclass(order=True)` + `field(compare=False)`: `Item(95, "a") == Item(95, "b")` → `True`, only the price is compared.
- `@functools.total_ordering`: `__eq__` and `__lt__` are enough, and Python adds the rest (`<=`, `>`, `>=`).
- `__slots__ = ("x",)`: an object without a `__dict__` takes less memory, but `s.y = 2` → `AttributeError: 'Slot' object has no attribute 'y'`.

---

## 🧭 Check your understanding

<details markdown="1">
<summary>Why is <code>Decimal(0.1)</code> worse than <code>Decimal("0.1")</code>?</summary>

`0.1` is already a binary fraction with an error, and `Decimal` will honestly keep this error. From a string it takes exactly what is written.

</details>

<details markdown="1">
<summary>A method returned <code>None</code>. What does this most likely say about the class?</summary>

That the object is mutable and the method changed it in place: `list.sort`, `list.append`, `set.add`.

</details>

<details markdown="1">
<summary>Anna checks <code>if dd["Olia"]:</code> for a <code>defaultdict(list)</code>, and empty customers appear in the dictionary. Why?</summary>

Reading with `[]` calls `__missing__`, and it creates the key. For a check take `"Olia" in dd` or `dd.get("Olia")`.

</details>

<details markdown="1">
<summary>The price of a trip has to become a key of a dictionary. A <code>list</code>, a <code>tuple</code> or a <code>NamedTuple</code>?</summary>

A `tuple` or a `NamedTuple`: they are immutable and hashable if their elements are hashable. A `NamedTuple` also has names for its fields. A `list` cannot be a key.

</details>

## Practice

- [The basics of the language](../../practice/02_basics/index.md): lists, dictionaries and sets with automatic checks.
- [Dunder methods](../../practice/05_oop/05_dunder_methods.ipynb): `__eq__`, `__hash__` and data classes.

## Python documentation

- [Built-in types](https://docs.python.org/3/builtins/stdtypes.html): all the methods of numbers, strings and collections.
- [`collections`](https://docs.python.org/3/library/collections.html): `Counter`, `defaultdict`, `OrderedDict`, `deque`.
- [`dataclasses`](https://docs.python.org/3/library/dataclasses.html): `field`, `frozen`, `order`, `__post_init__`.

## Next

**Growth point.** The data is in its place, and we know for every class whether it changes. But a `map` is empty after the first pass, a file has to be closed, and `partial` is called as if it were a function. This is no longer about what an object stores but about what it can do: [iterators, generators and context managers](classes_map_behavior.md).

[Iterators, generators and context managers](classes_map_behavior.md) · [`__new__` vs `__init__` and MRO](classes_model_lifecycle.md) · [All patterns](index.md)
