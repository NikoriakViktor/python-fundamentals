---
title: "Функції й методи в Python: lambda, classmethod, staticmethod"
description: "Чим метод відрізняється від функції в Python: def, lambda, замикання, bound method, classmethod і staticmethod — шість прикладів зі справжнім виводом."
---

# Функції й методи в Python: `lambda`, `classmethod`, `staticmethod`

**Коротко.** Функція в Python — звичайний об'єкт класу `function`. Метод — це функція, що лежить у класі, а bound method — пара «функція + об'єкт», яка сама підставляє `self`. `@classmethod` отримує першим клас (`cls`), `@staticmethod` — нічого.

Анна зберегла `finish = front.close`. Каса лишилася відкритою.

— Я ж написала `close`.

— Ти записала в телефоні номер каси, — пояснив Максим. — Дзвінок буде, коли додаси дужки. У `finish` вже є і дія, і адресат. Перевір `finish.__self__ is front`. Побачиш `True`.

— Тоді навіть якщо я перейду на кухню й викличу `finish()`, закриється каса в залі.

Той самий дослід Анна повторює з `bark = rex.speak`. Коли вона викличе `bark()`, чий голос почує?

> **Головне питання глави:** що саме створює `def` і де метод запам'ятовує свій об'єкт?

> Класи Python зсередини, глава 2 з 7 · 🟢 Beginner · попередня: [класи, об'єкти й `self`](classes_mental_model.md) · [усі патерни](index.md)

**Беремо з попередніх глав.** Класи, на яких тримаються всі приклади:

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return '...'


class Dog(Animal):
    def speak(self):
        return 'Гав!'


class Order:
    def __init__(self, number):
        self.number = number

    @classmethod
    def from_line(cls, line):
        return cls(int(line))

    @staticmethod
    def meal_type(hour):
        return 'обід' if hour < 16 else 'вечеря'


rex = Dog('Рекс')
```

---

## 1. Функція в Python — теж об'єкт

🤔 **Як думаєш:** чи можна дописати атрибут до функції, як до звичайного об'єкта: `apply_discount.calls = 0`?

Функція ([«Функції першого класу в Python: функція як об'єкт»](../../03_functions/04_function_objects.ipynb)) — такий самий об'єкт, як `540` чи `[1, 2]`. Її створює оператор `def`, а її клас — `function`:

```python
def apply_discount(bill, percent=10):
    """Знижка на чек."""
    return round(bill * (1 - percent / 100), 2)

print(type(apply_discount))          # <class 'function'>
print(type(apply_discount).__bases__) # (<class 'object'>,)
print(apply_discount.__name__)       # apply_discount
print(apply_discount.__defaults__)   # (10,)   — значення за замовчуванням живуть в об'єкті
print(apply_discount(540.0))         # 486.0   — виклик = function.__call__
apply_discount.calls = 0             # у функції є свій __dict__!
print(apply_discount.__dict__)       # {'calls': 0}
```

**Методи — це функції, що лежать у класі.** Коли пишеш `rex.speak` **без дужок**, Python бере функцію з `Dog.__dict__` і загортає її разом з `rex` в об'єкт `method` (bound method):

```python
print(type(Dog.__dict__['speak']))   # <class 'function'>  — у класі лежить звичайна функція
bark = rex.speak                     # дужок немає: метод ще НЕ викликано
print(type(bark))                    # <class 'method'>
print(bark.__self__ is rex)          # True  — до кого прив'язано (майбутній self)
print(bark.__func__ is Dog.speak)    # True  — яка функція всередині
print(bark())                        # Гав!  — те саме, що Dog.speak(rex)
print(rex.speak is rex.speak)        # False — кожне звернення створює НОВИЙ method
```

```mermaid
flowchart TD
    def["def speak(self): ...<br>у тілі class Dog"] -- "створює" --> fn["функція speak<br>лежить у Dog.#95;#95;dict#95;#95;<br>type: function"]
    rex["rex"] -- "rex.speak" --> get{"function.#95;#95;get#95;#95;(rex)"}
    fn --> get
    get --> bm["bark: bound method<br>#95;#95;func#95;#95; = Dog.speak<br>#95;#95;self#95;#95; = rex"]
    bm -- "bark()" --> call["Dog.speak(rex)<br>→ 'Гав!'"]
```

Ось звідки береться `self`: bound method пам'ятає об'єкт (`__self__`) і підставляє його першим аргументом.

| Об'єкт | `type(...)` | Звідки береться | Чи можна викликати `(...)` |
|---|---|---|---|
| `apply_discount` | `function` | `def` | ✅ у `function` є `__call__` |
| `lambda x: x` | `function` | `lambda` | ✅ |
| `len` | `builtin_function_or_method` | вбудована, написана на C | ✅ |
| `Dog.speak` | `function` | `def` у тілі класу | ✅ але `self` треба передати самому: `Dog.speak(rex)` |
| `rex.speak` | `method` | `function.__get__` при зверненні через об'єкт | ✅ `self` підставляється сам |

---

## 2. `def`, `lambda`, замикання, `classmethod` і `staticmethod`: шість прикладів

**1. `def` — створення функції.** Рядок `def` тіло **не виконує**, а лише створює об'єкт-функцію і вішає на нього ярлик:

```python
def apply_discount(bill, percent=10):   # тут тіло НЕ виконується
    """Знижка на чек."""
    return round(bill * (1 - percent / 100), 2)

print(type(apply_discount))   # <class 'function'>  — об'єкт уже є
print(apply_discount(540.0))  # 486.0  — тіло виконується лише при виклику
d = apply_discount            # ще один ярлик на той самий об'єкт
print(d is apply_discount)    # True
```

**2. `lambda` — функція одним виразом.** Створює такий самий `function`, тільки без імені:

```python
half = lambda bill: bill * 0.9
print(type(half), half.__name__)  # <class 'function'> <lambda>
print(half(540))                  # 486.0
```

**3. Замикання — функція, яку створює інша функція.** Кожен виклик фабрики створює **нову** функцію зі **своєю** пам'яттю:

```python
def make_counter():
    count = 0
    def next_id():          # створюється ЩОРАЗУ, коли викликають make_counter()
        nonlocal count
        count += 1
        return count
    return next_id

a = make_counter()
b = make_counter()
print(a(), a(), b())        # 1 2 1
print(a is b)               # False — дві різні функції
```

**4. Метод — функція, що лежить у класі.** Тіло класу виконується один раз, і `def` кладе функцію в `Dog.__dict__`:

```python
class Dog(Animal):
    def speak(self):            # звичайна функція…
        return 'Гав!'

print(type(Dog.__dict__['speak']))  # <class 'function'>  …що лежить у класі
rex = Dog('Рекс')
print(Dog.speak(rex))   # Гав! — через клас self передаємо самі
print(rex.speak())      # Гав! — через об'єкт self підставляється сам
```

**5. Bound method — метод, прив'язаний до об'єкта.** `rex.speak` без дужок — це метод, який уже пам'ятає `rex`:

```python
bark = rex.speak        # дужок немає — ще НЕ викликано
print(bark())           # Гав!  — self = rex
```

**6. `@classmethod` і `@staticmethod`** — інший перший аргумент:

| Вид | Перший аргумент | Приклад |
|---|---|---|
| звичайний метод | `self` — об'єкт | `order.total()` |
| `@classmethod` | `cls` — клас | `Order.from_line('7')` — альтернативний конструктор |
| `@staticmethod` | — нічого | `Order.meal_type(12)` — правило без даних об'єкта |

---

## 3. Bound method: що відбувається всередині

| Що пишемо | Що створюється | Деталі |
|---|---|---|
| `def f(x, k=10): ...` | `function` з `__code__` (рецепт), `__globals__`, `__defaults__`, `__name__`, `__dict__` | `__defaults__ = (10,)` обчислюється **один раз** при `def` — звідси пастка `def f(items=[])` |
| `lambda x: ...` | той самий `function`, `__name__ == '<lambda>'` | тіло читає змінні **в момент виклику** (пастка нижче) |
| `make_counter()` | новий `function` з тим самим `__code__`, але своїм `__closure__` | `a.__code__ is b.__code__` → `True`; `count` живе в комірці (cell) |
| `class Dog: def speak` | тіло класу → словник `ns` → `type('Dog', (Animal,), ns)` | `Dog.speak is Dog.__dict__['speak']` → `True` |
| `rex.speak` | `Dog.__dict__['speak'].__get__(rex, Dog)` → новий `method` | `__func__ is Dog.speak`, `__self__ is rex`; `rex.speak is rex.speak` → `False` |
| `@classmethod` / `@staticmethod` | обгортки-дескриптори в `__dict__` класу | `__get__` дає `method` з `__self__ = cls` / саму функцію |

```python
# Пастка пізнього зв'язування в lambda
fs = [lambda: i for i in range(3)]
print([f() for f in fs])          # [2, 2, 2] — i читається при виклику
fs = [lambda i=i: i for i in range(3)]
print([f() for f in fs])          # [0, 1, 2] — i=i фіксує значення при створенні

# Без nonlocal замикання ламається
def make_counter():
    count = 0
    def next_id():
        count += 1                # UnboundLocalError: count стала локальною
        return count
    return next_id

# Bound method вручну — саме це робить rex.speak
f = Dog.__dict__['speak']
bark = f.__get__(rex, Dog)
print(bark.__self__ is rex, bark.__func__ is f)   # True True

# classmethod прив'язується до класу навіть через об'єкт
print(type(Order.__dict__['from_line']))   # <class 'classmethod'>
print(Order.from_line.__self__)            # <class 'Order'>
print(type(Order.meal_type))               # <class 'function'>
```

У карті ці шість прикладів покроково є на вкладці **«2. Як створюються»**: група «Функції» та група «Методи», для кожного рівня окремі кроки.

---

## 🧭 Перевір розуміння

<details markdown="1">
<summary>Чому <code>rex.speak is rex.speak</code> дає <code>False</code>?</summary>

Кожне звернення через крапку викликає `__get__` функції і створює новий bound method. Функція всередині (`__func__`) при цьому одна.

</details>

<details markdown="1">
<summary>Коли обчислюється значення за замовчуванням <code>percent=10</code>?</summary>

Один раз, коли виконується `def`. Воно лежить у `__defaults__`. Тому `def f(items=[])` дає один список на всі виклики.

</details>

<details markdown="1">
<summary>Два лічильники з <code>make_counter()</code> мають спільний код. Чому вони не заважають один одному?</summary>

`__code__` у них спільний, а `__closure__` у кожного свій: кожен виклик фабрики створює нову комірку `count`.

</details>

<details markdown="1">
<summary>Що буде першим аргументом у <code>Order.from_line('7')</code> і в <code>Order(7).from_line('7')</code>?</summary>

В обох випадках клас `Order`: `@classmethod` прив'язується до класу навіть тоді, коли його викликали через об'єкт.

</details>

## Практика

- [Класи та екземпляри](../../practice/05_oop/01_classes_instances.ipynb) — методи й альтернативні конструктори з автоматичною перевіркою.
- [Області видимості та замикання](../../practice/05_oop/04_encapsulation_scope.ipynb) — `nonlocal` і функції, що пам'ятають свій стан.

## Документація Python

- [Модель даних: типи, які можна викликати](https://docs.python.org/3/reference/datamodel.html#callable-types) — атрибути функцій і методів: `__func__`, `__self__`, `__closure__`.
- [Дескриптори: функції й методи](https://docs.python.org/3/howto/descriptor.html#functions-and-methods) — як `__get__` підставляє `self`.

## Далі

**Точка росту.** Функцію викликають дужками, і метод теж. Але `Dog('Рекс')` — такі самі дужки, хоча `Dog` не функція, а клас. Хто приймає цей виклик і чому `rex()` натомість падає: [`type`, метаклас і «object is not callable»](classes_model_type.md).
