---
title: "Python type and metaclass: why \"object is not callable\""
description: "Where TypeError: object is not callable comes from, what type and a metaclass are in Python, instance of vs inherits from, and how __call__ is looked up."
---

# Python `type` and metaclass: why "object is not callable"

**In short.** The error `TypeError: 'X' object is not callable` means that you put parentheses after an object whose class has no method `__call__`. A class can be called because it is itself an object of the class `type`, and `type` does have `__call__`. `type` is a metaclass: a class that creates classes.

“Try `list()`,” Maksym suggested. “It gives you an empty list. Save it as `nums = list()`. Now `nums.append(7)` adds seven. But `nums()` asks the list itself to perform a call. A list has no such operation, so you get a `TypeError`.”

“I see my mistake. I wrote `rex = Dog("Rex")` and then `rex()`. First I called the class. Then I tried to call the dog.”

Test Anna’s prediction with `callable(Dog)` and `callable(rex)`. Later she can add `__call__` to the class and compare the results.

> **The main question of this chapter:** if everything in Python is an object, whose object is the class itself?

> Python classes from the inside, chapter 3 of 7 · 🔴 Advanced · previous: [bound methods, `classmethod` and `staticmethod`](classes_model_functions.md) · [all patterns](index.md)

**From the previous chapters.**

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return '...'


class Dog(Animal):
    def speak(self):
        return 'Woof!'


rex = Dog('Rex')
```

---

## 1. What are `type` and a metaclass

```mermaid
flowchart BT
    T["type (the metaclass)"] -->|"is an instance of"| T
    I["int"] -->|"type"| T
    S["str"] -->|"type"| T
    D["Dog"] -->|"type"| T
    V["5"] -->|"type"| I
    H["'hi'"] -->|"type"| S
    R["dog1"] -->|"type"| D
```

```python
type(5)     # → int    (5 is an instance of int)
type(int)   # → type   (int is an instance of type)
type(type)  # → type   (type is an instance of itself)
```

---

## 2. From `type` to an instance: the full picture

```mermaid
flowchart TD
    T["type — the metaclass"]
    T -->|"creates the class"| I["int"]
    T -->|"creates the class"| S["str"]
    T -->|"creates the class"| D["Dog"]
    I -->|"int(...)"| V["5"]
    S -->|"str(...)"| H["'hello'"]
    D -->|"Dog(...)"| R["dog1"]
```

`type(type) is type`: `type` itself is an instance of `type`. Inheritance from `object` is a different relation. There is more about it in the next section.

---

## 3. `__class__` and `__bases__`: "is an instance of" or "inherits from"

In Python there are **two different kinds of arrows** between objects, and we must not mix them up:

| Relation | How to check it | Example |
|---|---|---|
| **is an instance of** | `x.__class__`, `type(x)`, `isinstance(x, X)` | `(540).__class__ is int` |
| **inherits from** | `X.__bases__`, `X.__mro__`, `issubclass(A, B)` | `int.__bases__ == (object,)` |

In the diagram **a solid arrow** is `__class__`, and **a dotted arrow** is `__bases__`.

**An example: an instance, a class, a base class and the metaclass.**

```mermaid
flowchart TD
    R["rex = Dog('Rex')"] -->|"#95;#95;class#95;#95;"| D["Dog"]
    D -. "#95;#95;bases#95;#95;" .-> A["Animal"]
    A -. "#95;#95;bases#95;#95;" .-> O["object"]
    D -->|"#95;#95;class#95;#95;"| T["type"]
    T -. "#95;#95;bases#95;#95;" .-> O
    O -->|"#95;#95;class#95;#95;"| T
    T -->|"#95;#95;class#95;#95;"| T
```

**The same two relations for built-in types.**

```mermaid
flowchart TD
    V["540"] -->|"#95;#95;class#95;#95;"| I["int"]
    B["True"] -->|"#95;#95;class#95;#95;"| BC["bool"]
    BC -. "#95;#95;bases#95;#95;" .-> I
    I -. "#95;#95;bases#95;#95;" .-> O["object"]
    I -->|"#95;#95;class#95;#95;"| T["type"]
```

| Instance | Exact class | Base class |
|---|---|---|
| `'Podil'` | `str` | `object` |
| `[540, 320]` | `list` | `object` |
| `(1, 2)` | `tuple` | `object` |

> To keep the diagram light, the arrows `__class__ → type` are not shown for all classes.
> Classes with the usual metaclass (`bool`, `tuple` and `Animal` too) have `type(C) is type`. With a metaclass of your own the exact type of a class can be different.

**A paradox that we simply have to remember:**

```python
type(type) is type          # True — type is an instance of itself
type(object) is type        # True — object is an instance of type
type.__bases__ == (object,) # True — and type inherits from object
object.__bases__ == ()      # True — object has no parents
```

---

## 4. Why `list()` works and `nums()` is "object is not callable"

Why does `list((540, 320))` work while `nums()` gives an error? Why does `list.mro()` work while `nums.mro()` does not?

```python
nums = [540, 320]

