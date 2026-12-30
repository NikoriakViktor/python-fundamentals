---
title: "Python: завдання для початківців з розв'язками"
description: "Тут десять зошитів і 63 задачі з основ Python: змінні, рядки, умови, списки, словники, цикли, винятки й файли."
---

# Python: завдання для початківців з розв'язками

**[Почни із сюжетної розминки](https://nikoriak.dev/python-fundamentals/practice/02_basics/01_variables_types/)** Анна виправила номер коробки з 7 на 9. «Кур’єр теж бачить дев’ять». Максим простягнув їй стару наліпку. Чому там сім?

**Історія в коді.** [Анна скасовує другий чек](08_loops_for_while.ipynb). Виторг збігається, а середній чек менший за кожну покупку. Який рядок потрапив у підрахунок?

**Коротко.** Тут десять зошитів і 63 задачі з основ Python: змінні, рядки, умови, списки, словники, цикли, винятки й файли. Кожну задачу перевіряє сам зошит, а розв'язок схований під кнопкою. Є ще три невеликі проєкти.

Короткі зошити до [частини «Основи мови»](../../02_basics/01_variables_and_types.ipynb): у кожному — нагадування, приклад і 5–6 завдань з автоматичною перевіркою та прихованим розв'язком. Відкривай у Colab або локально.

Анна щойно віддала Ірині звіт з чайових по офіціантах. Перш ніж Ірина прийде з новим проханням, варто перевірити руками все, що було в частині: кожен зошит іде за розділом теорії в тому самому порядку. Власні функції тут не потрібні: у кожній клітинці задано початкові значення, а код пишеш просто під ними. Функції чекають у наступній частині.

- [Змінні й типи даних Python: задачі з розв'язками](01_variables_types.ipynb) — змінна як посилання, `None`, `int()` / `float()` / `str()`, порядок операцій — на посилці Нової Пошти. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/02_basics/01_variables_types.ipynb)
- [`try except` та `import` у Python: прості задачі](09_errors_imports.ipynb) — try/except/else/finally, raise, import, assert.
- [Рядки й числа в Python: задачі з розв'язками](02_str_numbers.ipynb) — f-рядки й вирівнювання, `strip`/`replace`/`split`, зрізи, `//` і `%`, порівняння `float`. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/02_basics/02_str_numbers.ipynb)
- [`ord()` і `chr()` у Python: задачі та шифр Цезаря](03_ord_chr.ipynb) — додатні й від'ємні індекси, `ord()` / `chr()`, перевірка й зсув літери. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/02_basics/03_ord_chr.ipynb)
- [Умовний оператор `if` у Python: задачі з розв'язками](04_bool_conditions.ipynb) — `and` / `or` / `not`, ланцюжки `if/elif/else` за діапазонами, `while` з лічильником і без, телефон у трьох форматах. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/02_basics/04_bool_conditions.ipynb)
- [`match case` у Python: приклади й задачі з розв'язками](05_match_case.ipynb) — альтернативи `|`, `case _`, guard `if` — каса й офіціант кафе. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/02_basics/05_match_case.ipynb)
- [Списки, кортежі та множини Python: задачі з розв'язками](06_lists_tuples_sets.ipynb) — методи списку, розпакування кортежу, `NamedTuple` і від'ємні індекси, операції над множинами, `while` без `max`/`sum`. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/02_basics/06_lists_tuples_sets.ipynb)
- [Цикли `for` і `while` у Python: задачі з розв'язками](08_loops_for_while.ipynb) — `while` до мети й зі стелею, `enumerate` + `zip`, `for … else`, послідовність Коллатца, літери алфавіту. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/02_basics/08_loops_for_while.ipynb)
- [Словники Python: задачі з розв'язками й comprehensions](07_dicts_comprehensions.ipynb) — патерни Counting, Leader і Grouping, dict comprehension, сортування за ключем, вкладений словник, `match` за формою даних. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/02_basics/07_dicts_comprehensions.ipynb)
- [Робота з файлами в Python: задачі на txt, JSON і CSV](10_files_formats.ipynb) — open/with, режими, файлові винятки, JSON, CSV, NDJSON.

## Після практики

Ірина записала суми в окремі рядки файла. Між 55 і 70 стоїть слово «скасовано». Анна пропонує записати замість нього нуль.

**Максим.** «Яким тоді вийде середній чек? А скільки гостей насправді заплатили?»

Прочитай рядки, відокрем скасування від пошкоджених записів і порахуй кількість оплат та виторг. Обчисли середнє двома способами. Чому в одному випадку виходить 62,50 грн, а в іншому — 41,67 грн? Що показати, коли оплат немає?

**Точка росту.** Ірина хоче звіт за кожні вихідні. Яку частину коду можна залишити незмінною?

[Повернутися до читання файлів](../../02_basics/10a_files_basics.ipynb) · [Карта навчання](../../learning_path.md)

## Далі

Переходь до частини [«Функції в Python: `def`, параметри, `return`»](../../03_functions/01_functions.ipynb): Ірина просить той самий звіт за кожен вікенд.
