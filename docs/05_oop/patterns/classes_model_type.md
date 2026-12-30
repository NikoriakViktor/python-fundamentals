---
title: "type і метаклас у Python: чому «object is not callable»"
description: "Звідки береться TypeError: object is not callable, що таке type і метаклас у Python, чим «є екземпляром» відрізняється від «успадковується» і як діє __call__."
---

# `type` і метаклас у Python: чому «object is not callable»

**Коротко.** Помилка `TypeError: 'X' object is not callable` означає, що ти поставив дужки після об'єкта, у класі якого немає методу `__call__`. Клас викликати можна, бо він сам є об'єктом класу `type`, а в `type` метод `__call__` є. `type` — це метаклас: клас, який створює класи.

— Спробуй `list()`, — запропонував Максим. — Отримаєш порожній список. Запиши його як `nums = list()`. Тепер `nums.append(7)` додасть сімку. А `nums()` попросить сам список виконати дію. Список такої дії не має, тому отримаєш `TypeError`.

— Тепер бачу, де помилилася. Я написала `rex = Dog("Рекс")`, а потім `rex()`. Спочатку викликала клас, а потім спробувала викликати самого собаку.

Перевір прогноз Анни за допомогою `callable(Dog)` і `callable(rex)`. Далі вона додасть класу `__call__` і порівняє результати.

> **Головне питання глави:** якщо все в Python — об'єкти, то чиїм об'єктом є сам клас?

> Класи Python зсередини, глава 3 з 7 · 🔴 Advanced · попередня: [функції, методи, `classmethod` і `staticmethod`](classes_model_functions.md) · [усі патерни](index.md)

**Беремо з попередніх глав.**

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return '...'


class Dog(Animal):
    def speak(self):
        return 'Гав!'


rex = Dog('Рекс')
```

---

## 1. Що таке `type` і метаклас

```mermaid
flowchart BT
    T["type (метаклас)"] -->|"є екземпляром"| T
    I["int"] -->|"тип"| T
    S["str"] -->|"тип"| T
    D["Dog"] -->|"тип"| T
    V["5"] -->|"тип"| I
    H["'hi'"] -->|"тип"| S
    R["dog1"] -->|"тип"| D
```

```python
type(5)     # → int    (5 є екземпляром int)
type(int)   # → type   (int є екземпляром type)
type(type)  # → type   (type є екземпляром самого себе)
```

---

## 2. Від `type` до екземпляра: повна картина

```mermaid
flowchart TD
    T["type — метаклас"]
    T -->|"створення класу"| I["int"]
    T -->|"створення класу"| S["str"]
    T -->|"створення класу"| D["Dog"]
    I -->|"int(...)"| V["5"]
    S -->|"str(...)"| H["'hello'"]
    D -->|"Dog(...)"| R["dog1"]
```

`type(type) is type` — сам `type` є екземпляром `type`. Успадкування від `object` — інший зв'язок; докладніше в наступному розділі.

---

## 3. `__class__` і `__bases__`: «є екземпляром» чи «успадковується від»

У Python між об'єктами є **два різні види стрілок**, і їх не можна плутати:

| Зв'язок | Як перевірити | Приклад |
|---|---|---|
| **є екземпляром** (instance of) | `x.__class__`, `type(x)`, `isinstance(x, X)` | `(540).__class__ is int` |
| **успадковується від** (inherits from) | `X.__bases__`, `X.__mro__`, `issubclass(A, B)` | `int.__bases__ == (object,)` |

На схемі: **суцільна стрілка** = `__class__`, **пунктирна стрілка** = `__bases__`.

**Приклад: екземпляр, клас, базовий клас і метаклас.**

```mermaid
flowchart TD
    R["rex = Dog('Рекс')"] -->|"#95;#95;class#95;#95;"| D["Dog"]
    D -. "#95;#95;bases#95;#95;" .-> A["Animal"]
    A -. "#95;#95;bases#95;#95;" .-> O["object"]
    D -->|"#95;#95;class#95;#95;"| T["type"]
    T -. "#95;#95;bases#95;#95;" .-> O
    O -->|"#95;#95;class#95;#95;"| T
    T -->|"#95;#95;class#95;#95;"| T
```

**Ті самі два зв'язки для вбудованих типів.**

```mermaid
flowchart TD
    V["540"] -->|"#95;#95;class#95;#95;"| I["int"]
    B["True"] -->|"#95;#95;class#95;#95;"| BC["bool"]
    BC -. "#95;#95;bases#95;#95;" .-> I
    I -. "#95;#95;bases#95;#95;" .-> O["object"]
    I -->|"#95;#95;class#95;#95;"| T["type"]