print(list((540, 320)))     # [540, 320]
print(list.mro())           # [<class 'list'>, <class 'object'>]
print(list.__name__)        # list

nums()          # TypeError: 'list' object is not callable
nums.mro()      # AttributeError: 'list' object has no attribute 'mro'
nums.__name__   # AttributeError: 'list' object has no attribute '__name__'
```

### The main thing: `list` does NOT inherit from `type`

```python
print(list.__mro__)            # (<class 'list'>, <class 'object'>)   ← type is NOT here
print(issubclass(list, type))  # False
print(type(list))              # <class 'type'>                       ← list — an INSTANCE of type
print(isinstance(list, type))  # True
```

`list` gets `__call__`, `mro` and `__name__` not through inheritance (the dotted `__bases__`) but because **`list` itself is an object of the class `type`** (the solid arrow `__class__`). For an object Python looks for methods in **its class**. And the class of the object `list` is `type`.

It is the same rule as for `nums`, just one floor higher:

| Object | Its class `type(object)` | Where the methods of the object are looked up |
|---|---|---|
| `nums` | `list` | `list.__mro__` = `list → object` → there are `append`, `sort`... |
| `list` | `type` | `type.__mro__` = `type → object` → there are `__call__`, `mro`, `__name__`... |

### Two lookup chains

**1. An instance of a list:**

```mermaid
flowchart TD
    N["nums"] -->|"type(nums)"| L["list<br/>append, sort, pop present"]
    L -. "the base class" .-> O["object"]
    L --> A["nums.append(4) — works"]
    O --> E["nums(...) — TypeError<br/>there is no #95;#95;call#95;#95; method"]
```

**2. The class list itself:**

```mermaid
flowchart TD
    L["list"] -->|"type(list)"| T["type<br/>#95;#95;call#95;#95;, mro"]
    T -. "the base class" .-> O["object"]
    T --> R["type.#95;#95;call#95;#95;(list, (540, 320))"]
    R --> N["#95;#95;new#95;#95; → #95;#95;init#95;#95;"]
    N --> V["[540, 320]"]
```

### What exactly happens in `list((540, 320))`

```python
# what you write:
nums2 = list((540, 320))

# what Python does: it looks for __call__ in type(list), not in list:
nums2 = type(list).__call__(list, (540, 320))   # type(list) is type
#   inside type.__call__:
#     obj = list.__new__(list, (540, 320))      # an empty []
#     list.__init__(obj, (540, 320))            # fills it → [540, 320]
#     return obj
```

---

## 5. The method `__call__`: how Python runs `X(...)`

When you write `X(...)`, Python turns not to `X` itself but to **its class**: "Can you call objects like this one?" In other words, it looks for `__call__` in `type(X)`.

**Three steps that Python takes for `X(...)`:**

1. Take the class of the object: `type(X)`.
2. Look for `__call__` along the chain `type(X).__mro__`. It does **not** look in `X.__dict__`.
3. Found → run `type(X).__call__(X, ...)`. Not found → `TypeError: '<class>' object is not callable`.

Let us compare the class `str` and the string `city`:

```python
city = "Podil"

str("Kyiv")   # ✅ 'Kyiv'
city()        # ❌ TypeError: 'str' object is not callable
```

| | `str` | `city` |
|---|---|---|
| What is it? | a class | a string, an instance of `str` |
| `type(...)` | `type` | `str` |
| Where does Python look for `__call__`? | `type → object` | `str → object` |
| Is `__call__` there? | ✅ yes, `type.__call__` | ❌ no |
| Can we call it `(...)`? | ✅ `str("Kyiv")` | ❌ `city()` → `TypeError` |
| `callable(...)` | `True` | `False` |

It does not matter what `X` is: a class, a function or an ordinary object. What matters is whether **its class** can call:

| `X` | `type(X)` | `__call__` in `type(X)`? | `X(...)` |
|---|---|---|---|
| `str`, `list`, `Dog` | `type` | ✅ `type.__call__` | ✅ creates an instance |
| `apply_discount` | `function` | ✅ `function.__call__` | ✅ runs the body of the function |
| `rex.speak` | `method` | ✅ `method.__call__` | ✅ calls `Dog.speak(rex)` |
| `city`, `nums`, `540` | `str`, `list`, `int` | ❌ | ❌ `TypeError` |
| `rex` | `Dog` | ❌ as long as `Dog` has no `def __call__` | ❌ `TypeError` |

We can **check without calling** with the function `callable()`:

```python
print(callable(str))       # True  — type has __call__
print(callable("Podil"))   # False: str has no __call__
print(callable(len))       # True
print(callable(rex))       # False — as long as Dog has no __call__
```

`callable(X)` answers only one question: "does the class of `X` have a method `__call__`?" The call itself can still fail, for example because of wrong arguments.

**Check yourself.**

```python
class River:
    pass

