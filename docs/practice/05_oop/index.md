# Практика: ООП і патерни

Короткі зошити до частини [«ООП і патерни»](../../05_oop/01_classes.ipynb): у кожному — нагадування, приклад і 5–6 завдань з автоматичною перевіркою та прихованим розв'язком. Відкривай у Colab або локально.

- [Класи й екземпляри](01_classes_instances.ipynb) — `__init__` і `self`, методи, `__repr__`; столик, кур'єр і пасажири «Титаніка». [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/05_oop/01_classes_instances.ipynb)
- [Атрибути класу, `@classmethod` і `@staticmethod`](02_class_attributes.ipynb) — атрибути класу й екземпляра, спільний лічильник, пастка спільного списку, фабрика `from_dict`, `TitanicAnalyzer`. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/05_oop/02_class_attributes.ipynb)
- [Наслідування й поліморфізм](03_inheritance_polymorphism.ipynb) — нащадки й `super()`, міксин, звіт без `isinstance`, прогноз MRO, пріоритет посадки на «Титаніку». [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/05_oop/03_inheritance_polymorphism.ipynb)
- [Інкапсуляція й область видимості](04_encapsulation_scope.ipynb) — `_` і `__`, властивості лише для читання, скінченний автомат посилки, `nonlocal` замість `global`. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/05_oop/04_encapsulation_scope.ipynb)
- [Дандер-методи](05_dunder_methods.ipynb) — `__add__`/`__radd__`, `__eq__`/`__lt__`/`__hash__`, колекція з `__len__`/`__iter__`/`__contains__`, `__call__`. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/05_oop/05_dunder_methods.ipynb)
- [`@property` і дескриптори](06_property_descriptors.ipynb) — сеттери з перевіркою, обчислювана властивість, дескриптори `RangedNumber` і `ValidatedChoice`, система валідації. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/05_oop/06_property_descriptors.ipynb)
- [Патерни](07_patterns.ipynb) — стратегія, об'єкт-функція, фабричний метод, об'єкт-значення, впровадження залежності. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/05_oop/07_patterns.ipynb)

## Повернення до програми

Тепер допиши `KasaError` у [завданні 6 про винятки](../04_program/02_exceptions.ipynb), а тоді `ListTransaction` і `Suppress` у [завданнях 1 і 3 про контекстні менеджери](../04_program/04_context_managers.ipynb). Максим питає, що відбудеться з помилкою, якщо метод `__exit__` поверне `True`. Перед запуском назви виняток, який має обов’язково дійти до коду ззовні.

## Після практики

Анна передає список чеків і ознаку закриття зміни у три функції. В одній із них забула перевірити, чи зміна ще відкрита.

**Максим.** «Яке правило має виконуватися завжди? Хто знає, що зміна вже закрита?»

Створи дві зміни. Закрий одну й спробуй додати чек до кожної. Поясни, чому стан належить екземпляру, а обчислення знижки може лишитися функцією. Збережи попередні приклади як перевірку рефакторингу.

**Точка росту.** У диспетчерській уже сто тисяч замовлень. Чому пошук за номером з кожним тижнем довший?

[Повернутися до інкапсуляції](../../05_oop/05_encapsulation.ipynb) · [Карта навчання](../../learning_path.md) · [Далі — від правильного результату до швидкого пошуку](../../06_algorithms/01_big_o.ipynb)
