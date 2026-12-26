---
title: "Ітератори, генератори й контекстні менеджери в Python"
description: "Чим ітератор відрізняється від ітерабельного об'єкта й генератора, як працюють yield, itertools, partial і контекстний менеджер with у Python."
---

# Ітератори, генератори й контекстні менеджери в Python

**Коротко.** Ітерабельний об'єкт (`list`, `range`) можна обійти багато разів, ітератор (`map`, `zip`, файл) — лише раз. Генератор — це ітератор, який створює функція з `yield`. Контекстний менеджер — об'єкт із `__enter__` і `__exit__`: `with` гарантує, що ресурс закриють навіть після помилки.

Анна рахує суму по `map(...)`, потім ще раз проходить по ньому, щоб надрукувати рядки, і не бачить жодного. Зі списком такого не бувало. «Подивись, що цей об'єкт пообіцяв», — радить Максим.

> **Головне питання глави:** які три обіцянки — «мене можна викликати», «мене можна обійти», «мене треба закрити» — дає об'єкт і де їх видно?

> Класи Python зсередини, глава 6 з 7 · 🔴 Advanced · попередня: [типи даних Python](classes_map_data.md) · [усі патерни](index.md)

Позначення на діаграмах (`<<abc>>`, `<|..`, `<|--`) — ті самі, що в [попередній главі](classes_map_data.md).

---

## 1. Що можна викликати: функція, метод, `partial`, дескриптори

**Функції, методи й інші викличні об'єкти**

```mermaid
classDiagram
    direction BT
    class Callable {
        <<abc>>
        +#95;#95;call#95;#95;(*args)
    }
    class function {
        +#95;#95;name#95;#95;
        +#95;#95;defaults#95;#95;
        +#95;#95;closure#95;#95;
        +#95;#95;get#95;#95;(obj) method
    }
    class method {
        bound method
        +#95;#95;self#95;#95; об'єкт
        +#95;#95;func#95;#95; функція
    }
    class builtin_function_or_method {
        len, print, sorted
    }
    class partial {
        <<functools>>
        +func
        +args
        +keywords
    }
    class _lru_cache_wrapper {
        <<functools>>
        +cache_info()
        +cache_clear()
    }
    Callable <|.. function
    Callable <|.. method
    Callable <|.. builtin_function_or_method
    Callable <|.. partial
    Callable <|.. _lru_cache_wrapper
    function ..> method : obj.f створює
```

**Дескриптори**

```mermaid
classDiagram
    direction BT
    class property {
        <<descriptor>>
        +fget / fset
        +setter(f)
    }
    class classmethod {
        <<descriptor>>
        прив'язує cls
    }
    class staticmethod {
        <<descriptor>>
        нічого не прив'язує
    }
    class cached_property {
        <<functools descriptor>>
        рахує один раз
    }
```

| Що | Приклад | Результат | Пояснення |
|---|---|---|---|
| функція і вбудована функція | `type(fare).__name__`, `type(len).__name__` | `function`, `builtin_function_or_method` | `len` написано на C |
| метод — прив'язана функція | `type(c.m)`, `type(C.m)` | `method`, `function` | через **клас** — функція, через **об'єкт** — метод |
| що всередині методу | `c.m.__self__ is c`, `c.m.__func__ is C.m` | `True True` | метод = функція + об'єкт |
| що лежить у класі | `type(C.__dict__["cm"])`, `["sm"]`, `["p"]` | `classmethod`, `staticmethod`, `property` | декоратори кладуть у клас **дескриптори** |
| `classmethod` | `C.cm()`, `c.cm()` | `'C' 'C'` | першим отримує клас — і через клас, і через об'єкт |
| `cached_property` | `c.heavy` двічі | «рахую heavy» друкується **раз** | результат кладеться в `c.__dict__` |
| `partial` | `night = partial(fare, per_km=18)`; `night(5)` | `130` | «заготовка» функції з частиною аргументів |
| `lru_cache` | `slow(2); slow(2); slow(3)`; `slow.cache_info()` | `hits=1, misses=2` | другий виклик з тим самим аргументом — з кешу |
| `functools.wraps` | `price.__name__`, `price.__wrapped__` | `price`, оригінал | декоратор зберігає ім'я і документацію |

> **Головне:** `@property`, `@classmethod`, `@staticmethod`, `@cached_property` — **дескриптори** ([точніша картина](classes_model_lifecycle.md), `Positive` у довіднику патернів). Тому вони поводяться по-різному через клас і через об'єкт.

---

## 2. Ітератор, ітерабельний об'єкт і генератор: у чому різниця

Це головна тема розділу [Ітератори: поглиблено](../../03_functions/09_iterators_advanced.ipynb). Два протоколи:

- **ітерабельний** (`Iterable`) — по ньому можна пройти: є `__iter__`, що повертає ітератор (для колекцій зазвичай новий);
- **ітератор** (`Iterator`) — «закладка»: є `__next__` і `__iter__`, що повертає **себе**. Пройти можна **один раз**.

**Протоколи, колекції й генератор**

