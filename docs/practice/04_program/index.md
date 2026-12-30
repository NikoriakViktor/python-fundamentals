---
title: "Python: задачі на модулі, винятки, файли й тести"
description: "Сім зошитів і 41 задача: стандартна бібліотека, винятки, JSON і CSV, контекстні менеджери, регулярні вирази, pytest і типи."
---

# Python: задачі на модулі, винятки, файли й тести

**[Почни із сюжетної розминки](https://nikoriak.dev/python-fundamentals/practice/04_program/01_modules_stdlib/)** «Середні чайові — сорок гривень». Офіціант здивувався. Максим попросив розкласти три суми за зростанням.

**Коротко.** Сім зошитів і 41 задача: стандартна бібліотека, винятки, JSON і CSV, контекстні менеджери, регулярні вирази, `pytest` і типи з `mypy`. Кожну задачу перевіряє сам зошит, а розв'язок схований під кнопкою.

Короткі зошити до частин [«Програма: модулі, винятки, файли»](../../04_program/01_modules_stdlib.ipynb) (перші три) і [«Надійна програма»](../../04_program/07_context_managers.ipynb) (решта чотири): у кожному — нагадування, приклад з кафе чи диспетчерської таксі і 5–8 завдань з автоматичною перевіркою та прихованим розв'язком. Відкривай у Colab або локально.

**Перший прохід до ООП.** У винятках виконай завдання 1–5. У контекстних менеджерах почни з 2, 4 і 5. Готові класи в початкових клітинках запусти як є. До власного винятку й методів входу та виходу повернешся після класів.

- [Модулі Python: задачі на `datetime`, `Counter`, `statistics`](01_modules_stdlib.ipynb) — `datetime` і `timedelta`, `Counter`, `statistics.mean`, власний модуль з `if __name__ == "__main__":`. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/04_program/01_modules_stdlib.ipynb)
- [Винятки Python: задачі на `try`, `except`, `raise`](02_exceptions.ipynb) — `try` / `except` / `else` / `finally`, кілька `except`, `raise`, збір помилок, власний клас винятку. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/04_program/02_exceptions.ipynb)
- [Файли й JSON у Python: задачі з розв'язками](03_files_json.ipynb) — читання файлу, режими `w` / `a` / `x`, `json.dump` і `json.load`, `FileNotFoundError`, `csv.DictReader`. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/04_program/03_files_json.ipynb)
- [Контекстні менеджери Python: задачі на `with`](04_context_managers.ipynb) — `__enter__` / `__exit__`, транзакція з відкатом, `@contextmanager` з `try` / `finally`, придушення винятків, `redirect_stdout`. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/04_program/04_context_managers.ipynb)
- [Регулярні вирази Python: задачі з розв'язками](05_regex.ipynb) — `findall` з групами, `(?:...)`, `\b`, жадібний і нежадібний пошук, `re.M`, перевірка дат через `strptime`. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/04_program/05_regex.ipynb)
- [`pytest`: задачі на тести, `parametrize` і `Mock`](06_pytest.ipynb) — тести `test_…`, межі, `pytest.raises`, `pytest.approx`, `parametrize`, `Mock` і `side_effect`, тести властивостей. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/04_program/06_pytest.ipynb)
- [Анотації типів і mypy у Python: задачі з розв'язками](07_type_hints.ipynb) — анотації функцій, `int | None`, `Iterable`, помилки `mypy`, `TypedDict`, `Literal`, параметр типу. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/04_program/07_type_hints.ipynb)

## Після практики

Анна імпортувала розрахунок у новий проєкт. Програма відразу відкрила файл і надрукувала вчорашній звіт.

**Максим.** «Яку роботу ти замовила самим імпортом? Хто дав команду відкрити файл?»

Відділи запуск від обчислення. Імпортуй функцію без доступу до файла, перевір порожній звіт і поясни, де обробиш відсутній файл. Порівняй це з файлом, у якому немає оплат.

**Точка росту.** Дві каси працюють одночасно. Як зробити так, щоб закриття однієї каси не зупинило другу?

[Повернутися до перевірки поведінки програми](../../04_program/09_pytest.ipynb) · [Карта навчання](../../learning_path.md) · [Далі — від функцій до об’єктів](../../05_oop/01_classes.ipynb)
