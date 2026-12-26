---
title: "__new__ і __init__ у Python, MRO та UML-діаграма класів"
description: "Різниця між __new__ і __init__ у Python, що таке MRO і алгоритм C3, порядок пошуку атрибутів із дескрипторами та як читати UML-діаграму класів."
---

# `__new__` і `__init__` у Python, MRO та UML-діаграма класів

**Коротко.** `__new__` створює порожній об'єкт, `__init__` заповнює його даними; обидва викликає `type.__call__`. MRO (method resolution order) — це порядок класів, у якому Python шукає метод: спершу клас об'єкта, потім його батьки. Побачити його можна через `Dog.__mro__`.

Рядок `rex = Dog('Рекс')` проходить через три класи: `type` приймає виклик, `object` створює порожній об'єкт, `Animal` заповнює його. Анна хоче побачити весь шлях, а не здогадуватися. Для цього потрібна карта: який клас що вміє.

> **Головне питання глави:** через які класи проходить один рядок коду і де проста схема пошуку перестає бути правдою?

> Класи Python зсередини, глава 4 з 7 · 🔴 Advanced · попередня: [`type`, метаклас і «object is not callable»](classes_model_type.md) · [усі патерни](index.md)

---

## 1. UML-діаграма класів: як читати

Як читати:

- `object <|-- int` — `int` **успадковується** від `object`;
- `+append(x) None` — метод `append` повертає `None`, бо **змінює сам список**;
- `+upper() str` — метод повертає **новий** рядок, старий не змінюється.

**Базовий клас, метаклас і власні класи**

```mermaid
classDiagram
    direction BT
    class object {
        +#95;#95;new#95;#95;(cls) новий екземпляр
        +#95;#95;init#95;#95;(self) None
        +#95;#95;str#95;#95;(self) str
        +#95;#95;repr#95;#95;(self) str
        +#95;#95;eq#95;#95;(self, other) bool
        +#95;#95;hash#95;#95;(self) int
        +#95;#95;class#95;#95; клас об'єкта
    }
    class type {
        +#95;#95;call#95;#95;(cls, args) екземпляр
        +#95;#95;new#95;#95;(mcs, name, bases, ns) клас
        +#95;#95;mro#95;#95; порядок пошуку
        +#95;#95;bases#95;#95; батьки
        +mro() list
    }
    class Animal {
        +name: str
        +#95;#95;init#95;#95;(self, name) None
        +speak(self) str
        +describe(self) str
    }
    class Dog {
        +speak(self) str  перевизначено
        +fetch(self) str  новий метод
    }
    object <|-- type
    object <|-- Animal
    Animal <|-- Dog
```

**Числа і рядки**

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
        +#95;#95;repr#95;#95;() str True або False
    }
    class str {
        +#95;#95;len#95;#95;() int
        +#95;#95;getitem#95;#95;(i) str
        +#95;#95;str#95;#95;() str
        +upper() новий str
        +replace(old, new) новий str
        +split(sep) list
        +join(items) новий str
    }
    object <|-- int
    int <|-- bool
    object <|-- str
```

**Колекції**

```mermaid
classDiagram
    direction BT
    class object
    class list {
        +#95;#95;init#95;#95;(iterable) None
        +#95;#95;len#95;#95;() int
        +#95;#95;getitem#95;#95;(i) елемент
        +#95;#95;repr#95;#95;() str
        +append(x) None ЗМІНЮЄ список
        +extend(items) None ЗМІНЮЄ список
        +pop(i) елемент ЗМІНЮЄ список
        +sort() None ЗМІНЮЄ список
        +#95;#95;hash#95;#95; None, тому не хешується
    }
    class tuple {
        +#95;#95;len#95;#95;() int
        +#95;#95;getitem#95;#95;(i) елемент
        +#95;#95;repr#95;#95;() str
        +count(x) int
        +index(x) int
    }
    object <|-- list
    object <|-- tuple
```

**Що видно з цієї схеми:**

| Факт | Перевірка | Наслідок |
|---|---|---|
| У `list`, `tuple`, `int` немає власного `__str__` | `'__str__' in list.__dict__` → `False` | `print([1, 2])` бере `object.__str__`, а той викликає `list.__repr__` |
| У `tuple` немає власного `__init__` | `'__init__' in tuple.__dict__` → `False` | кортеж повністю створюється в `__new__`, бо він незмінний |
| У `list` `__hash__ = None` | `list.__hash__ is None` → `True` | список не можна зробити ключем `dict` |
| У `Dog` є лише `speak` і `fetch` | `Dog.__dict__` | `__init__` і `describe` `Dog` **успадковує** від `Animal` |
| `bool` — підклас `int` | `bool.__mro__` → `(bool, int, object)` | `True + True == 2` |

**Методи за тим, що вони роблять з об'єктом:**

| Тип | Змінює сам об'єкт | Повертає новий об'єкт або значення |
|---|---|---|
| `list` | `append`, `extend`, `insert`, `pop`*, `remove`, `sort`, `reverse`, `clear` | `copy`, `count`, `index`, `+`, зріз `[a:b]` |
| `tuple` | — (незмінний) | `count`, `index`, `+`, зріз |
| `str` | — (незмінний) | `upper`, `lower`, `replace`, `strip`, `split`, `join` |
| `int` | — (незмінний) | `+`, `*`, `bit_length`, `to_bytes` |

\* `pop` змінює список **і** повертає вилучений елемент.

---

## 2. `__new__` і `__init__`: як створюється об'єкт

Що відбувається, коли ти пишеш `rex = Dog('Рекс')`, а потім `rex.speak()` і `rex.describe()`:

**Створення екземпляра**

```mermaid
sequenceDiagram
    autonumber
    participant C as Код
    participant T as type
    participant O as object
    participant A as Animal
    C->>T: Dog('Рекс')
    T->>O: #95;#95;new#95;#95;(Dog) за MRO
    O-->>T: новий екземпляр rex
    T->>A: #95;#95;init#95;#95;(rex, 'Рекс') за MRO
    Note over A: rex.name = 'Рекс'
    A-->>T: None
    T-->>C: готовий rex