```mermaid
classDiagram
    direction BT
    class Iterable {
        <<abc>>
        +#95;#95;iter#95;#95;() Iterator
    }
    class Iterator {
        <<abc>>
        +#95;#95;next#95;#95;() item
        +#95;#95;iter#95;#95;() self
    }
    class Generator {
        <<abc>>
        +send(value) item
        +throw(exc) item
        +close() None
    }
    class Collection {
        <<abc>>
        +#95;#95;len#95;#95;()
        +#95;#95;contains#95;#95;(x)
    }
    class list
    class range
    class dict
    class generator {
        def ... yield
        або генераторний вираз
    }
    Iterable <|-- Iterator
    Iterator <|-- Generator
    Iterable <|-- Collection
    Collection <|.. list
    Collection <|.. range
    Collection <|.. dict
    Generator <|.. generator
```

**Конкретні ітератори**

```mermaid
classDiagram
    direction BT
    class Iterator
    class list_iterator
    class enumerate
    class zip
    class map
    class filter
    Iterator <|.. list_iterator
    Iterator <|.. enumerate
    Iterator <|.. zip
    Iterator <|.. map
    Iterator <|.. filter
```

**Ітерація по списку, у зворотному порядку і по файлу**

```mermaid
classDiagram
    direction BT
    class Iterator
    class list
    class list_iterator
    class list_reverseiterator
    class TextIOWrapper {
        файл: рядок за рядком
    }
    Iterator <|.. list_iterator
    Iterator <|.. list_reverseiterator
    Iterator <|.. TextIOWrapper
    list ..> list_iterator : iter(list)
```

**Хто ітератор, а хто ні** (за `isinstance(obj, Iterator)`):

| Об'єкт | Ітератор? | Що це значить |
|---|---|---|
| `[]`, `range(3)`, `{}.items()` | ні | можна обходити багато разів |
| `iter([])`, `enumerate(...)`, `zip(...)`, `map(...)`, `filter(...)`, `reversed(...)` | так | **одноразові** |
| `(x for x in ...)`, результат виклику функції з `yield` | так | одноразові, і ще вміють `send`/`throw`/`close` |
| відкритий файл | так | після вичерпання потрібне повернення позиції (`seek(0)`), якщо файл підтримує позиціювання |

```python
it = iter([1, 2])
print(next(it), next(it), next(it, "кінець"))   # 1 2 кінець

m = map(str, [1, 2])
print(list(m), list(m))                          # ['1', '2'] []  ← вичерпано
```

**Генератор — ітератор зі станом.** Функція з `yield` не виконується одразу: виклик повертає об'єкт `generator`, який проходить чотири стани.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> GEN_CREATED : g = counter()
    GEN_CREATED --> GEN_SUSPENDED : next(g)
    GEN_SUSPENDED --> GEN_RUNNING : next(g) / g.send(x)
    GEN_RUNNING --> GEN_SUSPENDED : yield
    GEN_RUNNING --> GEN_CLOSED : return → StopIteration
    GEN_SUSPENDED --> GEN_CLOSED : g.close()
    GEN_SUSPENDED --> GEN_RUNNING : g.throw(exc)
    GEN_RUNNING --> GEN_CLOSED : необроблений виняток
```

```python
from inspect import getgeneratorstate

def counter():
    total = 0
    while True:
        got = yield total            # yield віддає total і чекає send(...)
        if got is None:
            break
        total += got
    return f"підсумок {total}"

g = counter()
print(getgeneratorstate(g), next(g), g.send(10), g.send(5), getgeneratorstate(g))
try:
    g.send(None)                     # break → return → StopIteration
except StopIteration as stop:
    print("StopIteration.value =", stop.value, getgeneratorstate(g))
