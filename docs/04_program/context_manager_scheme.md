---
title: "Як працює with у Python: порядок викликів і помилка"
description: "Python спершу викликає __enter__, потім виконує тіло with, а тоді завжди викликає __exit__."
---

# Як працює `with` у Python: порядок викликів і помилка

**Коротко.** Python спершу викликає `__enter__`, потім виконує тіло `with`, а тоді завжди викликає `__exit__`. Якщо в тілі стався виняток, `__exit__` отримує його і вирішує, чи летіти йому далі.

Коли Анна вперше написала власний `__exit__`, вона заплуталася, що за чим відбувається: хто викликає `__enter__`, коли спрацьовує `__exit__` і чому виняток то летить далі, то зникає. Максим намалював їй цю схему.

> 🧭 **Інтерактивна схема:** [Життя блоку with](https://nikoriak.dev/python-fundamentals/interactive/flow_04_program_with.html) — та сама послідовність, яку можна прокрутити крок за кроком: сценарії [commit](https://nikoriak.dev/python-fundamentals/interactive/flow_04_program_with.html#commit), [rollback](https://nikoriak.dev/python-fundamentals/interactive/flow_04_program_with.html#rollback), [`suppress`](https://nikoriak.dev/python-fundamentals/interactive/flow_04_program_with.html#suppress) і [замовлення Ірини](https://nikoriak.dev/python-fundamentals/interactive/flow_04_program_with.html#order).

Що саме робить Python, коли бачить `with manager as resource:`, — і в якій точці вирішується, полетить виняток далі чи буде придушений? Схема відповідає на це по кроках, а код до кожного кроку — у розділі [«Контекстні менеджери»](07_context_managers.ipynb).

## Візуальна модель виконання (`with`)

```mermaid
flowchart TD
    A[Початок] --> B[Обчислення expression]
    B --> C[manager = expression]

    C --> D["Виклик manager.__enter__"]
    D --> E["resource = результат enter"]

    E --> F[Виконання блоку with]

    F --> G{Чи виник виняток?}

    G -- ні --> H["manager.__exit__ без помилки"]
    G -- так --> I["manager.__exit__ з помилкою"]

    I --> J{exit повернув True?}

    J -- так --> K[Виняток пригнічено]
    J -- ні --> L[Виняток передається далі]

    H --> M[Кінець]
    K --> M
    L --> M

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class A,B,C,D,E,F,M step;
    class G,J decision;
    class H,K success;
    class L error;
    class I warning;
```

---

## Документація Python

- [The `with` statement](https://docs.python.org/3/reference/compound_stmts.html#the-with-statement) — ті самі кроки словами: `__enter__`, тіло, `__exit__` з інформацією про виняток.
- [With Statement Context Managers](https://docs.python.org/3/reference/datamodel.html#context-managers) — що означає `True` або `False` з `__exit__`.
- [`contextlib`](https://docs.python.org/3/library/contextlib.html) — готові менеджери стандартної бібліотеки, зокрема `suppress` (гілка «виняток пригнічено»).

## Далі

Це додаткова сторінка до глави про контекстні менеджери. Далі в меню — [практика частини](../practice/04_program/index.md): шість зошитів з автоматичною перевіркою, від модулів до pytest. Після неї історія переходить до класів: тести в Анни вже є, але дані й правила сервісу досі живуть окремо, і будь-хто може дописати замовлення в список повз правила — [Клас чи функція в Python: де зберігати стан](../05_oop/01b_delivery_service.ipynb).
