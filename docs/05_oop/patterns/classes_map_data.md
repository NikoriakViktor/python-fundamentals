---
title: "Типи даних Python: змінні й незмінні, колекції, dataclass"
description: "Змінні та незмінні типи даних Python у таблицях: int, float, Decimal, str, list, tuple, dict, set, defaultdict, deque; dataclass чи NamedTuple."
---

# Типи даних Python: змінні й незмінні, колекції, `dataclass`

**Коротко.** Незмінні типи даних Python: `int`, `float`, `bool`, `str`, `tuple`, `range`, `frozenset`. Змінні: `list`, `dict`, `set`, `deque`. Методи змінних типів міняють сам об'єкт і часто повертають `None`, а методи незмінних повертають нове значення.

Анна рахує суму двох чеків і отримує `0.30000000000000004`. Потім сортує список і дістає `None`. Обидва рази помилки немає: класи зробили саме те, що обіцяли.

> **Головне питання глави:** як за класом значення передбачити, що станеться з даними?

> Класи Python зсередини, глава 5 з 7 · 🔴 Advanced · попередня: [`__new__`, `__init__` і MRO](classes_model_lifecycle.md) · [усі патерни](index.md)

Попередні чотири глави показали **механізм**: об'єкт, клас, `type`, методи, MRO. Ця й наступні дві глави — **карта конкретних класів**, з якими ти працюєш у книзі: числа, колекції, функції, ітератори й генератори, контекстні менеджери, винятки, класи для опису даних, тести і паралельність. Для кожного класу — головні методи і простий приклад зі справжнім виводом (Python 3.12).

Власні класи книги (`Order`, `Delivery`, `Passenger`, `Car`, `Dispatcher`…) як архітектурні патерни — у файлах `pattern_*.md` у цій папці, зміст і пояснення UML — [`index.md`](index.md), SOLID — [`solid_principles.md`](solid_principles.md).

Як читати діаграми цих глав:

- `<<protocol>>` / `<<abc>>` — не конкретний клас, а **обіцянка**: «вміє ці методи». У Python вона живе в `collections.abc`;
- `<|..` — клас **виконує** обіцянку (перевірка: `issubclass(list, Sequence)` → `True`);
- `<|--` — справжнє успадкування (є в `__mro__`).

## 1. Вбудовані класи Python: дев'ять родин

Це тематичні групи, а не класи в Python. Таблиця показує, які типи й інструменти належать до кожної родини.

| Родина | Де в книзі | Головне питання | Приклади |
|---|---|---|---|
| Числа | функції першого класу, класи | чому `0.1 + 0.2 != 0.3` і що з цим робити | `int`, `bool`, `float`, `Decimal` |
| Колекції | функції першого класу, класи, ітератори, структури даних | що змінюється на місці, а що повертає нове | `str`, `list`, `tuple`, `range`, `dict`, `set`, `frozenset`, `Counter`, `defaultdict`, `deque` |
| Усе, що викликається | функції першого класу, класи, `@property` і dunder | чим функція відрізняється від методу і від `partial` | `function`, `method`, `partial`, `property`, `classmethod`, `staticmethod` |
| Ітерація | ітератори | чому `map` можна пройти лише раз, а `list` — скільки завгодно | `Iterable`, `Iterator`, `Generator`, `map`, `zip`, `enumerate`, `itertools` |
| Контекстні менеджери | контекстні менеджери, конкурентність | хто гарантує закриття ресурсу | `файл`, `contextmanager`, `Lock` |
| Винятки | винятки, класи, pytest | який виняток ловити і чому не `Exception` | `BaseException`, `Exception` |
| Опис даних | функції першого класу, `@property` і dunder, жадібні алгоритми | коли `dataclass`, коли `NamedTuple`, коли `TypedDict` | `dataclass`, `NamedTuple`, `TypedDict` |
| Тести | pytest | як перевірити код, що ходить у мережу | `TestCase`, `Mock` |
| Паралельність | конкурентність | потік, пул, корутина — хто що робить | `Thread`, `Lock`, `Future`, `coroutine`, `Task` |

---

## 2. Числові типи даних: `int`, `bool`, `float`, `Decimal`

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
        точна десяткова арифметика
        +quantize(exp) Decimal
    }
    object <|-- int
    int <|-- bool
    object <|-- float
    object <|-- Decimal
