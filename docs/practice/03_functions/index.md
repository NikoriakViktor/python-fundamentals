---
title: "Функції Python: 49 задач з розв'язками"
description: "Вісім зошитів і 49 задач: аргументи, *args і **kwargs, область видимості, lambda, декоратори, генератори, потокова обробка й рекурсія."
---

# Функції Python: 49 задач з розв'язками

**[Почни із сюжетної розминки](https://nikoriak.dev/python-fundamentals/practice/03_functions/01_functions_args/)** Каса показала 130. Анна передала результат у звіт і побачила None. «Кому ти показала число, а кому віддала?»

**Коротко.** Вісім зошитів і 49 задач: аргументи, `*args` і `**kwargs`, область видимості, `lambda`, декоратори, генератори, потокова обробка й рекурсія. Кожну задачу перевіряє сам зошит, а розв'язок схований під кнопкою.

Короткі зошити до частин [«Функції в Python: `def`, параметри, `return`»](../../03_functions/01_functions.ipynb) (перші три) і [«Функціональний Python»](../../03_functions/04_function_objects.ipynb) (решта п'ять): у кожному — нагадування, приклад і 5–8 завдань з автоматичною перевіркою та прихованим розв'язком. Відкривай у Colab або локально.

Сервіс доставки Анни вже вміє рахувати звіти функціями, розширюватися без `elif`, перевіряти права декораторами, читати потоки генераторами й обходити вкладене меню рекурсією. Перш ніж робити його надійною програмою, перевір кожен із цих інструментів руками — у тому самому порядку, що й розділи частини.

- [Функції Python: задачі на аргументи, `*args` і `return`](01_functions_args.ipynb) — декомпозиція звіту кафе, `return`, параметри за замовчуванням, `*args` і keyword-only. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/03_functions/01_functions_args.ipynb)
- [`*args` і `**kwargs` у Python: задачі з розв'язками](01a_args_kwargs.ipynb) — збирання й розпаковка аргументів, правила `/` і `*`, перевірка виклику, список за замовчуванням. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/03_functions/01a_args_kwargs.ipynb)
- [Область видимості в Python: задачі на `global` і `nonlocal`](02_namespaces_legb.ipynb) — LEGB, `global`, `nonlocal`, затінення вбудованих імен, `eval` з власним простором імен. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/03_functions/02_namespaces_legb.ipynb)
- [`lambda`, `map` і `filter` у Python: задачі з розв'язками](03_first_class.ipynb) — `key=`, `lambda`, `map`/`filter`/`zip`/`any`/`all`, словник команд, фабрики й замикання, конвеєр функцій. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/03_functions/03_first_class.ipynb)
- [Декоратори Python: задачі з розв'язками](04_decorators.ipynb) — декоратори, `functools.wraps`, декоратори-фабрики, порядок у стеку, `lru_cache`, `retry`. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/03_functions/04_decorators.ipynb)
- [Генератори й ітератори Python: задачі на `yield`](05_iterators_generators.ipynb) — `yield`, генераторні фільтри й трансформери, `batched`, клас-ітератор з `peek`, ковзне середнє, `iter()` з вартовим. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/03_functions/05_iterators_generators.ipynb)
- [Обробка великих файлів у Python: задачі на генератори](06_streaming.ipynb) — читання NDJSON потоком, конвеєр генераторів, агрегація в один прохід, `groupby`, `.send()`. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/03_functions/06_streaming.ipynb)
- [Рекурсія в Python: задачі з розв'язками](07_recursion.ipynb) — рекурсія по вкладеному меню, шлях до страви, `yield from`, бінарний пошук, перебір з поверненням. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/03_functions/07_recursion.ipynb)

## Збери рішення з окремих вправ

Повернися до [підсумкового проєкту](../../03_functions/04_first_class_functions.ipynb). Залиш читання чеків у генераторі, обчислення суми у звичайній функції, а доступ до звіту перевір декоратором. Заміни файл коротким списком. Які частини рішення довелося змінити? Якщо змінилася сама формула, знайди рядок, де вона дізнається про джерело даних.

## Після практики

До звіту додали знижку. Тепер перевірка прав, читання файла й розрахунок суми стоять поруч.

**Максим.** «Як перевірити знижку, якщо файл ще не надіслали? Де перевірятимеш, хто може відкрити звіт?»

Візьми суму 200 грн, застосуй знижку 10 % і додай доставку 30 грн. Поміняй кроки місцями. Поясни, звідки взялися 210 і 207 грн, та яке правило треба уточнити в Ірини. Передай кроки як функції. Які об’єкти потрапили до списку кроків і що змінилося б, якби після назви кожної функції ти поставив дужки? Перевірку доступу залиш на вході до звіту.

**Точка росту.** Оплата впала посередині замовлення. Хто поверне все, що функція встигла змінити?

[Повернутися до функціонального дизайну](../../03_functions/04_first_class_functions.ipynb) · [Карта навчання](../../learning_path.md)

## Далі

Після перших трьох зошитів — глава [Модулі в Python: `import`, `if __name__ == "__main__"`, пакети](../../04_program/01_modules_stdlib.ipynb). Після всіх восьми — [Контекстні менеджери](../../04_program/07_context_managers.ipynb).
