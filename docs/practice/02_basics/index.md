# Практика: Основи мови

Короткі зошити до [частини «Основи мови»](../../02_basics/01_variables_and_types.ipynb): у кожному — нагадування, приклад і 5–6 завдань з автоматичною перевіркою та прихованим розв'язком. Відкривай у Colab або локально.

Анна щойно віддала Ірині звіт з чайових по офіціантах. Перш ніж Ірина прийде з новим проханням, варто перевірити руками все, що було в частині: кожен зошит іде за розділом теорії в тому самому порядку. Нові вправи на винятки та файли не потребують власних функцій. У старіших вправах із готовим каркасом def і return достатньо дописати тіло за умовою; синтаксис функцій опануємо в наступній частині.

- [Змінні та типи даних](01_variables_types.ipynb) — змінна як посилання, `None`, `int()` / `float()` / `str()`, порядок операцій — на посилці Нової Пошти. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/02_basics/01_variables_types.ipynb)
- [Винятки, імпорти та перевірки](09_errors_imports.ipynb) — try/except/else/finally, raise, import, assert.
- [Рядки й числа: методи str, int, float](02_str_numbers.ipynb) — f-рядки й вирівнювання, `strip`/`replace`/`split`, зрізи, `//` і `%`, порівняння `float`. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/02_basics/02_str_numbers.ipynb)
- [Символи: індекси, ord() і chr()](03_ord_chr.ipynb) — додатні й від'ємні індекси, `ord()` / `chr()`, перевірка й зсув літер, алфавіт. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/02_basics/03_ord_chr.ipynb)
- [bool, умови та while](04_bool_conditions.ipynb) — `and` / `or` / `not`, ланцюжки `if/elif/else` за діапазонами, `while` з лічильником і без. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/02_basics/04_bool_conditions.ipynb)
- [match / case](05_match_case.ipynb) — альтернативи `|`, `case _`, guard `if`, зразки-списки й зразки-словники — каса й офіціант кафе. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/02_basics/05_match_case.ipynb)
- [Списки, кортежі та множини](06_lists_tuples_sets.ipynb) — методи списку, розпакування кортежу, `NamedTuple` і від'ємні індекси, операції над множинами, `while` без `max`/`sum`. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/02_basics/06_lists_tuples_sets.ipynb)
- [Словники та comprehensions](07_dicts_comprehensions.ipynb) — патерни Counting, Leader і Grouping, dict comprehension, сортування за ключем, вкладений словник. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/02_basics/07_dicts_comprehensions.ipynb)
- [Файли та формати даних](10_files_formats.ipynb) — open/with, режими, файлові винятки, JSON, CSV, NDJSON.
- [Цикли for і while](08_loops_for_while.ipynb) — `while` до мети й зі стелею, `enumerate` + `zip`, `for … else`, `iter()` з вартовим — у кав'ярні. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/02_basics/08_loops_for_while.ipynb)

## Після практики

Ірина записала суми в окремі рядки файла. Між 55 і 70 стоїть слово «скасовано». Анна пропонує записати замість нього нуль.

**Максим.** «Яким тоді вийде середній чек? А скільки гостей насправді заплатили?»

Прочитай рядки, відокрем скасування від пошкоджених записів і порахуй кількість оплат та виторг. Обчисли середнє двома способами. Чому в одному випадку виходить 62,50 грн, а в іншому — 41,67 грн? Що показати, коли оплат немає?

**Точка росту.** Ірина хоче звіт за кожні вихідні. Яку частину коду можна залишити незмінною?

[Повернутися до читання файлів](../../02_basics/10a_files_basics.ipynb) · [Карта навчання](../../learning_path.md)

## Далі

Переходь до частини [«Функції в Python: `def`, параметри, `return`»](../../03_functions/01_functions.ipynb): Ірина просить той самий звіт за кожен вікенд.
