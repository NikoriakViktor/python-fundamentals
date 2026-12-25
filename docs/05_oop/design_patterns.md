---
title: "Патерни програмування на Python: з чого почати"
description: "Що таке патерн програмування і коли він потрібен: приклад на Python, у якому if/elif стає словником функцій, і таблиця «проблема, патерн, де прочитати»."
---

# Патерни програмування: з чого почати

[English](../en/05_oop/design_patterns.md) · **Українська**

Анна вже вміє писати класи, але вони народжуються «як вийшло». Сьогодні диспетчерська «Смачно + Таксі» просить нічний тариф, і Анна відкриває функцію, де всі ціни живуть поруч.

```python
def cost(kind, km):
    if kind == "distance":
        return 40 + 12 * km
    elif kind == "partner":
        return 60
    else:
        raise ValueError(f"невідомий тариф: {kind}")

print(cost("distance", 5), cost("partner", 5))
```

```text
100 60
```

«Допишу ще один `elif`», каже Анна. Максим питає: «А скільки разів ти вже відкривала цю функцію? І що зламається, якщо помилишся в чужому тарифі?»

> 🤔 **Як думаєш:** що в цій функції змінюється з кожним новим тарифом, а що лишається тим самим?

## Те, що змінюється, винось окремо

Змінюється формула. Вибір тарифу за назвою лишається. Тож кожна формула стає окремою функцією, а вибір стає словником.

```python
def by_distance(km):
    return 40 + 12 * km

def partner(km):
    return 60

def night(km):
    return by_distance(km) * 1.5

TARIFFS = {"distance": by_distance, "partner": partner, "night": night}

print(TARIFFS["distance"](5), TARIFFS["partner"](5), TARIFFS["night"](5))
```

```text
100 60 150.0
```

Нічний тариф додав одну функцію й один запис у словнику. Старі формули ніхто не чіпав. Максим усміхається: «Ти щойно написала Strategy».

**Патерн** — це назва для рішення, яке повторюється. Він не бібліотека й не готовий код, а домовленість про ролі: хто що знає і що можна замінити. Назва корисна двічі: колега розуміє задум з одного слова, а ти наперед знаєш, чим доведеться заплатити.

## Від проблеми до патерну

Шукай свою проблему ліворуч, а не гарну назву праворуч.

| Що болить | Патерн | У цій книзі | Повний розділ |
|---|---|---|---|
| `if/elif` обирає формулу | Strategy | [стратегія](patterns/pattern_03_strategy.md) | [Strategy](https://nikoriak.dev/python-architecture-patterns/behavioral/strategy/) |
| кожен метод перевіряє статус | State | [автомат станів](patterns/pattern_01_state_machine.md) | [State](https://nikoriak.dev/python-architecture-patterns/behavioral/state/) |
| об'єкт створюють із «сирого» рядка в десяти місцях | Factory Method | [фабричний метод](patterns/pattern_01_factory_method.md) | [Factory Method](https://nikoriak.dev/python-architecture-patterns/creational/factory_method/) |
| до функції треба додати журнал, кеш чи перевірку | Decorator | [декоратор](patterns/pattern_03_decorator.md) | [Decorator](https://nikoriak.dev/python-architecture-patterns/structural/decorator/) |
| порядок кроків той самий, деталі різні | Template Method | [шаблонний метод](patterns/pattern_01_template_method.md) | [Template Method](https://nikoriak.dev/python-architecture-patterns/behavioral/template_method/) |
| одна подія, багато реакцій | Observer | [callback](patterns/pattern_01_callback.md) | [Observer](https://nikoriak.dev/python-architecture-patterns/behavioral/observer/) |
| складна система потребує простого входу | Facade | [фасад](patterns/pattern_01_facade.md) | [Facade](https://nikoriak.dev/python-architecture-patterns/structural/facade/) |
| правила змішані з базою і SMS | порти й адаптери | [впровадження залежностей](patterns/pattern_01_dependency_injection.md) | [Чиста архітектура](https://nikoriak.dev/python-architecture-patterns/foundations/clean_architecture/) |

Якщо жоден рядок не схожий на твій код, патерн поки не потрібен. Проста функція краща за правильний патерн без проблеми.

## Повна історія: окрема книга

Матеріал цієї сторінки виріс у книгу [**«Архітектура і патерни на Python»**](https://nikoriak.dev/python-architecture-patterns/). Там той самий сервіс «Смачно + Таксі» проходить шлях від однієї заплутаної функції до ясних шарів:

- [чиста архітектура](https://nikoriak.dev/python-architecture-patterns/foundations/clean_architecture/), [UML](https://nikoriak.dev/python-architecture-patterns/foundations/uml/) і [SOLID](https://nikoriak.dev/python-architecture-patterns/foundations/solid/) з кодом;
- усі 23 патерни GoF: [породжувальні](https://nikoriak.dev/python-architecture-patterns/creational/), [структурні](https://nikoriak.dev/python-architecture-patterns/structural/) та [поведінкові](https://nikoriak.dev/python-architecture-patterns/behavioral/);
- [архітектурні патерни](https://nikoriak.dev/python-architecture-patterns/architecture/): Repository, Unit of Work, події;
- [рефакторинг сервісу крок за кроком](https://nikoriak.dev/python-architecture-patterns/refactoring/smachno_taxi/) і [як обрати патерн](https://nikoriak.dev/python-architecture-patterns/choosing/how_to_choose/).

## 🧭 Перевір розуміння

<details markdown="1">
<summary>Чому словник функцій легше розширювати, ніж <code>if/elif</code>?</summary>

Новий тариф додає функцію й запис у словнику. Код старих тарифів не змінюється, тож зламати його випадково важче.

</details>

<details markdown="1">
<summary>Що станеться, якщо звернутися до тарифу, якого немає в словнику?</summary>

`TARIFFS["weekend"]` кине `KeyError`. Стара функція давала зрозуміле повідомлення, тож у справжній програмі цю перевірку варто повернути.

</details>

<details markdown="1">
<summary>Коли <code>if/elif</code> кращий за Strategy?</summary>

Коли варіантів два й вони рідко змінюються. Тоді весь вибір видно в одному місці.

</details>

## Практика

[Патерни на задачах кафе й доставки](../practice/05_oop/07_patterns.ipynb)

## Документація Python

- [Functional Programming HOWTO](https://docs.python.org/3/howto/functional.html): функції як значення.
- [functools](https://docs.python.org/3/library/functools.html): `partial`, `cache`, `singledispatch`, з якими багато патернів стають коротшими.

## Далі

[Ієрархія пошуку атрибутів у Python](getattribute.md), а потім [карта патернів книги](patterns/index.md).