```

**Пошук та виклик методів**

```mermaid
sequenceDiagram
    autonumber
    participant C as Код
    participant R as rex
    participant D as Dog
    participant A as Animal
    C->>R: rex.speak()
    R->>R: у просторі імен rex немає speak
    R->>D: знайдено speak у Dog
    D-->>C: Dog.speak(rex) → 'Гав!'
    C->>R: rex.describe()
    R->>D: у Dog немає describe
    D->>A: знайдено describe
    A-->>C: Animal.describe(rex)
```

У першій схемі показано типовий виклик `type.__call__(Dog, 'Рекс')` зі стандартним метакласом. У другій застосовано спрощений пошук атрибутів; точний порядок із дескрипторами — у розділі 3.

Код, яким можна перевірити кожен крок:

```python
class Animal:
    def __init__(self, name):
        print(f'  Animal.__init__: self.name = {name!r}')
        self.name = name

    def speak(self):
        return '...'

    def describe(self):
        return f'{self.name} каже {self.speak()}'


class Dog(Animal):
    def speak(self):            # перевизначаємо метод батька
        return 'Гав!'

    def fetch(self):            # новий метод, якого немає в Animal
        return f'{self.name} приносить палицю'


print('Створюємо rex:')
rex = Dog('Рекс')

print('rex.__dict__   =', rex.__dict__)                 # {'name': 'Рекс'}
print('Dog.__dict__   =', [k for k in Dog.__dict__ if not k.startswith('__')])  # ['speak', 'fetch']
print('Dog.__mro__    =', [c.__name__ for c in Dog.__mro__])  # ['Dog', 'Animal', 'object']
print('rex.speak()    =', rex.speak())                  # Гав!  — з Dog
print('rex.describe() =', rex.describe())               # Рекс каже Гав!  — з Animal, але speak з Dog
print('str(rex)       =', str(rex)[:25], '...')         # <__main__.Dog object ... — з object
```

**Той самий механізм працює і для вбудованих типів:**

| Виклик | Де знайдено реалізацію | Результат |
|---|---|---|
| `nums.append(4)` | `list.append` | Змінює список, повертає `None` |
| `str(nums)` | `object.__str__` → `list.__repr__` | Рядок із вмістом списку |
| `t.append(4)` для `tuple` | Немає ні в `tuple`, ні в його базових класах | `AttributeError` |

---

## 3. MRO і порядок пошуку атрибутів: точна картина

🤔 **Як думаєш:** у класі є `@property name`, а в `b.__dict__` хтось поклав власне `'name'`. Що надрукує `b.name`?

Схеми перших глав навмисно спрощені. Ось що відбувається насправді:

| Спрощення | Як насправді | Перевірка |
|---|---|---|
| «Атрибут шукається: `obj.__dict__` → клас → MRO» | спершу **дескриптори даних** у класі (`@property`), потім `obj.__dict__`, потім решта атрибутів класу | `property` перемагає запис у `obj.__dict__` (див. нижче) |
| «`Клас(...)` = `__new__`, потім `__init__`» | `__init__` викликається, **лише** якщо `__new__` повернув екземпляр цього класу | `__new__` повертає `42` → `__init__` пропущено |
| «`copy()` створює новий список» | копія **поверхнева**: новий лише зовнішній список, вкладені об'єкти спільні | `c[0] is nums[0]` → `True` |
| «Кортеж незмінний — отже хешується» | хешується, лише якщо **всі елементи** хешовані | `hash(([1, 2], 540))` → `TypeError` |
| «`object.__eq__` порівнює `is`» | для різних об'єктів повертає `NotImplemented`; тоді `==` пробує `other.__eq__` і в підсумку дає `False` | `object.__eq__(x, y)` → `NotImplemented` |
| «MRO — це ланцюжок батьків» | для множинного успадкування Python будує MRO **алгоритмом C3** | `class S(Q, R)`, де `Q` і `R` успадковують `P` → `S, Q, R, P, object` |

```python
# 1. Дескриптор даних (property) сильніший за __dict__ екземпляра
class B:
    @property
    def name(self):
        return 'з property'

