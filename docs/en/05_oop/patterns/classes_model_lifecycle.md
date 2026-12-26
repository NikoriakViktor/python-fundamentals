---
title: "Python __new__ vs __init__, MRO and UML class diagrams"
description: "The difference between __new__ and __init__ in Python, what MRO and C3 are, the exact order of attribute lookup, and how to read a UML class diagram."
---

# Python `__new__` vs `__init__`, MRO and UML class diagrams

**In short.** `__new__` creates an empty object, and `__init__` fills it with data; both are called by `type.__call__`. The MRO (method resolution order) is the order of classes in which Python looks for a method: first the class of the object, then its parents. You can see it in `Dog.__mro__`.

The line `rex = Dog('Rex')` passes through three classes: `type` receives the call, `object` creates an empty object, `Animal` fills it. Anna wants to see the whole path, not to guess it. For this she needs a map that shows what each class can do.

> **The main question of this chapter:** which classes does one line of code pass through, and where does the simple picture of the search stop being true?

> Python classes from the inside, chapter 4 of 7 · 🔴 Advanced · previous: [`type`, metaclass and "object is not callable"](classes_model_type.md) · [all patterns](index.md)

---

## 1. UML class diagram: how to read it

How to read it:

- `object <|-- int`: `int` **inherits** from `object`;
- `+append(x) None`: the method `append` returns `None`, because it **changes the list itself**;
- `+upper() str`: the method returns a **new** string, and the old one does not change.

**The base class, the metaclass and our own classes**

```mermaid
classDiagram
    direction BT
    class object {
        +#95;#95;new#95;#95;(cls) a new instance
        +#95;#95;init#95;#95;(self) None
        +#95;#95;str#95;#95;(self) str
        +#95;#95;repr#95;#95;(self) str
        +#95;#95;eq#95;#95;(self, other) bool
        +#95;#95;hash#95;#95;(self) int
        +#95;#95;class#95;#95; the class of the object
    }
    class type {
        +#95;#95;call#95;#95;(cls, args) an instance
        +#95;#95;new#95;#95;(mcs, name, bases, ns) a class
        +#95;#95;mro#95;#95; the lookup order
        +#95;#95;bases#95;#95; the parents
        +mro() list
    }
    class Animal {
        +name: str
        +#95;#95;init#95;#95;(self, name) None
        +speak(self) str
        +describe(self) str
    }
    class Dog {
        +speak(self) str  overridden
        +fetch(self) str  a new method
    }
    object <|-- type
    object <|-- Animal
    Animal <|-- Dog
```

**Numbers and strings**

```mermaid
classDiagram
    direction BT
    class object
    class int {
        +#95;#95;add#95;#95;(other) int
        +#95;#95;mul#95;#95;(other) int
        +#95;#95;repr#95;#95;() str
        +bit_length() int
        +to_bytes(n, order) bytes
    }
    class bool {
        +#95;#95;repr#95;#95;() str True or False
    }
    class str {
        +#95;#95;len#95;#95;() int
        +#95;#95;getitem#95;#95;(i) str
        +#95;#95;str#95;#95;() str
        +upper() a new str
        +replace(old, new) a new str
        +split(sep) list
        +join(items) a new str
    }
    object <|-- int
    int <|-- bool
    object <|-- str
```

**Collections**

```mermaid
classDiagram
    direction BT
    class object
    class list {
        +#95;#95;init#95;#95;(iterable) None
        +#95;#95;len#95;#95;() int
        +#95;#95;getitem#95;#95;(i) an element
        +#95;#95;repr#95;#95;() str
        +append(x) None CHANGES the list
        +extend(items) None CHANGES the list
        +pop(i) an element, CHANGES the list
        +sort() None CHANGES the list
        +#95;#95;hash#95;#95; None, so it is not hashable
    }
    class tuple {
        +#95;#95;len#95;#95;() int
        +#95;#95;getitem#95;#95;(i) an element
        +#95;#95;repr#95;#95;() str
        +count(x) int
        +index(x) int
    }
    object <|-- list
    object <|-- tuple
```

**What we can see in this diagram:**

| Fact | Check | Consequence |
|---|---|---|
| `list`, `tuple` and `int` have no `__str__` of their own | `'__str__' in list.__dict__` → `False` | `print([1, 2])` takes `object.__str__`, and it calls `list.__repr__` |
| `tuple` has no `__init__` of its own | `'__init__' in tuple.__dict__` → `False` | a tuple is fully created in `__new__`, because it is immutable |
| `list` has `__hash__ = None` | `list.__hash__ is None` → `True` | a list cannot be a key of a `dict` |
| `Dog` has only `speak` and `fetch` | `Dog.__dict__` | `Dog` **inherits** `__init__` and `describe` from `Animal` |
| `bool` is a subclass of `int` | `bool.__mro__` → `(bool, int, object)` | `True + True == 2` |

**Methods by what they do to the object:**