```

| Що | Приклад | Результат | Пояснення |
|---|---|---|---|
| `bool` — підклас `int` | `type(True).__mro__` | `(bool, int, object)` | тому `True + True == 2` |
| похибка `float` | `0.1 + 0.2` | `0.30000000000000004` | двійковий дріб не вміє точно записати `0.1` |
| точні гроші | `Decimal("0.1") + Decimal("0.2")` | `0.3` | `Decimal` рахує в десятковій системі; створюй **з рядка** |
| кількість бітів | `(7).bit_length()` | `3` | `7 = 0b111` |
| ціле чи ні | `3.7.is_integer()` | `False` | |
| дріб | `(2.5).as_integer_ratio()` | `(5, 2)` | |
| банківське округлення | `round(2.5), round(3.5)` | `2 4` | `.5` округлюється до **парного** |

**Усі числа незмінні.** `x += 1` не змінює число, а прив'язує ім'я `x` до об'єкта з новим значенням ([ярлики, а не коробки](classes_mental_model.md)).

---

## 3. Рядок, список, кортеж і `range`: змінні й незмінні

🤔 **Як думаєш:** що збереже `prices = [3, 1, 2].sort()`?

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
        незмінний
        +split(sep) list
        +join(items) str
        +strip() str
        +startswith(p) bool
        +find(s) int
        +format(...) str
    }
    class tuple {
        незмінний
        +count(x) int
        +index(x) int
    }
    class range {
        незмінний, лінивий
        +start, stop, step
    }
    class list {
        змінний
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

| Клас | Приклад | Результат | Пояснення |
|---|---|---|---|
| `str` | `"a,b".split(",")`, `"-".join(["a", "b"])` | `['a', 'b'] a-b` | `split` і `join` — взаємно обернені |
| `str` | `"Поділ".startswith("По")`, `"борщ".find("щ")` | `True 3` | `find` повертає `-1`, якщо нема (на відміну від `index`) |
| `list` | `[3, 1, 2].sort()` | `None` | **змінює** список на місці і нічого не повертає |
| `list` | `sorted([3, 1, 2])` | `[1, 2, 3]` | повертає **новий** список |
| `tuple` | `(1, 2, 2).count(2)` | `2` | у кортежу лише два методи: `count`, `index` |
| `range` | `r = range(0, 10, 3)`; `list(r), len(r), 6 in r, r[1]` | `[0, 3, 6, 9] 4 True 3` | числа не зберігаються — обчислюються; `in` працює миттєво |

**`range` — послідовність, а не ітератор.** `isinstance(range(3), Sequence)` → `True`, `isinstance(range(3), Iterator)` → `False`. Тому `range` можна обійти скільки завгодно разів (див. [наступну главу](classes_map_behavior.md)).

---

## 4. Словники й множини: `dict`, `set`, `Counter`, `defaultdict`, `deque`

**Словники та їхні спеціалізації**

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

**Множини**

```mermaid
classDiagram
    direction BT
    class Set {
        <<abc>>
        +#95;#95;or#95;#95; об'єднання
        +#95;#95;and#95;#95; перетин
        +#95;#95;sub#95;#95; різниця
    }
    class set {
        змінна, не хешується
        +add(x)
        +discard(x)
    }
    class frozenset {
        незмінна, хешується
    }
    Set <|.. set
    Set <|.. frozenset
```

**Двобічна черга**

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

| Клас | Приклад | Результат | Пояснення |
|---|---|---|---|
| `dict` | `d.get("Ірпінь", 0)` | `0` | без `KeyError`, якщо ключа немає |
| `dict` | `d.setdefault("Ірпінь", 120)` | `120` | повертає значення і **додає**, якщо ключа не було |
| `dict` | `d \| {"Лісовий": 70}` | новий словник | `\|` (Python 3.9+) — злиття без зміни `d` |
| `dict_keys` | `ks = d.keys(); d["Оболонь"] = 80; ks` | `dict_keys(['Поділ', 'Оболонь'])` | це **живе вікно** в словник, а не копія |
| `set` | `{1, 2} \| {2, 3}`, `{1, 2} & {2, 3}`, `{1, 2} - {2, 3}` | `{1, 2, 3} {2} {1}` | об'єднання, перетин, різниця |
| `set` / `frozenset` | `set.__hash__`, `hash(frozenset({1}))` | `None`, число | `set` змінний — не ключ словника; `frozenset` — можна |
| `Counter` | `Counter("борщ борщ чай".split()).most_common(1)` | `[('борщ', 2)]` | частоти за один рядок (структури даних) |
| `defaultdict` | `dd = defaultdict(list); dd["Оля"].append("#1")` | `{'Оля': ['#1']}` | `__missing__` створює `[]` для нового ключа |
| `defaultdict` | `dd["нема"]` | `[]` — і ключ **з'явився** | пастка: навіть читання створює ключ |
| `OrderedDict` | `od.move_to_end("a")` | порядок `['b', 'a']` | основа LRU-кешу (структури даних) |
| `deque` | `deque([1, 2, 3], maxlen=3).append(4)` | `deque([2, 3, 4], maxlen=3)` | з обмеженням `maxlen` старі елементи випадають з іншого кінця |
| `deque` | потім `.appendleft(0)`, `.popleft()`, `.rotate(1)` | `[0, 2, 3]` → `0` → `[3, 2]` | обидва кінці за O(1) — черга (структури даних) |

**`heapq` і `bisect` — не класи, а функції над звичайним `list`.** `heapq.heappush(h, x)` тримає список як купу (мінімум на `h[0]`), `bisect.bisect(sorted_list, x)` шукає місце двійковим пошуком. У `Dispatcher` ([структури даних](../../06_algorithms/17d_dispatch_package.ipynb)) з них зроблено класи `MinHeap` і т. д. — див. [фасад](pattern_01_facade.md).

---

## 5. `dataclass`, `NamedTuple` чи `TypedDict`: що обрати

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
        під час роботи — звичайний dict
    }
    class Item_dc["@dataclass Item"] {
        +price: int
        +dish: str
        +tags: list = field(default_factory=list)
        +#95;#95;init#95;#95; / #95;#95;repr#95;#95; / #95;#95;eq#95;#95; генеруються
        +#95;#95;post_init#95;#95;() перевірки
    }
    tuple <|-- Delivery_nt
    dict <.. Ride_td : лише підказка типів
```

