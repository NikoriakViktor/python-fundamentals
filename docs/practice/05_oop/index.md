---
title: "ООП у Python: задачі з розв'язками"
description: "Вісім зошитів і 45 задач: класи, атрибути, наслідування, інкапсуляція, дандер-методи, датакласи, @property, дескриптори й патерни."
---

# ООП у Python: задачі з розв'язками

**[Почни із сюжетної розминки](https://nikoriak.dev/python-fundamentals/practice/05_oop/02_class_attributes/)** Кур’єр додав адресу до свого маршруту. Чому її бачить сусідня машина? Максим попросив знайти рядок, де створюється список.

**Коротко.** Вісім зошитів і 45 задач: класи, атрибути, наслідування, інкапсуляція, дандер-методи, датакласи, `@property`, дескриптори й патерни. Кожну задачу перевіряє сам зошит, а розв'язок схований під кнопкою.

Короткі зошити до частини [«ООП і патерни»](../../05_oop/01_classes.ipynb): у кожному — нагадування, приклад і 5–8 завдань з автоматичною перевіркою та прихованим розв'язком. Відкривай у Colab або локально.

- [Класи в Python: задачі на `__init__`, `self` і методи](01_classes_instances.ipynb) — `__init__` і `self`, методи, `__repr__`; столик, кур'єр і пасажири «Титаніка». [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/05_oop/01_classes_instances.ipynb)
- [Атрибути класу, `@classmethod`, `@staticmethod`: задачі](02_class_attributes.ipynb) — атрибути класу й екземпляра, спільний лічильник, пастка спільного списку, фабрика `from_dict`, `TitanicAnalyzer`. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/05_oop/02_class_attributes.ipynb)
- [Наслідування й поліморфізм у Python: задачі з розв'язками](03_inheritance_polymorphism.ipynb) — нащадки й `super()`, міксин, звіт без `isinstance`, прогноз MRO, пріоритет посадки на «Титаніку». [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/05_oop/03_inheritance_polymorphism.ipynb)
- [Інкапсуляція в Python: задачі з розв'язками](04_encapsulation_scope.ipynb) — `_` і `__`, властивості лише для читання, скінченний автомат посилки, `nonlocal` замість `global`. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/05_oop/04_encapsulation_scope.ipynb)
- [Магічні методи Python: задачі на `__add__`, `__eq__`, `__len__`](05_dunder_methods.ipynb) — `__add__`/`__radd__`, `__eq__`/`__lt__`/`__hash__`, колекція з `__len__`/`__iter__`/`__contains__`, `__call__`. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/05_oop/05_dunder_methods.ipynb)
- [`@dataclass` і `NamedTuple` у Python: задачі з розв'язками](05a_dataclass.ipynb) — `default_factory`, `__post_init__`, `frozen`, сортування, `replace`, заміна `NamedTuple` датакласом. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/05_oop/05a_dataclass.ipynb)
- [`@property` і дескриптори Python: задачі з розв'язками](06_property_descriptors.ipynb) — сеттери з перевіркою, обчислювана властивість, дескриптори `RangedNumber` і `ValidatedChoice`, система валідації. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/05_oop/06_property_descriptors.ipynb)
- [Патерни проєктування в Python: задачі з розв'язками](07_patterns.ipynb) — стратегія, об'єкт-функція, фабричний метод, об'єкт-значення, впровадження залежності. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/05_oop/07_patterns.ipynb)

## Повернення до програми

Тепер допиши `KasaError` у [завданні 6 про винятки](../04_program/02_exceptions.ipynb), а тоді `ListTransaction` і `Suppress` у [завданнях 1 і 3 про контекстні менеджери](../04_program/04_context_managers.ipynb). Максим питає, що відбудеться з помилкою, якщо метод `__exit__` поверне `True`. Перед запуском назви виняток, який має обов’язково дійти до коду ззовні.

## Після практики

Анна передає список чеків і ознаку закриття зміни у три функції. В одній із них забула перевірити, чи зміна ще відкрита.

— Після закриття в касі було 55 гривень, — сказав Максим. — Ось ще один чек на 10. Якщо каса спершу запише його й лише потім покаже помилку, скільки знайде Ірина?

— Шістдесят п’ять. Тоді самій помилці довіряти не можна. Перевірю ще й залишок після відмови.

— Саме так. Правило тут просте. Після відхиленого чека в касі мають лишитися ті самі 55 гривень.

Створи дві зміни. Закрий одну й спробуй додати чек до кожної. Поясни, чому стан належить екземпляру, а обчислення знижки може лишитися функцією. Збережи попередні приклади як перевірку рефакторингу.

**Точка росту.** У диспетчерській уже сто тисяч замовлень. Чому пошук за номером з кожним тижнем довший?

[Повернутися до інкапсуляції](../../05_oop/05_encapsulation.ipynb) · [Карта навчання](../../learning_path.md) · [Далі — від правильного результату до швидкого пошуку](../../06_algorithms/01_big_o.ipynb)
