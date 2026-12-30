---
title: "Патерни програмування на Python: з чого почати"
description: "Що таке патерн програмування і коли він потрібен: приклад на Python, у якому if/elif стає словником функцій, і таблиця «проблема, патерн, де прочитати»."
---

# Патерни програмування: з чого почати

[English](../en/05_oop/design_patterns.md) · **Українська**

## Два купони на одну вечерю

Анна обрала столик біля вікна в «Смачно». Коли Максим потягнувся по рахунок, вона притримала його руку.

— Пам’ятаєш, хто кого запросив?

— Пам’ятаю. Я хотів подивитися, чи вистачить нам ще на пиріг.

Ірина поклала перед ними два купони. Один давав знижку 10 грн, другий — 10 % із заокругленням знижки вниз до цілої гривні. Скористатися можна було одним.

— Бери будь-який, — сказала Анна. — Я вчора перевірила обидва на ста гривнях. Виходить дев’яносто.

Максим розгорнув рахунок на двох. Там було 200 грн.

**Обери купон до запуску коду.** Скільки залишиться заплатити за кожним?

```python
def fixed(amount):
    return min(10, amount)

def tenth(amount):
    return amount // 10

for bill in (100, 200):
    print(bill - fixed(bill), bill - tenth(bill))
```

```text
90 90
190 180
```

Анна пересунула десятивідсотковий купон до Ірини.

— Я знаю, який вигідніший сьогодні. Але вчора обидві перевірки пройшли. Якби я випадково прив’язала до обох кнопок одну й ту саму знижку, я б цього навіть не помітила. **Що ж я тоді перевірила?**

Знайди ще одну суму, на якій помилка залишиться непоміченою, і одну, яка її виявить.

<details markdown="1">
<summary>Максим підсуває меню</summary>

— Додай до ста гривень одну. Десята частина зі заокругленням униз усе ще десять. А тепер додай десять. Який рядок обчислення ти змінила б, якби завтра Ірина принесла купон на 15 %?

</details>

— Я перевірила одну точку, де правила збігаються. Залишу в касі віднімання, а правило передаватиму окремо. Нехай кожна функція повертає **розмір знижки**. Тоді каса завжди знає, що з цим числом робити.

— Це називають **стратегією**. У Python такою стратегією може бути звичайна функція.

```python
def due(amount, discount):
    return amount - discount(amount)

assert due(101, fixed) == due(101, tenth) == 91
assert due(110, fixed) == 100
assert due(110, tenth) == 99
assert due(200, tenth) == 180
```

Анна розрахувалася й поклала телефон екраном донизу.

— То як щодо пирога?

— Я вже замовив. Одну порцію й дві виделки.

## Інша задача для тієї самої ідеї

Наступного дня диспетчерська «Смачно + Таксі» попросила додати нічний тариф. За ті самі п’ять кілометрів він має коштувати в півтора раза більше за звичайний тариф за відстанню. Партнер і далі бере фіксовані 60 грн.

Анна відкрила старий код. Спробуй розділити вибір тарифу й обчислення ціни, перш ніж читати її варіант.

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

— Тут функція вже повертає **повну ціну поїздки**. Якщо передам її в `due`, каса відніме вартість поїздки як знижку. Краще зроблю окремий словник тарифів.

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

Анна додала нічну формулу й зареєструвала її під ключем `night`. **Патерн** дає назву способу розв’язання задачі, який можна впізнати в іншому контексті. Тут повторюється вибір однієї з кількох функцій зі спільною домовленістю про результат.

Тим часом Ірина надіслала фото порожнього лотка принтера. [Як видати чек повторно, коли вечерю вже оплачено?](patterns/solid_principles.md)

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
