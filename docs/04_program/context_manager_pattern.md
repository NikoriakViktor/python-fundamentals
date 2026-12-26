---
title: "Клас контекстного менеджера в Python: __enter__ і __exit__"
description: "Щоб клас працював із with, йому потрібні два методи: __enter__ повертає об'єкт для as, а __exit__ прибирає й отримує дані про виняток."
---

# Клас контекстного менеджера в Python: `__enter__` і `__exit__`

**Коротко.** Щоб клас працював із `with`, йому потрібні два методи: `__enter__` повертає об'єкт для `as`, а `__exit__` прибирає й отримує дані про виняток. Якщо `__exit__` поверне `True`, виняток буде приглушено.

> **Розділ:** [контекстні менеджери](07_context_managers.ipynb)
> **Як читати UML і всі патерни:** [зміст](../05_oop/patterns/index.md) · ментальна модель класів — [`classes_mental_model.md`](../05_oop/patterns/classes_mental_model.md)
> Усі приклади — для Python 3.12.

---

У розділі [«Контекстні менеджери»](07_context_managers.ipynb) Анна написала `ListTransaction` — список, який або приймає всі зміни, або жодної. Максим показує їй, як той самий патерн малюють досвідчені розробники, щоб за хвилину пояснити його колегам. Перша схема нижче — діаграма класів (UML): прямокутник — клас, рядки в ньому — атрибути й методи, пунктирна стрілка з порожнім трикутником — «цей клас виконує протокол». Друга — послідовність викликів у часі: хто кого викликає і що повертає. `DataLoader` — менеджер з [проєкту аналітики інтернет-магазину](../05_oop/09_analytics_engine_project.ipynb) в частині ООП; до нього Анна дійде пізніше.

**Проблема.** Відкрили файл чи транзакцію — і посередині стався виняток. Хто закриє файл? Хто відкотить половинчасті зміни?

**Питання.** Як зробити, щоб прибирання — закрити файл, відкотити зміни — відбувалося за **будь-якого** виходу з блоку і щоб про нього неможливо було забути?

**Рішення.** Клас з `__enter__` і `__exit__`. Python **гарантує** виклик `__exit__` після блоку `with` — і після успіху, і після винятку.

```mermaid
classDiagram
    direction LR
    class ContextManager {
        <<protocol>>
        +#95;#95;enter#95;#95;() resource
        +#95;#95;exit#95;#95;(exc_type, exc_val, exc_tb) bool
    }
    class ListTransaction {
        +thelist: list
        +workingcopy: list
        +#95;#95;enter#95;#95;() list  робоча копія
        +#95;#95;exit#95;#95;(...) False  COMMIT або ROLLBACK
    }
    class DataLoader {
        +path: Path
        +#95;#95;enter#95;#95;() tuple~SalesAnalyzer, ReturnAnalyzer~
        +#95;#95;exit#95;#95;(...) bool
    }
    ContextManager <|.. ListTransaction
    ContextManager <|.. DataLoader
```

```mermaid
sequenceDiagram
    participant C as Код
    participant T as ListTransaction
    C->>T: with ListTransaction(items) as w
    T-->>C: #95;#95;enter#95;#95; → копія списку
    C->>C: w.append(...)
    alt без винятку
        C->>T: #95;#95;exit#95;#95;(None, None, None)
        T->>T: items[:] = копія — COMMIT
    else виняток
        C->>T: #95;#95;exit#95;#95;(ValueError, ...)
        T->>T: копію викидаємо — ROLLBACK
    end
```

```python
items = [1, 2]
with ListTransaction(items) as w:
    w.append(3)
try:
    with ListTransaction(items) as w:
        w.append(4)
        raise ValueError("збій")
except ValueError:
    pass                      # __exit__ повернув False — виняток вилетів з with
print(items)
```

```text
COMMIT: зміни зафіксовано
ROLLBACK: помилка ValueError — оригінал збережено
[1, 2, 3]
```

**Що повертає `__exit__`.** `False` (або `None`) — виняток летить далі. `True` — виняток «з'їдено». Повертати `True` можна лише свідомо, як `contextlib.suppress`.

**Де ще зустрінеш:** `with open(...)`, `with lock:`, `with session.begin():` у SQLAlchemy, `transaction.atomic()` у Django.

## Документація Python

- [`contextlib`](https://docs.python.org/3/library/contextlib.html) — `@contextmanager`, `suppress` і `ExitStack`: менеджер без власного класу.
- [With Statement Context Managers](https://docs.python.org/3/reference/datamodel.html#context-managers) — протокол `__enter__` / `__exit__` і значення, яке повертає `__exit__`.
- [The `with` statement](https://docs.python.org/3/reference/compound_stmts.html#the-with-statement) — у який `try...finally` Python розгортає `with`.

## Далі

Наступна сторінка меню — [Як працює `with` у Python: порядок викликів і помилка](context_manager_scheme.md): ті самі кроки `with` однією блок-схемою, з гілкою, де `__exit__` придушує виняток. Ця сторінка водночас входить у серію патернів частини ООП — стрілки нижче ведуть по ній, коли Анна дійде до класів.

---

← [Патерн: фасад — `Dispatcher`](../05_oop/patterns/pattern_01_facade.md) · [зміст](../05_oop/patterns/index.md) · [Патерн: шаблонний метод в аналітиці — `DatasetAnalyzer`](../05_oop/patterns/pattern_template_method_analytics.md) →