river = River()
river()        # will it work??
```

1. Yes, because `River` is a class.
2. No, because `River` (and `object`) has no `__call__`.
3. Yes, because `type(River)` is `type`.

<details markdown="1">
<summary>Answer</summary>

**2.** We call `river`, so Python looks in `type(river)` = `River` → `object`. There is no `__call__` there, so we get `TypeError: 'River' object is not callable`.

Options 1 and 3 describe the call of **the class** `River()`: its class is `type`, and `type` does have `__call__`. This is why `River()` works and `river()` does not. `callable(River)` → `True`, `callable(river)` → `False`.

</details>

### A check: let us add `__call__` to our own class

```python
class Dog(Animal):
    def __call__(self):              # now INSTANCES of Dog can be called
        return f'{self.name}: Woof!'

rex = Dog('Rex')
print(rex())                # Rex: Woof!   Dog.__call__ works, because type(rex) is Dog
print(Dog('Bobik').name)    # Bobik        Dog(...) still goes through type.__call__
```

`Dog.__call__` affects `rex()` but **not** `Dog(...)`. The creation of an object is controlled by the class of the class, that is, by `type`.

One more detail: for `(...)` Python takes `__call__` **from the class** and does not look in the `__dict__` of the object itself:

```python
cat = Animal('Murka')
cat.__call__ = lambda: 'meow'   # we put it in cat.__dict__
cat.__call__()                 # 'meow': an ordinary attribute lookup finds it
cat()                          # TypeError: 'Animal' object is not callable
```

### A summary in three lines

```text
nums.append(4)   →  look in type(nums) = list  → list → object
list(...)        →  look in type(list) = type  → type → object     (not inheritance but "is an instance of")
rex()            →  look in type(rex)  = Dog   → Dog → Animal → object
```

In the [full class browser](https://nikoriak.dev/python-fundamentals/interactive/classes_object_map.html) (in Ukrainian) you can click any class and see both chains for it.

---

## 🧭 Check your understanding

<details markdown="1">
<summary><code>type.__bases__</code> is <code>(object,)</code>, and <code>type(object)</code> is <code>type</code>. Is this not a vicious circle?</summary>

No, because these are two different relations. `type` **inherits** from `object`, and `object` **is an instance** of `type`. A circle appears only when we mix up the arrows.

</details>

<details markdown="1">
<summary>Why does <code>list.mro()</code> work while <code>[1, 2].mro()</code> does not?</summary>

The methods of an object are looked up in its class. The class of the object `list` is `type`, and `mro` is there. The class of the object `[1, 2]` is `list`, and neither `list` nor `object` has a method `mro`.

</details>

<details markdown="1">
<summary>The class <code>Dog</code> now has <code>__call__</code>. Will the creation of <code>Dog('Bobik')</code> change?</summary>

No. `Dog.__call__` works on instances. The call of the class `Dog` itself is handled by `type.__call__`.

</details>

<details markdown="1">
<summary><code>callable(x)</code> returned <code>True</code>. Does this guarantee that <code>x()</code> will work?</summary>

No. It only says that the class of `x` has `__call__`. The call can fail because of the arguments or an error inside.

</details>

## Practice

- [Inheritance and polymorphism](../../practice/05_oop/03_inheritance_polymorphism.ipynb): base classes and overridden methods with automatic checks.
- [Python metaclass explained: `type` and `__init_subclass__`](../08b_metaclasses.ipynb): the same `type`, but now as a tool.

## Python documentation

- [The class `type`](https://docs.python.org/3/builtins/functions.html#type): one argument returns the class, three arguments create a new one.
- [`object.__call__`](https://docs.python.org/3/reference/datamodel.html#object.__call__): what `x(...)` means.

## Next

**Growth point.** The call of a class is received by `type.__call__`, and then `__new__` and `__init__` do their work. But `Dog` has no `__init__` of its own, it belongs to `Animal`, and `__new__` lies in `object`. In what order does Python walk through these classes, and when does the simple picture of the search lie: [`__new__` vs `__init__` and MRO](classes_model_lifecycle.md).

[`__new__` vs `__init__` and MRO](classes_model_lifecycle.md) · [Bound methods, `classmethod` and `staticmethod`](classes_model_functions.md) · [All patterns](index.md)
