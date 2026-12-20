# Патерн: контейнер — `Menu`

> **Розділ:** [`@property`, dunder-методи, дескриптори](../07_property_dunder.ipynb) · **Інтерактивна версія:** [pattern_05_container.html](../../interactive/pattern_05_container.html)
> **Як читати UML і всі патерни розділу:** [зміст](index.md) · ментальна модель класів — [`classes_mental_model.md`](classes_mental_model.md)
> Усі приклади запущено на Python 3.12; вивід під кодом — справжній.

Ірина хоче, щоб меню в застосунку показувало страви від найдешевшої, а ціни ніхто не міг змінити ззовні. Якщо віддати звичайний `dict`, обидва бажання не виконати. Максим показав Анні, як свій клас стає колекцією, з якою працюють `len`, `in`, `[]` і `for` (розділ [`@property`, декоратори класів, dunder](../07_property_dunder.ipynb)).

---

**Проблема.** Меню — це словник «страва → ціна». Але якщо віддати сам `dict`, будь-хто може змінити ціну, а порядок страв — довільний.

**Рішення.** Свій клас, який реалізує **протокол контейнера**: `len()`, `in`, `[]`, `for`. Тоді `Menu` поводиться як вбудована колекція, але правила — наші.

```mermaid
classDiagram
    direction LR
    class Menu {
        -_prices: dict~str, int~
        +#95;#95;len#95;#95;() int  len(menu)
        +#95;#95;contains#95;#95;(dish) bool  dish in menu
        +#95;#95;getitem#95;#95;(dish) int  menu[dish]
        +#95;#95;iter#95;#95;() Iterator  for dish in menu, від дешевшої
        +#95;#95;repr#95;#95;() str
    }
    class Collection {
        <<protocol>>
        +#95;#95;len#95;#95;()
        +#95;#95;contains#95;#95;(x)
        +#95;#95;iter#95;#95;()
    }
    Collection <|.. Menu
```

```python
m = Menu({"борщ": 120, "чай": 30, "вареники": 95})
print(m, len(m), "чай" in m, m["борщ"], list(m))
```

```text
Menu(страв: 3) 3 True 120 ['чай', 'вареники', 'борщ']
```

**Чого немає — того не можна.** `__setitem__` не визначено, тому `m["борщ"] = 1` дасть `TypeError`. Меню лише для читання — і це видно з діаграми: у класі немає методу запису.

**Де ще зустрінеш:** `Cart`, `CarFleet` у лабораторних; `QuerySet` у Django теж має `__len__`, `__getitem__`, `__iter__`.

---

← [Патерн: об'єкт-функція — `Surge`](pattern_04_callable_object.md) · [зміст](index.md) · [UML «Машини»](cars_uml_descriptors.md) →
