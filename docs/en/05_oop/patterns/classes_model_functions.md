---
title: "Python bound method, lambda, classmethod and staticmethod"
description: "Function vs method in Python: what def, lambda and closures create, how a bound method remembers self, and classmethod vs staticmethod in six examples."
---

# Python bound methods, `lambda`, `classmethod` and `staticmethod`

**In short.** A function in Python is an ordinary object of the class `function`. A method is a function that lies in a class, and a bound method is a pair "function + object" that fills in `self` for you. `@classmethod` receives the class (`cls`) first, and `@staticmethod` receives nothing.

Anna saved `finish = front.close`. The till stayed open.

“But I wrote `close`.”

“You saved a phone number,” Maksym explained. “Adding parentheses places the call. The bound method already knows both the action and the recipient. Try `finish.__self__ is front`. You’ll get `True`.”

“So even if I walk into the kitchen and call `finish()`, the front till closes.”

Anna tries the same experiment with `bark = rex.speak`. Whose voice will she hear when she calls `bark()`?

> **The main question of this chapter:** what exactly does `def` create, and where does a method remember its object?

> Python classes from the inside, chapter 2 of 7 · 🟢 Beginner · previous: [Python classes, objects and `self`](classes_mental_model.md) · [all patterns](index.md)

**From the previous chapters.** The classes that all the examples stand on:

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return '...'


class Dog(Animal):
    def speak(self):
        return 'Woof!'


class Order:
    def __init__(self, number):
        self.number = number

    @classmethod
    def from_line(cls, line):
        return cls(int(line))

    @staticmethod
    def meal_type(hour):
        return 'lunch' if hour < 16 else 'dinner'


rex = Dog('Rex')
```

---

## 1. Python functions are objects

🤔 **Predict first:** can we add an attribute to a function as to an ordinary object: `apply_discount.calls = 0`?

A function (see [functions as first-class objects](../../03_functions/04_function_objects.ipynb)) is the same kind of object as `540` or `[1, 2]`. It is created by the statement `def`, and its class is `function`:

```python
def apply_discount(bill, percent=10):
    """A discount on a bill.."""
    return round(bill * (1 - percent / 100), 2)

print(type(apply_discount))          # <class 'function'>
print(type(apply_discount).__bases__) # (<class 'object'>,)
print(apply_discount.__name__)       # apply_discount
print(apply_discount.__defaults__)   # (10,)   — default values live in the object
print(apply_discount(540.0))         # 486.0   — a call = function.__call__
apply_discount.calls = 0             # a function has its own __dict__!
print(apply_discount.__dict__)       # {'calls': 0}
```

**Methods are functions that lie in a class.** When you write `rex.speak` **without parentheses**, Python takes the function from `Dog.__dict__` and wraps it together with `rex` in an object `method` (a bound method):

```python
print(type(Dog.__dict__['speak']))   # <class 'function'>  — an ordinary function lies in the class
bark = rex.speak                     # no parentheses: the method is NOT called yet
print(type(bark))                    # <class 'method'>
print(bark.__self__ is rex)          # True  — what it is bound to (the future self)
print(bark.__func__ is Dog.speak)    # True  — which function is inside
print(bark())                        # Woof!  the same as Dog.speak(rex)
print(rex.speak is rex.speak)        # False — every access creates a NEW method
```

```mermaid
flowchart TD
    def["def speak(self): ...<br>in the body of class Dog"] -- "creates" --> fn["the function speak<br>lies in Dog.#95;#95;dict#95;#95;<br>type: function"]
    rex["rex"] -- "rex.speak" --> get{"function.#95;#95;get#95;#95;(rex)"}
    fn --> get
    get --> bm["bark: bound method<br>#95;#95;func#95;#95; = Dog.speak<br>#95;#95;self#95;#95; = rex"]
    bm -- "bark()" --> call["Dog.speak(rex)<br>→ 'Woof!'"]
```

This is where `self` comes from: a bound method remembers the object (`__self__`) and passes it as the first argument.

| Object | `type(...)` | Where it comes from | Can we call it `(...)` |
|---|---|---|---|
| `apply_discount` | `function` | `def` | ✅ `function` has `__call__` |
| `lambda x: x` | `function` | `lambda` | ✅ |
| `len` | `builtin_function_or_method` | built in, written in C | ✅ |
| `Dog.speak` | `function` | `def` in the body of the class | ✅ but we have to pass `self` ourselves: `Dog.speak(rex)` |
| `rex.speak` | `method` | `function.__get__` on access through the object | ✅ `self` is filled in for us |

---

## 2. `def`, `lambda`, closures, `classmethod` and `staticmethod`: six examples

**1. `def` creates a function.** The line `def` does **not** run the body. It only creates a function object and puts a label on it:

```python
def apply_discount(bill, percent=10):   # the body does NOT run here
    """A discount on a bill.."""
    return round(bill * (1 - percent / 100), 2)

print(type(apply_discount))   # <class 'function'>  — the object already exists
print(apply_discount(540.0))  # 486.0  — the body runs only on a call
d = apply_discount            # one more label on the same object
print(d is apply_discount)    # True
```

**2. `lambda` is a function in one expression.** It creates the same kind of `function`, only without a name:

```python
half = lambda bill: bill * 0.9
print(type(half), half.__name__)  # <class 'function'> <lambda>
print(half(540))                  # 486.0
```

**3. A closure is a function created by another function.** Every call of the factory creates a **new** function with **its own** memory:

```python
def make_counter():
    count = 0
    def next_id():          # it is created EVERY TIME we call make_counter()
        nonlocal count
        count += 1
        return count
    return next_id