```

```text
GEN_CREATED 0 10 15 GEN_SUSPENDED
StopIteration.value = підсумок 15 GEN_CLOSED
```

| Метод генератора | Що робить | Приклад |
|---|---|---|
| `next(g)` | виконує до наступного `yield` | перший `next` — завжди «завести» генератор |
| `g.send(x)` | передає `x` у генератор: `got = yield ...` отримує `x` | `g.send(10)` → `10` |
| `g.throw(exc)` | кидає виняток **усередині** генератора на місці `yield` | `g.throw(ValueError("стоп"))` → `ValueError` назовні, `finally` спрацював |
| `g.close()` | закриває: усередині виникає `GeneratorExit`, спрацьовує `finally` | після `close()` стан `GEN_CLOSED` |
| `yield from it` | віддає всі елементи `it` по черзі | `list(chain2([1], (2, 3)))` → `[1, 2, 3]` |
| `return value` | завершує; значення — у `StopIteration.value` | `"підсумок 15"` |

**`itertools` — набір готових ітераторів:**

| Функція | Приклад | Результат |
|---|---|---|
| `count(start, step)` + `islice` | `list(islice(count(10, 5), 3))` | `[10, 15, 20]` — нескінченний, тому обрізаємо |
| `chain(a, b)` | `list(chain([1], [2]))` | `[1, 2]` |
| `accumulate` | `list(accumulate([100, 50, 20]))` | `[100, 150, 170]` — накопичена сума |
| `pairwise` | `list(pairwise("абв"))` | `[('а', 'б'), ('б', 'в')]` |
| `groupby` | `groupby(["Поділ", "Поділ", "Оболонь", "Поділ"])` | `Поділ×2, Оболонь×1, Поділ×1` — групує лише **сусідні**; спершу сортуй |
| `takewhile` / `dropwhile` | `[1, 2, 5, 1]`, умова `x < 3` | `[1, 2]` / `[5, 1]` |
| `combinations` | `list(combinations("абв", 2))` | `[('а', 'б'), ('а', 'в'), ('б', 'в')]` |
| `zip_longest` | `zip_longest([1, 2], "а", fillvalue="-")` | `[(1, 'а'), (2, '-')]` — `zip` обрізав би до коротшого |

---

## 3. Контекстний менеджер і `with`: файл, `contextmanager`, `suppress`, `Lock`

```mermaid
classDiagram
    direction BT
    class AbstractContextManager {
        <<abc>>
        +#95;#95;enter#95;#95;() resource
        +#95;#95;exit#95;#95;(exc_type, exc, tb) bool
    }
    class TextIOWrapper {
        файл з open()
        +read() / readline()
        +write(s)
        +closed: bool
    }
    class StringIO {
        «файл» у пам'яті
        +getvalue() str
    }
    class _GeneratorContextManager {
        з @contextmanager
        код до yield = enter
        код після = exit
    }
    class suppress {
        ковтає вказані винятки
    }
    class redirect_stdout {
        print → в інший файл
    }
    class Lock {
        <<threading>>
        +acquire() / release()
    }
    AbstractContextManager <|.. TextIOWrapper
    AbstractContextManager <|.. StringIO
    AbstractContextManager <|.. _GeneratorContextManager
    AbstractContextManager <|.. suppress
    AbstractContextManager <|.. redirect_stdout
    AbstractContextManager <|.. Lock
```

```python
from contextlib import contextmanager, suppress

@contextmanager
def timer(name):
    print(f"старт {name}")
    try:
        yield name.upper()          # значення для `as`
    finally:
        print(f"стоп {name}")       # виконається завжди

with timer("звіт") as v:
    print("всередині", v)

with suppress(KeyError):
    {}["нема"]
print("після suppress")
```

```text
старт звіт
всередині ЗВІТ
стоп звіт
після suppress
```

| Клас | Що робить `__exit__` | Де в книзі |
|---|---|---|
| файл (`open`) | закриває файл; після `with` — `f.closed` → `True` | файли і JSON, класи |
| `@contextmanager` | виконує код після `yield` (у `finally`) | [Контекстні менеджери](../../04_program/07_context_managers.ipynb) |
| `suppress(KeyError)` | повертає `True` для `KeyError` — виняток проковтнуто | контекстні менеджери |
| `redirect_stdout(buf)` | повертає `print` назад у консоль | контекстні менеджери: `buf.getvalue()` → `'в буфер\n'` |
| `Lock` | відпускає замок навіть після винятку | конкурентність |

---

## 🧭 Перевір розуміння

<details markdown="1">
<summary>Чому <code>range(3)</code> можна обійти двічі, а <code>map(str, [1, 2])</code> — ні?</summary>

`range` ітерабельний: кожен `for` отримує від нього новий ітератор. `map` сам є ітератором і повертає себе, тож другий прохід продовжує з кінця.

</details>

<details markdown="1">
<summary>Навіщо перед <code>g.send(10)</code> викликати <code>next(g)</code>?</summary>

Щойно створений генератор ще не дійшов до жодного `yield`, тож значення нікому прийняти. `next(g)` доводить його до першого `yield`.

</details>

<details markdown="1">
<summary>Чому в <code>@contextmanager</code> код після <code>yield</code> кладуть у <code>finally</code>?</summary>

Виняток із блока `with` виникає саме на місці `yield`. Без `finally` прибирання не виконається.

</details>

<details markdown="1">
<summary><code>groupby</code> повернув район «Поділ» двічі. Це помилка?</summary>

Ні, він групує лише сусідні елементи. Спершу відсортуй за тим самим ключем.

</details>

## Практика

- [Функціональний Python](../../practice/03_functions/index.md) — декоратори, генератори й `itertools` з автоматичною перевіркою.
- [Програма: файли й контекстні менеджери](../../practice/04_program/index.md) — `with` і власні менеджери.

## Документація Python

- [`collections.abc`](https://docs.python.org/3/library/collections.abc.html) — таблиця обіцянок: які методи потрібні кожному протоколу.
- [`itertools`](https://docs.python.org/3/library/itertools.html) — усі готові ітератори з рецептами.
- [`contextlib`](https://docs.python.org/3/library/contextlib.html) — `contextmanager`, `suppress`, `redirect_stdout`.

## Далі

**Точка росту.** `with` закриє файл навіть після помилки, але сама помилка піде далі. Який виняток ловити, як перевірити код без справжньої мережі і що змінюється, коли той самий об'єкт чіпають чотири потоки: [«Ієрархія винятків, `Mock`, потоки»](classes_map_errors.md).
