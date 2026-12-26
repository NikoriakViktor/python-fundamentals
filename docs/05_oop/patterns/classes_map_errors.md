---
title: "Ієрархія винятків Python, Mock, потоки й корутини"
description: "Ієрархія винятків Python у схемах: що ловить except Exception, KeyError і LookupError, raise from; а також Mock, Thread, Lock, Future і корутини."
---

# Ієрархія винятків Python, `Mock`, потоки й корутини

**Коротко.** Усі винятки Python успадковують `BaseException`, а звичайні помилки — його нащадка `Exception`. Тому `except Exception` ловить `ValueError` і `KeyError`, але не Ctrl+C (`KeyboardInterrupt`). Лови найвужчий клас, який умієш обробити.

Нічний звіт диспетчерської не впав. Він просто мовчки пропустив половину замовлень, бо хтось написав `except Exception: pass`. Максим просить Анну намалювати, що саме ховалося за цим словом.

> **Головне питання глави:** як клас помилки, тестового двійника чи потоку підказує, що з ним робити?

> Класи Python зсередини, глава 7 з 7 · 🔴 Advanced · попередня: [ітератори, генератори й контекстні менеджери](classes_map_behavior.md) · [усі патерни](index.md)

Позначення на діаграмах — ті самі, що в [главі про дані](classes_map_data.md).

---

## 1. Ієрархія винятків: що ловить `except Exception`

🤔 **Як думаєш:** чи зловить `except Exception` натискання Ctrl+C?

**Основні гілки винятків**

```mermaid
classDiagram
    direction BT
    class BaseException {
        +args
        +#95;#95;cause#95;#95;
        +add_note(s)
    }
    class Exception
    class KeyboardInterrupt
    class GeneratorExit
    class SystemExit
    BaseException <|-- Exception
    BaseException <|-- KeyboardInterrupt
    BaseException <|-- GeneratorExit
    BaseException <|-- SystemExit
```

**Помилки даних і доступу**

```mermaid
classDiagram
    direction BT
    class Exception
    class ValueError
    class TypeError
    class LookupError
    class KeyError
    class IndexError
    class AttributeError
    class EmptyError {
        структури даних
    }
    Exception <|-- ValueError
    Exception <|-- TypeError
    Exception <|-- LookupError
    LookupError <|-- KeyError
    LookupError <|-- IndexError
    LookupError <|-- EmptyError
    Exception <|-- AttributeError
```

**Обчислення, виконання і введення-виведення**

```mermaid
classDiagram
    direction BT
    class Exception
    class ArithmeticError
    class ZeroDivisionError
    class StopIteration {
        +value
    }
    class NotImplementedError
    class RuntimeError
    class OSError
    class ConnectionError
    class FileNotFoundError
    Exception <|-- ArithmeticError
    ArithmeticError <|-- ZeroDivisionError
    Exception <|-- StopIteration
    Exception <|-- RuntimeError
    RuntimeError <|-- NotImplementedError
    Exception <|-- OSError
    OSError <|-- ConnectionError
    OSError <|-- FileNotFoundError
```

| Факт | Перевірка | Наслідок |
|---|---|---|
| `KeyError` — це `LookupError` | `KeyError.__mro__` → `KeyError, LookupError, Exception, BaseException, object` | `except LookupError` ловить і `KeyError`, і `IndexError`, і наш `EmptyError` |
| `KeyboardInterrupt`, `GeneratorExit` — **не** `Exception` | `KeyboardInterrupt.__mro__` → `KeyboardInterrupt, BaseException, object` | `except Exception` не заважає зупинити програму Ctrl+C і закрити генератор |
| ланцюжок причин | `raise ValueError("немає району") from e` | `e.__cause__` → `KeyError('x')`; у трасі видно **обидві** помилки |

**Правило:** лови найвужчий виняток, який умієш обробити. `except Exception:` — лише на межі програми (лог + відповідь користувачу).

---

## 2. `Mock` у тестах, потоки, `Future` і корутини

**Тестування**

```mermaid
classDiagram
    direction BT
    class TestCase {
        <<unittest>>
        +setUp() / tearDown()
        +setUpClass()$
        +assertEqual(a, b)
        +assertRaises(exc)
    }
    class Mock {
        <<unittest.mock>>
        +return_value
        +side_effect
        +call_count
        +assert_called_once_with(...)
    }
```

**Потоки і пул виконавців**

```mermaid
classDiagram
    direction BT
    class Thread {
        <<threading>>
        +start()
        +join()
    }
    class Lock {
        <<threading>>
        +acquire() / release()
        with lock
    }
    class ThreadPoolExecutor {
        <<concurrent.futures>>
        +submit(fn, *args) Future
        +map(fn, items)
    }
    class Future {
        +result() value
        +done() bool
    }
    ThreadPoolExecutor ..> Future : submit повертає
    Thread ..> Lock : спільні дані
```