b = B()
b.__dict__['name'] = 'з __dict__'
print(b.name)          # з property

# 2. __init__ не викликається, якщо __new__ повернув «чужий» об'єкт
class C:
    def __new__(cls):
        return 42
    def __init__(self):
        print('INIT')  # не надрукується

print(C())             # 42

# 3. Поверхнева копія
nums = [[1, 2], 540]
c = nums.copy()
c[0].append(3)
print(nums)                       # [[1, 2, 3], 540] — вкладений список спільний
print(c is nums, c[0] is nums[0]) # False True

# 4. Хеш кортежу
print(hash((540, 320)) is not None)  # True
# hash(([1, 2], 540))                # TypeError: unhashable type: 'list'

# 5. object.__eq__ і NotImplemented
class A:
    pass

x, y = A(), A()
print(object.__eq__(x, y), x == y)   # NotImplemented False

# 6. C3: множинне успадкування
class P: pass
class Q(P): pass
class R(P): pass
class S(Q, R): pass

print([k.__name__ for k in S.__mro__])  # ['S', 'Q', 'R', 'P', 'object']
```

**Чому тоді ті схеми не «неправильні»?** Для класів без `property`, без множинного успадкування й без незвичного `__new__` вони дають той самий результат, що й Python. Точна картина потрібна, коли з'являються ці інструменти: розділи [Наслідування і поліморфізм](../03_inheritance_polymorphism.ipynb) (множинне успадкування, `super`) і [dunder-методи](../07_property_dunder.ipynb).

---

## 4. Інтерактивна карта класів

Файл `classes_object_map.html` (відкривається в будь-якому браузері, інтернет не потрібен):

- **Перемикач рівня** 🟢 Beginner / 🔴 Advanced — на Beginner приховано метаклас, bound methods і деталі пошуку; на Advanced видно все плюс блок «Межі моделі»;

- **Дерево класів** — клікни клас, щоб побачити його **власні** та **успадковані** методи і що кожен робить з об'єктом;
- **Як створюються** — покроково: об'єкт класу (`Dog('Рекс')` → `__new__` → `__init__`), функції (`def`, `lambda`, замикання) і методи (метод у класі, bound method, `@classmethod` / `@staticmethod`);
- **Пошук методу** — обери об'єкт і метод, і карта покаже шлях пошуку за MRO та де саме метод знайдено.
- **Функції та bound methods** — об'єкти `apply_discount`, `next_id` (замикання) і `bark = rex.speak`;
- **Клас теж об'єкт** — для кожного класу два ланцюжки пошуку: для екземплярів і для самого класу (через `type`).

---

## 🧭 Перевір розуміння

<details markdown="1">
<summary><code>rex.describe()</code> узято з <code>Animal</code>, а всередині надруковано «Гав!» з <code>Dog</code>. Чому?</summary>

`describe` викликає `self.speak()`, а `self` — це `rex`. Пошук `speak` починається знову з класу `rex`, тобто з `Dog`.

</details>

<details markdown="1">
<summary>Чому в <code>tuple</code> немає власного <code>__init__</code>?</summary>

Кортеж незмінний, тож заповнити його після створення вже не можна. Усі елементи він отримує в `__new__`.

</details>

<details markdown="1">
<summary>Чому <code>__new__</code>, що повертає <code>42</code>, скасовує <code>__init__</code>?</summary>

`type.__call__` викликає `__init__` лише для екземпляра цього класу. `42` — це `int`, тож ініціалізувати нічого.

</details>

<details markdown="1">
<summary><code>class S(Q, R)</code>, а <code>Q</code> і <code>R</code> успадковують <code>P</code>. Чому <code>P</code> стоїть у MRO після <code>R</code>, а не після <code>Q</code>?</summary>

Алгоритм C3 ставить кожен клас перед його батьками. `P` — батько `R`, тому має йти після нього. Так `R` може перевизначити метод `P`.

</details>

## Практика

- [Наслідування і поліморфізм](../../practice/05_oop/03_inheritance_polymorphism.ipynb) — MRO і `super()` з автоматичною перевіркою.
- [`@property` і дескриптори Python: задачі з розв'язками](../../practice/05_oop/06_property_descriptors.ipynb) — той випадок, коли клас сильніший за `__dict__`.

## Документація Python

- [`object.__new__` і `object.__init__`](https://docs.python.org/3/reference/datamodel.html#object.__new__) — коли `__init__` не викликається.
- [Порядок розв'язання методів (MRO)](https://docs.python.org/3/howto/mro.html) — алгоритм C3 з прикладами.
- [Виклик дескрипторів](https://docs.python.org/3/howto/descriptor.html#overview-of-descriptor-invocation) — точний порядок пошуку атрибута.

## Далі

**Точка росту.** Механізм тепер відомий до кінця. Але щодня Анна бере не `Dog`, а готові класи: `list`, `dict`, `Counter`, `Decimal`. Який з них змінюється на місці, який повертає нове і який обрати для грошей чи запису замовлення: [«Типи даних Python»](classes_map_data.md).