a = make_counter()
b = make_counter()
print(a(), a(), b())        # 1 2 1
print(a is b)               # False — two different functions
```

**4. A method is a function that lies in a class.** The body of the class runs once, and `def` puts the function in `Dog.__dict__`:

```python
class Dog(Animal):
    def speak(self):            # an ordinary function…
        return 'Woof!'

print(type(Dog.__dict__['speak']))  # <class 'function'>  …that lies in the class
rex = Dog('Rex')
print(Dog.speak(rex))   # Woof!  through the class we pass self ourselves
print(rex.speak())      # Woof!  through the object self is filled in for us
```

**5. A bound method is a method tied to an object.** `rex.speak` without parentheses is a method that already remembers `rex`:

```python
bark = rex.speak        # no parentheses, so it is NOT called yet
print(bark())           # Woof!  — self = rex
```

**6. `@classmethod` and `@staticmethod`** have a different first argument:

| Kind | First argument | Example |
|---|---|---|
| an ordinary method | `self`, the object | `order.total()` |
| `@classmethod` | `cls`, the class | `Order.from_line('7')`, an alternative constructor |
| `@staticmethod` | nothing | `Order.meal_type(12)`, a rule without the data of the object |

---

## 3. Bound method: what happens inside

| What we write | What is created | Details |
|---|---|---|
| `def f(x, k=10): ...` | a `function` with `__code__` (the recipe), `__globals__`, `__defaults__`, `__name__`, `__dict__` | `__defaults__ = (10,)` is calculated **once**, at `def`, hence the trap `def f(items=[])` |
| `lambda x: ...` | the same `function`, `__name__ == '<lambda>'` | the body reads variables **at the moment of the call** (the trap is below) |
| `make_counter()` | a new `function` with the same `__code__` but its own `__closure__` | `a.__code__ is b.__code__` → `True`; `count` lives in a cell |
| `class Dog: def speak` | the body of the class → a dictionary `ns` → `type('Dog', (Animal,), ns)` | `Dog.speak is Dog.__dict__['speak']` → `True` |
| `rex.speak` | `Dog.__dict__['speak'].__get__(rex, Dog)` → a new `method` | `__func__ is Dog.speak`, `__self__ is rex`; `rex.speak is rex.speak` → `False` |
| `@classmethod` / `@staticmethod` | descriptor wrappers in the `__dict__` of the class | `__get__` gives a `method` with `__self__ = cls` / the function itself |

```python
# The late binding trap in a lambda
fs = [lambda: i for i in range(3)]
print([f() for f in fs])          # [2, 2, 2] — i is read when the function is called
fs = [lambda i=i: i for i in range(3)]
print([f() for f in fs])          # [0, 1, 2] — i=i fixes the value at creation

# Without nonlocal the closure breaks
def make_counter():
    count = 0
    def next_id():
        count += 1                # UnboundLocalError: count has become local
        return count
    return next_id

# Bound method by hand: this is exactly what happens in rex.speak
f = Dog.__dict__['speak']
bark = f.__get__(rex, Dog)
print(bark.__self__ is rex, bark.__func__ is f)   # True True

# classmethod binds to the class even through an object
print(type(Order.__dict__['from_line']))   # <class 'classmethod'>
print(Order.from_line.__self__)            # <class 'Order'>
print(type(Order.meal_type))               # <class 'function'>
```

In the [full class browser](https://nikoriak.dev/python-fundamentals/interactive/classes_object_map.html) (in Ukrainian) these six examples are shown step by step on the second tab: a group for functions and a group for methods, with separate steps for each level.

---

## 🧭 Check your understanding

<details markdown="1">
<summary>Why does <code>rex.speak is rex.speak</code> give <code>False</code>?</summary>

Every access with a dot calls `__get__` of the function and creates a new bound method. The function inside (`__func__`) is one and the same.

</details>

<details markdown="1">
<summary>When is the default value <code>percent=10</code> calculated?</summary>

Once, when `def` runs. It lies in `__defaults__`. This is why `def f(items=[])` gives one list for all calls.

</details>

<details markdown="1">
<summary>Two counters from <code>make_counter()</code> have the same code. Why do they not disturb each other?</summary>

Their `__code__` is shared, but each has its own `__closure__`: every call of the factory creates a new cell `count`.

</details>

<details markdown="1">
<summary>What will be the first argument in <code>Order.from_line('7')</code> and in <code>Order(7).from_line('7')</code>?</summary>

In both cases it is the class `Order`: `@classmethod` binds to the class even when it is called through an object.

</details>

## Practice

- [Classes and instances](../../practice/05_oop/01_classes_instances.ipynb): methods and alternative constructors with automatic checks.
- [Scopes and closures](../../practice/05_oop/04_encapsulation_scope.ipynb): `nonlocal` and functions that remember their state.

## Python documentation

- [Data model: callable types](https://docs.python.org/3/reference/datamodel.html#callable-types): the attributes of functions and methods, such as `__func__`, `__self__` and `__closure__`.
- [Descriptors: functions and methods](https://docs.python.org/3/howto/descriptor.html#functions-and-methods): how `__get__` fills in `self`.

## Next

**Growth point.** We call a function with parentheses, and a method too. But `Dog('Rex')` has the same parentheses, although `Dog` is a class, not a function. Who receives this call, and why does `rex()` fail instead: [`type`, metaclass and "object is not callable"](classes_model_type.md).

[`type`, metaclass and "object is not callable"](classes_model_type.md) · [Python classes, objects and `self`](classes_mental_model.md) · [All patterns](index.md)