| Type | Changes the object itself | Returns a new object or value |
|---|---|---|
| `list` | `append`, `extend`, `insert`, `pop`*, `remove`, `sort`, `reverse`, `clear` | `copy`, `count`, `index`, `+`, a slice `[a:b]` |
| `tuple` | nothing (immutable) | `count`, `index`, `+`, a slice |
| `str` | nothing (immutable) | `upper`, `lower`, `replace`, `strip`, `split`, `join` |
| `int` | nothing (immutable) | `+`, `*`, `bit_length`, `to_bytes` |

\* `pop` changes the list **and** returns the removed element.

---

## 2. `__new__` and `__init__`: how an object is created

What happens when you write `rex = Dog('Rex')`, and then `rex.speak()` and `rex.describe()`:

**Creating the instance**

```mermaid
sequenceDiagram
    autonumber
    participant C as Code
    participant T as type
    participant O as object
    participant A as Animal
    C->>T: Dog('Rex')
    T->>O: #95;#95;new#95;#95;(Dog) by the MRO
    O-->>T: a new instance rex
    T->>A: #95;#95;init#95;#95;(rex, 'Rex') by the MRO
    Note over A: rex.name = 'Rex'
    A-->>T: None
    T-->>C: the ready rex
```

**Finding and calling the methods**

```mermaid
sequenceDiagram
    autonumber
    participant C as Code
    participant R as rex
    participant D as Dog
    participant A as Animal
    C->>R: rex.speak()
    R->>R: there is no speak in the namespace of rex speak
    R->>D: speak is found in Dog
    D-->>C: Dog.speak(rex) → 'Woof!'
    C->>R: rex.describe()
    R->>D: there is no describe in Dog describe
    D->>A: found describe
    A-->>C: Animal.describe(rex)
```

The first diagram shows the usual call `type.__call__(Dog, 'Rex')` with the standard metaclass. The second one uses the simplified attribute lookup; the exact order with descriptors is in section 3.

The code that lets us check every step:

```python
class Animal:
    def __init__(self, name):
        print(f'  Animal.__init__: self.name = {name!r}')
        self.name = name

    def speak(self):
        return '...'

    def describe(self):
        return f'{self.name} says {self.speak()}'


class Dog(Animal):
    def speak(self):            # we override the method of the parent
        return 'Woof!'

    def fetch(self):            # a new method that is not in Animal
        return f'{self.name} brings a stick'


print('Creating rex:')
rex = Dog('Rex')

print('rex.__dict__   =', rex.__dict__)                 # {'name': 'Rex'}
print('Dog.__dict__   =', [k for k in Dog.__dict__ if not k.startswith('__')])  # ['speak', 'fetch']
print('Dog.__mro__    =', [c.__name__ for c in Dog.__mro__])  # ['Dog', 'Animal', 'object']
print('rex.speak()    =', rex.speak())                  # Woof!  from Dog
print('rex.describe() =', rex.describe())               # Rex says Woof!  from Animal, but speak is from Dog
print('str(rex)       =', str(rex)[:25], '...')         # <__main__.Dog object ... — from object
```

**The same mechanism works for built-in types:**

| Call | Where the implementation is found | Result |
|---|---|---|
| `nums.append(4)` | `list.append` | Changes the list, returns `None` |
| `str(nums)` | `object.__str__` → `list.__repr__` | A string with the contents of the list |
| `t.append(4)` for a `tuple` | Neither in `tuple` nor in its base classes | `AttributeError` |

---

## 3. MRO and the order of attribute lookup: the precise picture

🤔 **Predict first:** the class has a `@property name`, and somebody put their own `'name'` in `b.__dict__`. What will `b.name` print?

The diagrams of the first chapters are simplified on purpose. Here is what really happens:

| Simplification | How it really is | Check |
|---|---|---|
| "An attribute is looked up like this: `obj.__dict__` → the class → the MRO" | first **data descriptors** in the class (`@property`), then `obj.__dict__`, then the other attributes of the class | `property` wins over a record in `obj.__dict__` (see below) |
| "`Class(...)` = `__new__`, then `__init__`" | `__init__` is called **only** if `__new__` returned an instance of this class | `__new__` returns `42` → `__init__` is skipped |
| "`copy()` creates a new list" | the copy is **shallow**: only the outer list is new, the nested objects are shared | `c[0] is nums[0]` → `True` |
| "A tuple is immutable, so it is hashable" | it is hashable only if **all its elements** are hashable | `hash(([1, 2], 540))` → `TypeError` |
| "`object.__eq__` compares with `is`" | for different objects it returns `NotImplemented`; then `==` tries `other.__eq__` and gives `False` in the end | `object.__eq__(x, y)` → `NotImplemented` |
| "The MRO is a chain of parents" | for multiple inheritance Python builds the MRO with **the C3 algorithm** | `class S(Q, R)`, where `Q` and `R` inherit from `P` → `S, Q, R, P, object` |