| | `NamedTuple` | `TypedDict` | `@dataclass` |
|---|---|---|---|
| що це під час роботи | **кортеж** (`__mro__[1]` → `tuple`) | **звичайний `dict`** (`type(ride)` → `dict`) | звичайний клас |
| змінюється? | ні | так | так; `frozen=True` — ні |
| перевіряє типи? | ні | ні — лише для mypy | ні; перевірки пиши в `__post_init__` |
| доступ | `d.fare`, `d[0]` | `ride["km"]` | `item.price` |
| коли брати | маленький незмінний запис | JSON-подібні словники (функції першого класу) | модель предметної області з поведінкою (`@property` і dunder) |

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

d = Delivery("Поділ")
print(d, d.fare, d[0], d._replace(fare=80), d._asdict())
print(Item(95, "вареники"), Item(95, "а") == Item(95, "б"), min(Item(95, "вареники"), Item(20, "чай")).dish)
```

```text
Delivery(district='Поділ', fare=60) 60 Поділ Delivery(district='Поділ', fare=80) {'district': 'Поділ', 'fare': 60}
Item(price=95, dish='вареники', tags=[]) True чай
```

**Деталі, що ламають код, якщо їх не знати:**

- `field(default_factory=list)` — **кожному** об'єкту свій список. `tags: list = []` у dataclass Python заборонить: спільний список для всіх — класична помилка.
- `@dataclass(order=True)` + `field(compare=False)`: `Item(95, "a") == Item(95, "b")` → `True`, порівнюється лише ціна.
- `@functools.total_ordering`: досить `__eq__` і `__lt__`, решту (`<=`, `>`, `>=`) Python допише.
- `__slots__ = ("x",)`: об'єкт без `__dict__` — менше пам'яті, але `s.y = 2` → `AttributeError: 'Slot' object has no attribute 'y'`.

---

## 🧭 Перевір розуміння

<details markdown="1">
<summary>Чому <code>Decimal(0.1)</code> гірший за <code>Decimal("0.1")</code>?</summary>

`0.1` уже є двійковим дробом із похибкою, і `Decimal` чесно збереже цю похибку. З рядка він бере рівно те, що написано.

</details>

<details markdown="1">
<summary>Метод повернув <code>None</code>. Що це, найімовірніше, каже про клас?</summary>

Що об'єкт змінюваний і метод змінив його на місці: `list.sort`, `list.append`, `set.add`.

</details>

<details markdown="1">
<summary>Анна перевіряє <code>if dd["Оля"]:</code> для <code>defaultdict(list)</code>, і в словнику з'являються порожні клієнти. Чому?</summary>

Читання через `[]` викликає `__missing__`, а той створює ключ. Для перевірки бери `"Оля" in dd` або `dd.get("Оля")`.

</details>

<details markdown="1">
<summary>Ціну поїздки треба зробити ключем словника. <code>list</code>, <code>tuple</code> чи <code>NamedTuple</code>?</summary>

`tuple` або `NamedTuple`: вони незмінні й хешуються, якщо хешуються їхні елементи. `NamedTuple` ще й має імена полів. `list` ключем бути не може.

</details>

## Практика

- [Основи мови](../../practice/02_basics/index.md) — списки, словники й множини з автоматичною перевіркою.
- [Магічні методи Python: задачі на `__add__`, `__eq__`, `__len__`](../../practice/05_oop/05_dunder_methods.ipynb) — `__eq__`, `__hash__` і класи-дані.

## Документація Python

- [Вбудовані типи](https://docs.python.org/3/builtins/stdtypes.html) — усі методи чисел, рядків і колекцій.
- [`collections`](https://docs.python.org/3/library/collections.html) — `Counter`, `defaultdict`, `OrderedDict`, `deque`.
- [`dataclasses`](https://docs.python.org/3/library/dataclasses.html) — `field`, `frozen`, `order`, `__post_init__`.

## Далі

**Точка росту.** Дані лежать на місці, і про кожен клас відомо, чи він змінюється. Але `map` після першого проходу порожній, файл треба закрити, а `partial` викликають, наче функцію. Це вже не про те, що об'єкт зберігає, а про те, що він уміє: [«Ітератори, генератори й контекстні менеджери»](classes_map_behavior.md).