**Асинхронне виконання**

```mermaid
classDiagram
    direction BT
    class coroutine {
        async def ...
        +send() / close()
    }
    class Task {
        <<asyncio>>
        обгортка корутини в циклі подій
    }
    Task o-- coroutine : виконує
```

| Клас | Приклад | Результат | Пояснення |
|---|---|---|---|
| `Mock` | `mk.send("+380", "текст")`; `mk.send.assert_called_once_with("+380", "текст")` | без помилки; `call_count == 1` | будь-який атрибут `Mock` — теж `Mock`; він записує виклики |
| `Thread` + `Lock` | 4 потоки × 10 000 разів `with lock: total += 1` | `40000` | без `Lock` частина додавань може загубитися |
| `ThreadPoolExecutor` | `ex.submit(pow, 2, 10).result()`; `list(ex.map(abs, [-1, -2]))` | `1024 [1, 2]` | `submit` одразу повертає `Future` — «квитанцію» на майбутній результат |
| корутина | `type(cook("чай", 0))` | `coroutine` | виклик `async def` **не** запускає код — лише створює об'єкт |
| `Task` | `asyncio.create_task(cook("борщ", 0.01))`; `gather(...)` | `['борщ', 'чай']` | `Task` ставить корутину в цикл подій, і та виконується конкурентно |

**Корутина схожа на генератор:** обидві призупиняються (`yield` / `await`) і мають `send`/`close`. Різниця — хто їх «крутить»: генератор — твій `for`, корутину — цикл подій `asyncio`.

---

## 3. Підсумок: одне питання до кожного класу

| Питання | Як перевірити | Що це дає |
|---|---|---|
| Хто мій клас? | `type(x)` | яку схему з цих глав читати |
| Від кого успадковує? | `type(x).__mro__` | де шукатимуться методи |
| Яку обіцянку виконує? | `isinstance(x, collections.abc.Iterator)` тощо | чи можна пройти двічі, чи є `len`, чи можна змінювати |
| Змінний чи ні? | чи є методи, що повертають `None` (`append`, `sort`, `add`) | чи можна класти в `set` / ключем у `dict` |
| Що лежить у класі, а що в об'єкті? | `vars(type(x))`, `vars(x)` | де дескриптори, а де дані |

---

## 🧭 Перевір розуміння

<details markdown="1">
<summary>Чому <code>EmptyError</code> успадковано від <code>LookupError</code>, а не від <code>Exception</code>?</summary>

Порожня структура — це невдалий пошук елемента. Код, який уже ловить `LookupError` для списків і словників, зловить і її.

</details>

<details markdown="1">
<summary>Навіщо писати <code>raise ValueError(...) from e</code>?</summary>

Користувач отримує зрозумілу помилку, а в трасі лишається справжня причина. Без `from e` зв'язок двох помилок не названо прямо.

</details>

<details markdown="1">
<summary>Тест з <code>Mock</code> пройшов, а назва методу шлюзу написана з помилкою. Як так?</summary>

Будь-який атрибут `Mock` — теж `Mock`, тож він прийме й неіснуючу назву. `Mock(spec=Gateway)` дозволить лише справжні методи.

</details>

<details markdown="1">
<summary>Анна викликала <code>cook("борщ", 1)</code>, і нічого не сталося. Чому?</summary>

Виклик `async def` лише створює корутину. Запустить її `await`, `asyncio.run` або `asyncio.create_task`.

</details>

## Практика

- [Винятки, файли, тести](../../practice/04_program/index.md) — вузький `except`, власні винятки й pytest.
- [Патерни](../../practice/05_oop/07_patterns.ipynb) — задачі, де класи з цієї карти працюють разом.

## Документація Python

- [Ієрархія винятків](https://docs.python.org/3/builtins/exceptions.html#exception-hierarchy) — повне дерево в одному місці.
- [`unittest.mock`](https://docs.python.org/3/library/unittest.mock.html) — `spec`, `side_effect` і перевірки викликів.
- [`concurrent.futures`](https://docs.python.org/3/library/concurrent.futures.html) — пули й `Future`.

## Далі

**Точка росту.** Готові класи Python тепер на карті, а власні класи Анни — ще ні: скільки їх, хто кого тримає і чому саме так. Перша схема з чужих даних, а не з кафе: [«Титанік: пасажир і маніфест»](titanic_uml_classes.md). Усі ролі класів разом — у [змісті патернів](index.md).