```python
# 1. A data descriptor (property) is stronger than the __dict__ of the instance
class B:
    @property
    def name(self):
        return 'from property'

b = B()
b.__dict__['name'] = 'from __dict__'
print(b.name)          # from property

# 2. __init__ is not called if __new__ returned a "foreign" object
class C:
    def __new__(cls):
        return 42
    def __init__(self):
        print('INIT')  # will not be printed

print(C())             # 42

# 3. A shallow copy
nums = [[1, 2], 540]
c = nums.copy()
c[0].append(3)
print(nums)                       # [[1, 2, 3], 540] — the nested list is shared
print(c is nums, c[0] is nums[0]) # False True

# 4. The hash of a tuple
print(hash((540, 320)) is not None)  # True
# hash(([1, 2], 540))                # TypeError: unhashable type: 'list'

# 5. object.__eq__ and NotImplemented
class A:
    pass

x, y = A(), A()
print(object.__eq__(x, y), x == y)   # NotImplemented False

# 6. C3: multiple inheritance
class P: pass
class Q(P): pass
class R(P): pass
class S(Q, R): pass

print([k.__name__ for k in S.__mro__])  # ['S', 'Q', 'R', 'P', 'object']
```

**Why are those diagrams not "wrong" then?** For classes without `property`, without multiple inheritance and without an unusual `__new__` they give the same result as Python. We need the precise picture when these tools appear, in the chapters [on inheritance and polymorphism](../03_inheritance_polymorphism.ipynb) (multiple inheritance, `super`) and [on dunder methods](../07_property_dunder.ipynb).

---

## 4. The interactive map of classes

The [English walkthrough](https://nikoriak.dev/python-fundamentals/en/interactive/classes_object_map.html) shows step by step how an instance method, a class method and a static method get their first argument. The [full class browser](https://nikoriak.dev/python-fundamentals/interactive/classes_object_map.html) is in Ukrainian. It opens in any browser, works without the internet and has:

- **A level switch** 🟢 Beginner / 🔴 Advanced: Beginner hides the metaclass, bound methods and the details of the search; Advanced shows everything and a block about the limits of the model;

- **A tree of classes**: click a class to see its **own** and **inherited** methods and what each of them does to the object;
- **How things are created**, step by step: an object of a class (`Dog(...)` → `__new__` → `__init__`), functions (`def`, `lambda`, a closure) and methods (a method in a class, a bound method, `@classmethod` / `@staticmethod`);
- **Method lookup**: choose an object and a method, and the map will show the path along the MRO and where exactly the method was found.
- **Functions and bound methods**: the objects `apply_discount`, `next_id` (a closure) and `bark = rex.speak`;
- **A class is an object too**: for every class there are two lookup chains, one for its instances and one for the class itself (through `type`).

---

## 🧭 Check your understanding

<details markdown="1">
<summary><code>rex.describe()</code> comes from <code>Animal</code>, but inside it "Woof!" from <code>Dog</code> is printed. Why?</summary>

`describe` calls `self.speak()`, and `self` is `rex`. The search for `speak` starts again from the class of `rex`, that is, from `Dog`.

</details>

<details markdown="1">
<summary>Why does <code>tuple</code> have no <code>__init__</code> of its own?</summary>

A tuple is immutable, so it cannot be filled after it has been created. It gets all its elements in `__new__`.

</details>

<details markdown="1">
<summary>Why does a <code>__new__</code> that returns <code>42</code> cancel <code>__init__</code>?</summary>

`type.__call__` calls `__init__` only for an instance of this class. `42` is an `int`, so there is nothing to initialize.

</details>

<details markdown="1">
<summary><code>class S(Q, R)</code>, and <code>Q</code> and <code>R</code> inherit from <code>P</code>. Why does <code>P</code> stand in the MRO after <code>R</code> and not after <code>Q</code>?</summary>

The C3 algorithm puts every class before its parents. `P` is a parent of `R`, so it has to come after it. This lets `R` override a method of `P`.

</details>

## Practice

- [Inheritance and polymorphism](../../practice/05_oop/03_inheritance_polymorphism.ipynb): the MRO and `super()` with automatic checks.
- [`@property` and descriptors](../../practice/05_oop/06_property_descriptors.ipynb): the very case when the class is stronger than `__dict__`.

## Python documentation

- [`object.__new__` and `object.__init__`](https://docs.python.org/3/reference/datamodel.html#object.__new__): when `__init__` is not called.
- [The method resolution order (MRO)](https://docs.python.org/3/howto/mro.html): the C3 algorithm with examples.
- [Descriptor invocation](https://docs.python.org/3/howto/descriptor.html#overview-of-descriptor-invocation): the exact order of attribute lookup.

## Next

**Growth point.** The mechanism is now fully known. But every day Anna takes not `Dog` but ready classes: `list`, `dict`, `Counter`, `Decimal`. Which of them change in place, which return something new, and which one do we choose for money or for the record of an order: [Python data types](classes_map_data.md).

[Python data types](classes_map_data.md) · [`type`, metaclass and "object is not callable"](classes_model_type.md) · [All patterns](index.md)
