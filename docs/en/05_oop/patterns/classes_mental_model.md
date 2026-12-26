---
title: "Python classes and objects: self, attributes and methods"
description: "What a class, an instance and self are in Python: class vs instance attributes, how a method is found, LEGB and isinstance, with diagrams and examples."
---

# Python classes and objects: what `self` is and how methods are found

**In short.** A class in Python is a description used to create objects (instances). Data lives in the object, and methods live in the class, one copy for all. `self` is the object the method was called on: Python runs `dog1.speak()` as `Dog.speak(dog1)`.

When Anna wrote `Order(...)` for the first time, she had many questions: what does Python do at this moment, where does the method `total` live, where does `self` come from, why does everybody see a class attribute? Maksym did not answer at once. He gave her this map and asked her to find every answer in it herself.

> **The main question of this chapter:** where does the data of an object live, where do its methods live, and how does Python find both?

> A reference map of classes for the whole book, from first-class functions to concurrency. The main chapter is [Classes and namespaces](../01_classes.ipynb); read the two side by side.
> The book's own classes as architectural patterns have one page per pattern (see [the list](index.md)), and SOLID is on [its own page](solid_principles.md).
> An interactive companion: [classes, instances and methods](https://nikoriak.dev/python-fundamentals/en/interactive/classes_object_map.html).

## How to read it: seven chapters

Every chapter ends with a question that the next one answers. At the start the first two are enough (🟢 Beginner). You will need the rest (🔴 Advanced) in later parts of the book.

| Chapter | Level | What is in it | Where in the book |
|---|---|---|---|
| this one | 🟢 | object → class → method; designing a class; `self`; namespaces; mutable and immutable types | classes |
| [Bound methods, `classmethod` and `staticmethod`](classes_model_functions.md) | 🟢 | `def`, `lambda`, closures, a method and a bound method | first-class functions, classes |
| [`type`, metaclass and "object is not callable"](classes_model_type.md) | 🔴 | the metaclass `type`, two relations (`__class__` / `__bases__`), the rule of the call `X(...)` | inheritance, metaclasses |
| [`__new__` vs `__init__` and MRO](classes_model_lifecycle.md) | 🔴 | UML, `__new__` / `__init__`, MRO (C3), descriptors, the limits of simple diagrams | inheritance, encapsulation, `@property` and dunder methods |
| [Python data types](classes_map_data.md) | 🔴 | numbers, collections, `dataclass` / `NamedTuple` / `TypedDict` | from functions to data structures |
| [Iterators, generators and context managers](classes_map_behavior.md) | 🔴 | functions and descriptors, iterators and generators, context managers | functional Python |
| [The exception hierarchy, `Mock` and threads](classes_map_errors.md) | 🔴 | exceptions, tests, threads and coroutines | exceptions, pytest, concurrency |

The [full class browser](https://nikoriak.dev/python-fundamentals/interactive/classes_object_map.html) (in Ukrainian) has the same switch: 🟢 Beginner / 🔴 Advanced.

---

## 1. Design first: from an idea to an instance

A class does **not** start with code. First we make the card of the class out of five questions: what this thing is, what data it has, what it can do, which rules it keeps and what it is not responsible for.

The full path, from a thing in real life to a method call:

```mermaid
flowchart TD
    R["1. The thing: an order<br/>540 UAH, 2 guests"] --> D["2. Design<br/>state, behavior, rules, limits"]
    D --> C["3. class Order<br/>#95;#95;init#95;#95;, total, per_guest"]
    C -->|create Order| E["4. The instance order<br/>bill = 540.0, guests = 2"]
    E -->|"order.total()"| M["5. The result: 590.0<br/>if tip = 50.0"]
```

**The card of a cafe order:**

| Question | Answer | What will appear in the code |
|---|---|---|
| What is this thing? | an order; each one is separate | `class Order:`; every order is `Order(...)` |
| What does it know? | its number, time, bill, tip, guests | `self.id`, `self.time`, `self.bill`, `self.tip`, `self.guests` |
| What can it do? | the total with the tip, the sum per guest, show itself | `total()`, `per_guest()`, `__repr__()` |
| Which rules does it keep? | the bill > 0, guests ≥ 1 | `raise ValueError` in `__init__` |
| What does it NOT do? | it does not give itself a number, knows nothing about delivery and `print` | the number is given by `DeliveryService` |

**Somebody designed the built-in classes in the same way**, and that is why they behave differently:

| Class | Knows | Can do | Rule |
|---|---|---|---|
| `str` | characters | `upper()`, `split()`, `replace()` | immutable → the methods return a **new** string |
| `list` | elements in order | `append()`, `sort()`, `pop()` | mutable → the methods change **the same** list |
| `tuple` | elements in order | `count()`, `index()` | immutable → there is **no** `append` or `sort` **at all** |

**Three typical design mistakes:**

1. Starting with code: methods appear "because we need one", and the class becomes a dump of functions.
2. A class that can do nothing: perhaps a `NamedTuple` or a `dict` is enough.
3. A class that does everything (reads a file, calculates, prints): the fifth question must have an answer.

---

## 2. Everything in Python is an object: the hierarchy of types

```mermaid
flowchart BT
    O["object — the base class"]
    I["int"] -. "inherits from" .-> O
    S["str"] -. "inherits from" .-> O
    L["list"] -. "inherits from" .-> O
    D["dict"] -. "inherits from" .-> O
    V1["5, 42"] -->|"type"| I
    V2["'hi'"] -->|"type"| S
    V3["[1, 2, 3]"] -->|"type"| L
    V4["{}"] -->|"type"| D
```

**Conclusion:** your own class `class Dog(Animal):` automatically joins this tree too.

---

## 3. Class vs instance: what is the difference

```mermaid
flowchart TD
    C["class Dog<br/>species = 'Canis'<br/>#95;#95;init#95;#95;(self, name)<br/>speak(self)"]
    C -->|"Dog('Rex')"| D1["dog1<br/>name = 'Rex'"]
    C -->|"Dog('Laika')"| D2["dog2<br/>name = 'Laika'"]
    C -->|"Dog('Sharik')"| D3["dog3<br/>name = 'Sharik'"]
```

```python
class Dog:
    species = 'Canis'

    def __init__(self, name):
        self.name = name

    def speak(self):
        return f'{self.name}: Woof!'

dog1, dog2, dog3 = Dog('Rex'), Dog('Laika'), Dog('Sharik')
print(dog1.name, dog2.name, dog3.name, dog1.species is dog3.species)
```

```text
Rex Laika Sharik True
```

One class, three separate objects. Each has its own `name`, while `species` and `speak` are shared.

---

## 4. A variable is a label: why `b = a` does not copy a list

🤔 **Predict first:** after `b = a` and `b.append(4)`, what will be in `a`: `[1, 2, 3]` or `[1, 2, 3, 4]`?

### The old (wrong) model:

```mermaid
flowchart TD
    A["a"] --> X["A separate list [1, 2, 3]"]
    B["b"] --> Y["A separate list [1, 2, 3]"]
```

This is **not** what happens in the assignment `b = a`.

### The right model of Python:

```mermaid
flowchart TD
    A["The name a"] --> L["One list [1, 2, 3]"]
    B["The name b"] --> L
```

After `b = a` both names refer to the same object.

```python
a = [1, 2, 3]
b = a
b.append(4)
print(a)           # [1, 2, 3, 4] — it has changed!
print(id(a) == id(b))  # True — one object
```

**A copy has to be explicit:** `b = a.copy()` or `b = list(a)` (a shallow copy)

---

## 5. Class attributes vs instance attributes

```mermaid
flowchart TD
    D1["dog1<br/>name = 'Rex'"] -->|"class"| C["Dog: the namespace of the class<br/>species = 'Canis'<br/>speak = function"]
    D2["dog2<br/>name = 'Laika'"] -->|"class"| C
```

In an ordinary class such as `Dog` every instance has its own dictionary of attributes. Class attributes and methods are available through the class. Not all Python objects have a `__dict__`.

**The order in which the attribute `dog1.x` is looked up:**

```mermaid
flowchart TD
    X["dog1.x"] --> I{"Is it in dog1.#95;#95;dict#95;#95;?"}
    I -->|yes| R["Return the attribute"]
    I -->|no| C{"Is it in Dog.#95;#95;dict#95;#95;?"}
    C -->|yes| R
    C -->|no| B{"Is it in the next classes of the MRO?"}
    B -->|yes| R
    B -->|no| E["AttributeError"]
```

> 🔴 This is a simplified order. How `@property` changes it is shown in the chapter [on the life of an object](classes_model_lifecycle.md).

---

## 6. What is `self` in Python

```python
dog1.speak()
# Python turns this into:
Dog.speak(dog1)   # dog1 is passed as self
```

```mermaid
flowchart TD
    A["dog1.speak()"] --> B["Dog.speak(dog1)"]
    B --> C["self refers to dog1"]
    C --> D["self.name → dog1.name → 'Rex'"]
```

---

## 7. How Python finds a method: an example with two tills

The cafe has two tills, `front` and `kitchen`, and both are objects of one class. Anna writes `front.close()`. "Where is `close` stored," asks Maksym, "and how does it know which till to close?"

### The naive guess: every object has its own copy

```python
class Shift:
    def __init__(self, name):
        self.name = name

    def close(self):
        self.closed = True

front, kitchen = Shift("front"), Shift("kitchen")
print(vars(front))
print("close" in vars(front), "close" in vars(Shift))
```

```text
{'name': 'front'}
False True
```

There is no `close` in the object. A thousand shifts share one function.

### Follow the decision

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

        Ask["front.close"] --> Own{"in vars(front)?"}
        Own -->|no| Class{"in vars(Shift)?"}
        Class -->|yes| Bind["bind: self = front"]
        Bind --> Call["close(front)"]
        Class -->|"no, not in parents either"| Error["AttributeError"]
        class Ask step
        class Own,Class decision
        class Bind warning
        class Call success
        class Error error
```

```python
print(front.close.__func__ is kitchen.close.__func__)
print(front.close.__self__ is front)
front.close()
print(vars(front))
print(vars(kitchen))
```

```text
True
True
{'name': 'front', 'closed': True}
{'name': 'kitchen'}
```

One function, two receivers. The call wrote `closed` into `front`, and `kitchen` did not change. The pair "a function + an object" is called a **bound method**.

🤔 **Predict first:** what does `Shift.close(kitchen)` do, and is it different from `kitchen.close()`?

```python
Shift.close(kitchen)
print(vars(kitchen))
```

```text
{'name': 'kitchen', 'closed': True}
```

<details markdown="1">
<summary>Check yourself</summary>

It does the same. Through the class you get the plain function, so you pass `self` yourself. The dot after an instance does it for you.

</details>

### The trap: data in the class

The same search explains a well-known surprise. A list written in the class is one list for everybody:

```python
class Till:
    receipts = []

    def add(self, amount):
        self.receipts.append(amount)

a, b = Till(), Till()
a.add(100)
print(b.receipts, vars(a))
```

```text
[100] {}
```

`self.receipts` was not found in the object, so Python took it from the class. Create the list in `__init__`, and each till gets its own.

🤔 **Predict first:** and what if a method writes `self.count = self.count + 1`, where `count = 0` is in the class?

```python
class Counter:
    count = 0

    def add(self):
        self.count = self.count + 1

x, y = Counter(), Counter()
x.add()
print(x.count, y.count, Counter.count)
```

```text
1 0 0
```

<details markdown="1">
<summary>Check yourself</summary>

Only `x` changes. Reading finds the zero in the class, and assignment always writes into the object. `append` was different because it changed the shared list and assigned nothing.

</details>

---

## 8. Scopes (LEGB) and classes

```python
X = "global"

class MyClass:
    X = "class level"

    def show(self):
        X = "local"
        print(X)       # local
        print(self.X)  # class level

    def show_global(self):
        print(X)       # global

obj = MyClass()
obj.show()
obj.show_global()
```

**Two independent ways of looking things up:**

The search for a name stops at the first value found. Attributes use a different mechanism.

```mermaid
flowchart TD
    A["print(X)"] --> L{"L: a local name??"}
    L -->|yes| LR["local"]
    L -->|no| E["E: enclosing functions, not the class"]
    E -->|"not found"| G["G: global names"]
    G -->|"not found"| B["B: built-in names"]
    B -->|"not found"| NE["NameError"]
    S["print(self.X)"] --> I["Attributes of the instance"]
    I -->|"if there is no X"| C["Attributes of MyClass and its base classes"]
    C --> CR["class level"]
```

**The rule:**

- `print(X)` without `self` → looks in L → E → G → B. The namespace of the class is not E for an ordinary method.
- `print(self.X)` → an attribute lookup: in the simple case in the instance, then in the class and its base classes. Descriptors can change the priority ([a more precise picture](classes_model_lifecycle.md)).

---

## 9. `isinstance` vs `type` vs `issubclass`

```python
class Animal:
    pass

class Bird(Animal):
    pass

class Fish(Animal):
    pass

duck = Bird()
```

| Check | Result | Why |
|---|---|---|
| `type(duck) is Bird` | `True` | The exact type |
| `type(duck) is Animal` | `False` | The exact type ignores inheritance |
| `isinstance(duck, Bird)` | `True` | An instance of Bird |
| `isinstance(duck, Animal)` | `True` | Takes base classes into account |
| `issubclass(Bird, Animal)` | `True` | Bird inherits from Animal |
| `issubclass(Bird, Fish)` | `False` | These are different branches of the hierarchy |

---

## 10. Magic (dunder) methods: a cheat sheet

| Method | When it is called | Example |
|-------|-------------------|---------|
| `__init__(self, ...)` | `MyClass(args)` | Initializing the object |
| `__str__(self)` | `print(obj)`, `str(obj)` | Output for people |
| `__repr__(self)` | `repr(obj)`, the console | Technical output for debugging |
| `__len__(self)` | `len(obj)` | The length of the object |
| `__eq__(self, other)` | `obj1 == obj2` | Comparing for equality |
| `__add__(self, other)` | `obj1 + obj2` | The operator `+` |

---

## 🧭 Check your understanding

<details markdown="1">
<summary>You add a method to the class after creating <code>front</code>. Will <code>front</code> have it?</summary>

Yes. The search happens at every access, and the class already has the new method by then.

</details>

<details markdown="1">
<summary>Why would a <code>@staticmethod</code> be awkward for <code>close</code>?</summary>

It receives no `self`, so it would not know which shift to close. A static method fits code that needs neither the object nor the class.

</details>

<details markdown="1">
<summary>A method says <code>print(X)</code>, and <code>X</code> is defined only in the body of the class. What will happen?</summary>

A `NameError`. The namespace of the class is not part of the LEGB search for a method. We reach a class attribute through `self.X` or `MyClass.X`.

</details>

<details markdown="1">
<summary>To check "is this a delivery?", why do we take <code>isinstance</code> and not <code>type(x) is Delivery</code>?</summary>

`type(x) is Delivery` gives `False` for every subclass. `isinstance` takes base classes into account, so a `TaxiDelivery` counts as a delivery too.

</details>

## Practice

- [Classes and instances](../../practice/05_oop/01_classes_instances.ipynb): the card of a class, `self` and `__repr__` with automatic checks.
- [Class attributes](../../practice/05_oop/02_class_attributes.ipynb): shared and own data, the trap with a list.

## Python documentation

- [Classes](https://docs.python.org/3/tutorial/classes.html): namespaces, instances, shared class variables.
- [`isinstance` and `issubclass`](https://docs.python.org/3/builtins/functions.html#isinstance): what exactly each of them checks.

## Next

**Growth point.** `front.close` without parentheses is already something: it has `__func__` and `__self__`. So a method is an object too, and we can put it in a variable. What kind of object is it, when is it created, and how does it differ from a function, a lambda or a closure: [bound methods, `classmethod` and `staticmethod`](classes_model_functions.md).

[Bound methods, `classmethod` and `staticmethod`](classes_model_functions.md) · [How Python looks up an attribute: `__getattribute__`, `__getattr__`](../getattribute.md) · [All patterns](index.md)