```

| Екземпляр | Точний клас | Базовий клас |
|---|---|---|
| `'Поділ'` | `str` | `object` |
| `[540, 320]` | `list` | `object` |
| `(1, 2)` | `tuple` | `object` |

> Щоб схема не була перевантажена, стрілки `__class__ → type` показано не для всіх класів.
> Класи з типовим метакласом (`bool`, `tuple`, `Animal` теж) мають `type(C) is type`. За власного метакласу точний тип класу може бути іншим.

**Парадокс, який треба просто запам'ятати:**

```python
type(type) is type          # True — type є екземпляром самого себе
type(object) is type        # True — object є екземпляром type
type.__bases__ == (object,) # True — а type успадковується від object
object.__bases__ == ()      # True — у object батьків немає
```

---

## 4. Чому `list()` працює, а `nums()` — «object is not callable»

Чому `list((540, 320))` працює, а `nums()` дає помилку? Чому `list.mro()` працює, а `nums.mro()` — ні?

```python
nums = [540, 320]

print(list((540, 320)))     # [540, 320]
print(list.mro())           # [<class 'list'>, <class 'object'>]
print(list.__name__)        # list

nums()          # TypeError: 'list' object is not callable
nums.mro()      # AttributeError: 'list' object has no attribute 'mro'
nums.__name__   # AttributeError: 'list' object has no attribute '__name__'
```

### Головне: `list` НЕ успадковує від `type`

```python
print(list.__mro__)            # (<class 'list'>, <class 'object'>)   ← type тут НЕМАЄ
print(issubclass(list, type))  # False
print(type(list))              # <class 'type'>                       ← list — ЕКЗЕМПЛЯР type
print(isinstance(list, type))  # True
```

`list` отримує `__call__`, `mro` і `__name__` не через успадкування (пунктир `__bases__`), а тому, що **сам `list` — об'єкт класу `type`** (суцільна стрілка `__class__`). Для об'єкта Python шукає методи в **його класі**. А клас об'єкта `list` — це `type`.

Те саме правило, що й для `nums`, просто на поверх вище:

| Об'єкт | Його клас `type(об'єкт)` | Де шукаються методи об'єкта |
|---|---|---|
| `nums` | `list` | `list.__mro__` = `list → object` → є `append`, `sort`... |
| `list` | `type` | `type.__mro__` = `type → object` → є `__call__`, `mro`, `__name__`... |

### Два ланцюжки пошуку

**1. Екземпляр списку:**

```mermaid
flowchart TD
    N["nums"] -->|"type(nums)"| L["list<br/>append, sort, pop є"]
    L -. "базовий клас" .-> O["object"]
    L --> A["nums.append(4) — працює"]
    O --> E["nums(...) — TypeError<br/>методу #95;#95;call#95;#95; немає"]
```

**2. Сам клас list:**

```mermaid
flowchart TD
    L["list"] -->|"type(list)"| T["type<br/>#95;#95;call#95;#95;, mro"]
    T -. "базовий клас" .-> O["object"]
    T --> R["type.#95;#95;call#95;#95;(list, (540, 320))"]
    R --> N["#95;#95;new#95;#95; → #95;#95;init#95;#95;"]
    N --> V["[540, 320]"]
```

### Що саме відбувається при `list((540, 320))`

```python
# що ти пишеш:
nums2 = list((540, 320))

# що робить Python — шукає __call__ у type(list), а не в list:
nums2 = type(list).__call__(list, (540, 320))   # type(list) is type
#   всередині type.__call__:
#     obj = list.__new__(list, (540, 320))      # порожній []
#     list.__init__(obj, (540, 320))            # заповнює → [540, 320]
#     return obj
```

---

## 5. Метод `__call__`: як Python виконує `X(...)`

Коли ти пишеш `X(...)`, Python звертається не до самого `X`, а до **його класу**: «Ти вмієш викликати такі об'єкти?» Тобто він шукає `__call__` у `type(X)`.

**Три кроки, які Python робить для `X(...)`:**

1. Взяти клас об'єкта: `type(X)`.
2. Шукати `__call__` по ланцюжку `type(X).__mro__`. У `X.__dict__` він **не** дивиться.
3. Знайшов → виконати `type(X).__call__(X, ...)`. Не знайшов → `TypeError: '<клас>' object is not callable`.

Порівняймо клас `str` і рядок `city`:

```python
city = "Поділ"

str("Київ")   # ✅ 'Київ'
city()        # ❌ TypeError: 'str' object is not callable
```

| | `str` | `city` |
|---|---|---|
| Що це? | клас | рядок — екземпляр `str` |
| `type(...)` | `type` | `str` |
| Де Python шукає `__call__`? | `type → object` | `str → object` |
| Чи є там `__call__`? | ✅ так, `type.__call__` | ❌ ні |
| Можна викликати `(...)`? | ✅ `str("Київ")` | ❌ `city()` → `TypeError` |
| `callable(...)` | `True` | `False` |

Не важливо, що таке `X`: клас, функція чи звичайний об'єкт. Важливо, чи вміє викликати **його клас**:

| `X` | `type(X)` | `__call__` у `type(X)`? | `X(...)` |
|---|---|---|---|
| `str`, `list`, `Dog` | `type` | ✅ `type.__call__` | ✅ створює екземпляр |
| `apply_discount` | `function` | ✅ `function.__call__` | ✅ виконує тіло функції |
| `rex.speak` | `method` | ✅ `method.__call__` | ✅ викликає `Dog.speak(rex)` |
| `city`, `nums`, `540` | `str`, `list`, `int` | ❌ | ❌ `TypeError` |
| `rex` | `Dog` | ❌ поки в `Dog` немає `def __call__` | ❌ `TypeError` |

**Перевірити без виклику** можна функцією `callable()`:

```python
print(callable(str))       # True  — у type є __call__
print(callable("Поділ"))   # False — у str немає __call__
print(callable(len))       # True
print(callable(rex))       # False — поки в Dog немає __call__
```

`callable(X)` відповідає лише на питання «чи має клас `X` метод `__call__`». Сам виклик усе одно може впасти, наприклад через неправильні аргументи.

**Перевір себе.**

```python
class River:
    pass

river = River()
river()        # спрацює?
```

1. Так, адже `River` — клас.
2. Ні, бо в `River` (і в `object`) немає `__call__`.
3. Так, адже `type(River)` — це `type`.

<details markdown="1">
<summary>Відповідь</summary>

**2.** Викликаємо `river`, тож Python дивиться в `type(river)` = `River` → `object`. `__call__` там немає, тому буде `TypeError: 'River' object is not callable`.

Варіанти 1 і 3 описують виклик **класу** `River()`: його клас — `type`, і в нього `__call__` є. Тому `River()` працює, а `river()` — ні. `callable(River)` → `True`, `callable(river)` → `False`.

</details>

### Перевірка: додамо `__call__` у свій клас

```python
class Dog(Animal):
    def __call__(self):              # тепер ЕКЗЕМПЛЯРИ Dog можна викликати
        return f'{self.name}: Гав!'

rex = Dog('Рекс')
print(rex())                # Рекс: Гав!   — працює Dog.__call__, бо type(rex) is Dog
print(Dog('Бобік').name)    # Бобік        — Dog(...) і далі йде через type.__call__
```

`Dog.__call__` впливає на `rex()`, але **не** на `Dog(...)`. Створення об'єкта керується класом класу, тобто `type`.

Ще одна деталь: для `(...)` Python бере `__call__` **з класу**, а в `__dict__` самого об'єкта не дивиться:

```python
cat = Animal('Мурка')
cat.__call__ = lambda: 'мяу'   # кладемо в cat.__dict__
cat.__call__()                 # 'мяу' — звичайний пошук атрибута знаходить
cat()                          # TypeError: 'Animal' object is not callable
```

### Підсумок у трьох рядках

```text
nums.append(4)   →  шукаємо в type(nums) = list  → list → object
list(...)        →  шукаємо в type(list) = type  → type → object     (не успадкування, а «є екземпляром»)
rex()            →  шукаємо в type(rex)  = Dog   → Dog → Animal → object
```

В інтерактивній карті клікни будь-який клас: блок «Клас теж об'єкт» показує обидва ланцюжки для нього.

---

## 🧭 Перевір розуміння

<details markdown="1">
<summary><code>type.__bases__</code> — це <code>(object,)</code>, а <code>type(object)</code> — це <code>type</code>. Хіба це не замкнене коло?</summary>

Ні, бо це два різні зв'язки. `type` **успадковується** від `object`, а `object` **є екземпляром** `type`. Коло виникає лише тоді, коли плутаєш стрілки.

</details>

<details markdown="1">
<summary>Чому <code>list.mro()</code> працює, а <code>[1, 2].mro()</code> — ні?</summary>

Методи об'єкта шукаються в його класі. Клас об'єкта `list` — `type`, і там є `mro`. Клас об'єкта `[1, 2]` — `list`, а в `list` і `object` методу `mro` немає.

</details>

<details markdown="1">
<summary>У класі <code>Dog</code> з'явився <code>__call__</code>. Чи зміниться створення <code>Dog('Бобік')</code>?</summary>

Ні. `Dog.__call__` діє на екземпляри. Виклик самого класу `Dog` обробляє `type.__call__`.

</details>

<details markdown="1">
<summary><code>callable(x)</code> повернув <code>True</code>. Чи гарантує це, що <code>x()</code> спрацює?</summary>

Ні. Він каже лише, що клас `x` має `__call__`. Виклик може впасти через аргументи або помилку всередині.

</details>

## Практика

- [Наслідування і поліморфізм](../../practice/05_oop/03_inheritance_polymorphism.ipynb) — базові класи й перевизначені методи з автоматичною перевіркою.
- [Що таке метаклас у Python: `type` і `__init_subclass__`](../08b_metaclasses.ipynb) — той самий `type`, але вже як інструмент.

## Документація Python

- [Клас `type`](https://docs.python.org/3/builtins/functions.html#type) — один аргумент повертає клас, три створюють новий.
- [`object.__call__`](https://docs.python.org/3/reference/datamodel.html#object.__call__) — що означає `x(...)`.

## Далі

**Точка росту.** Виклик класу приймає `type.__call__`, а далі працюють `__new__` і `__init__`. Але `Dog` не має власного `__init__`, його має `Animal`, а `__new__` взагалі лежить в `object`. У якому порядку Python обходить ці класи і коли проста схема пошуку бреше: [«`__new__`, `__init__` і MRO»](classes_model_lifecycle.md).
