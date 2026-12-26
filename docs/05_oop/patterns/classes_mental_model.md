---
title: "Класи та об'єкти в Python: що таке self, атрибути й методи"
description: "Що таке клас, об'єкт і self в Python простими словами: атрибути класу й екземпляра, порядок пошуку методу, LEGB, isinstance — зі схемами й прикладами."
---

# Класи та об'єкти в Python: що таке `self` і де шукаються методи

**Коротко.** Клас у Python — це опис, за яким створюють об'єкти (екземпляри). Дані лежать в об'єкті, а методи — у класі, одні на всіх. `self` — це сам об'єкт, для якого викликали метод: `dog1.speak()` Python виконує як `Dog.speak(dog1)`.

Коли Анна вперше написала `Order(...)`, у неї було багато питань: що Python робить у цей момент, де лежить метод `total`, звідки береться `self`, чому атрибут класу бачать усі. Максим не відповідав одразу — він дав їй цю схему й попросив знаходити в ній кожну відповідь самій.

> **Головне питання глави:** де лежать дані об'єкта, де його методи і як Python знаходить і ті, і ті?

> Довідник-схема класів для всієї книги — від функцій першого класу до конкурентності. Основний розділ — [Класи і простір імен](../01_classes.ipynb); читай паралельно з ним.
> Власні класи книги як архітектурні патерни — окремий файл на кожен патерн (зміст: [`index.md`](index.md)), SOLID — [`solid_principles.md`](solid_principles.md).
> Інтерактивна карта класів і методів: [`classes_object_map.html`](../../interactive/classes_object_map.html); усі сім глав на одній сторінці — [`classes_mental_model.html`](../../interactive/classes_mental_model.html).

## Як читати: сім глав

Кожна глава закінчується питанням, на яке відповідає наступна. На початку вистачить перших двох (🟢 Beginner), решта (🔴 Advanced) знадобиться в наступних частинах книги.

| Глава | Рівень | Що в ній | Де в книзі |
|---|---|---|---|
| ця | 🟢 | об'єкт → клас → метод; проєктування класу; `self`; простір імен; змінні й незмінні типи | класи |
| [Функції, методи, `classmethod` і `staticmethod`](classes_model_functions.md) | 🟢 | `def`, `lambda`, замикання, метод і bound method | функції першого класу, класи |
| [`type`, метаклас і «object is not callable»](classes_model_type.md) | 🔴 | метаклас `type`, два зв'язки (`__class__` / `__bases__`), правило виклику `X(...)` | наслідування, метакласи |
| [`__new__`, `__init__` і MRO](classes_model_lifecycle.md) | 🔴 | UML, `__new__` / `__init__`, MRO (C3), дескриптори, межі спрощень | наслідування, інкапсуляція, `@property` і dunder |
| [Типи даних Python](classes_map_data.md) | 🔴 | числа, колекції, `dataclass` / `NamedTuple` / `TypedDict` | від функцій до структур даних |
| [Ітератори, генератори й контекстні менеджери](classes_map_behavior.md) | 🔴 | функції й дескриптори, ітератори й генератори, контекстні менеджери | функціональний Python |
| [Ієрархія винятків, `Mock`, потоки](classes_map_errors.md) | 🔴 | винятки, тести, потоки й корутини | винятки, pytest, конкурентність |

У [інтерактивній карті](../../interactive/classes_object_map.html) той самий перемикач: 🟢 Beginner / 🔴 Advanced.

---

## 1. Спершу проєктуємо: від ідеї до екземпляра

Клас починається **не з коду**. Спершу створюємо картку класу з п'яти запитань: що це за річ, які дані має, що вміє, які правила виконує та за що не відповідає.

Повний шлях — від предмета в житті до виклику методу:

```mermaid
flowchart TD
    R["1. Предмет: замовлення<br/>540 грн, 2 гості"] --> D["2. Проєктування<br/>стан, поведінка, правила, межі"]
    D --> C["3. class Order<br/>#95;#95;init#95;#95;, total, per_guest"]
    C -->|створюємо Order| E["4. Екземпляр order<br/>bill = 540.0, guests = 2"]
    E -->|"order.total()"| M["5. Результат: 590.0<br/>якщо tip = 50.0"]
```

**Картка для замовлення кафе:**

| Запитання | Відповідь | Що з'явиться в коді |
|---|---|---|
| Що це за річ? | замовлення; кожне окреме | `class Order:`; кожне замовлення — `Order(...)` |
| Що воно знає? | номер, час, чек, чайові, гостей | `self.id`, `self.time`, `self.bill`, `self.tip`, `self.guests` |
| Що воно вміє? | сума з чайовими, сума на гостя, показати себе | `total()`, `per_guest()`, `__repr__()` |
| Які правила тримає? | чек > 0, гостей ≥ 1 | `raise ValueError` в `__init__` |
| Чого НЕ робить? | не видає собі номер, не знає про доставку і `print` | номер видає `DeliveryService` |

**Вбудовані класи теж хтось так спроєктував** — тому вони поводяться по-різному:

| Клас | Знає | Вміє | Правило |
|---|---|---|---|
| `str` | символи | `upper()`, `split()`, `replace()` | незмінний → методи повертають **новий** рядок |
| `list` | елементи по порядку | `append()`, `sort()`, `pop()` | змінний → методи міняють **той самий** список |
| `tuple` | елементи по порядку | `count()`, `index()` | незмінний → `append` і `sort` **немає взагалі** |

**Три типові помилки проєктування:**

1. Почати з коду — методи з'являються «бо треба», клас стає смітником функцій.
2. Клас без жодного «вміє» — можливо, досить `NamedTuple` або `dict`.
3. Клас, що робить усе (читає файл, рахує, друкує) — у п'ятому запитанні має бути відповідь.

---

## 2. Усе в Python — об'єкт: ієрархія типів

```mermaid
flowchart BT
    O["object — базовий клас"]
    I["int"] -. "успадковує" .-> O
    S["str"] -. "успадковує" .-> O
    L["list"] -. "успадковує" .-> O
    D["dict"] -. "успадковує" .-> O
    V1["5, 42"] -->|"тип"| I
    V2["'hi'"] -->|"тип"| S
    V3["[1, 2, 3]"] -->|"тип"| L
    V4["{}"] -->|"тип"| D
```

**Висновок:** твій власний клас `class Dog(Animal):` теж автоматично потрапляє в це дерево.

---

## 3. Клас і об'єкт (екземпляр): у чому різниця

```mermaid
flowchart TD
    C["class Dog<br/>species = 'Canis'<br/>#95;#95;init#95;#95;(self, name)<br/>speak(self)"]
    C -->|"Dog('Рекс')"| D1["dog1<br/>name = 'Рекс'"]
    C -->|"Dog('Лайка')"| D2["dog2<br/>name = 'Лайка'"]
    C -->|"Dog('Шарик')"| D3["dog3<br/>name = 'Шарик'"]
```

```python
class Dog:
    species = 'Canis'

    def __init__(self, name):
        self.name = name

    def speak(self):
        return f'{self.name}: Гав!'

dog1, dog2, dog3 = Dog('Рекс'), Dog('Лайка'), Dog('Шарик')
print(dog1.name, dog2.name, dog3.name, dog1.species is dog3.species)
```

```text
Рекс Лайка Шарик True
```

Один клас — три окремі об'єкти. У кожного своє `name`, а `species` і `speak` спільні.

---

## 4. Змінна — це ярлик: чому `b = a` не копіює список

🤔 **Як думаєш:** після `b = a` і `b.append(4)` що буде в `a`: `[1, 2, 3]` чи `[1, 2, 3, 4]`?

### Стара (неправильна) модель:

```mermaid
flowchart TD
    A["a"] --> X["Окремий список [1, 2, 3]"]
    B["b"] --> Y["Окремий список [1, 2, 3]"]
```

Це **не** те, що відбувається при присвоєнні `b = a`.

### Правильна модель Python:

```mermaid
flowchart TD
    A["Ім'я a"] --> L["Один список [1, 2, 3]"]
    B["Ім'я b"] --> L
```

Після `b = a` обидва імені посилаються на той самий об'єкт.

```python
a = [1, 2, 3]
b = a
b.append(4)
print(a)           # [1, 2, 3, 4] — змінився!
print(id(a) == id(b))  # True — один об'єкт
```

**Копія потрібна явно:** `b = a.copy()` або `b = list(a)` (поверхнева копія)

---

## 5. Атрибути класу й атрибути екземпляра

```mermaid
flowchart TD
    D1["dog1<br/>name = 'Рекс'"] -->|"клас"| C["Dog — простір імен класу<br/>species = 'Canis'<br/>speak = function"]
    D2["dog2<br/>name = 'Лайка'"] -->|"клас"| C
```

У звичайному класі на кшталт `Dog` кожен екземпляр має свій словник атрибутів. Атрибути класу і методи доступні через клас; не всі об'єкти Python мають `__dict__`.

**Порядок пошуку атрибута `dog1.x`:**

```mermaid
flowchart TD
    X["dog1.x"] --> I{"Є в dog1.#95;#95;dict#95;#95;?"}
    I -->|так| R["Повернути атрибут"]
    I -->|ні| C{"Є в Dog.#95;#95;dict#95;#95;?"}
    C -->|так| R
    C -->|ні| B{"Є в наступних класах MRO?"}
    B -->|так| R
    B -->|ні| E["AttributeError"]
```

> 🔴 Це спрощений порядок. Як `@property` змінює його — у главі [«`__new__`, `__init__` і MRO»](classes_model_lifecycle.md).

---

## 6. Що таке `self` у Python

```python
dog1.speak()
# Python перетворює на:
Dog.speak(dog1)   # dog1 передається як self
```

```mermaid
flowchart TD
    A["dog1.speak()"] --> B["Dog.speak(dog1)"]
    B --> C["self посилається на dog1"]
    C --> D["self.name → dog1.name → 'Рекс'"]
```

---

## 7. Як Python знаходить метод: приклад із двома касами

У кафе дві каси, `front` і `kitchen`, і обидві — об'єкти одного класу. Анна пише `front.close()`. «Де лежить `close`, — питає Максим, — і звідки він знає, яку касу закривати?»

### Перша здогадка: у кожного об'єкта своя копія

```python
class Shift:
    def __init__(self, name):
        self.name = name

    def close(self):
        self.closed = True

front, kitchen = Shift("front"), Shift("kitchen")
print(vars(front))
print("close" in vars(front), "close" in vars(Shift))
```

```text
{'name': 'front'}
False True
```

В об'єкті немає `close`. Тисяча змін користується однією функцією.

### Простеж за рішенням

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

        Ask["front.close"] --> Own{"є у vars(front)?"}
        Own -->|ні| Class{"є у vars(Shift)?"}
        Class -->|так| Bind["прив'язати: self = front"]
        Bind --> Call["close(front)"]
        Class -->|"ні, і в батьків немає"| Error["AttributeError"]
        class Ask step
        class Own,Class decision
        class Bind warning
        class Call success
        class Error error
```

```python
print(front.close.__func__ is kitchen.close.__func__)
print(front.close.__self__ is front)
front.close()
print(vars(front))
print(vars(kitchen))
```

```text
True
True
{'name': 'front', 'closed': True}
{'name': 'kitchen'}
```

Функція одна, а отримувачі різні. Виклик записав `closed` у `front`, а `kitchen` не змінилася. Пара «функція + об'єкт» називається **bound method** (прив'язаний метод).

🤔 **Як думаєш:** що зробить `Shift.close(kitchen)` і чи відрізняється це від `kitchen.close()`?

```python
Shift.close(kitchen)
print(vars(kitchen))
```

```text
{'name': 'kitchen', 'closed': True}
```

<details markdown="1">
<summary>Перевір себе</summary>

Те саме. Через клас ти отримуєш звичайну функцію, тому `self` передаєш сам. Крапка після екземпляра робить це за тебе.

</details>

### Пастка: дані в класі

Той самий пошук пояснює відому несподіванку. Список, записаний у класі, — один на всіх:

```python
class Till:
    receipts = []

    def add(self, amount):
        self.receipts.append(amount)

a, b = Till(), Till()
a.add(100)
print(b.receipts, vars(a))
```

```text
[100] {}
```

`self.receipts` не знайшлося в об'єкті, тому Python узяв його з класу. Створюй список в `__init__`, і кожна каса матиме свій.

🤔 **Як думаєш:** а якщо метод пише `self.count = self.count + 1`, де `count = 0` лежить у класі?

```python
class Counter:
    count = 0

    def add(self):
        self.count = self.count + 1

x, y = Counter(), Counter()
x.add()
print(x.count, y.count, Counter.count)
```

```text
1 0 0
```

<details markdown="1">
<summary>Перевір себе</summary>

Змінюється лише `x`. Читання знаходить нуль у класі, а присвоєння завжди пише в об'єкт. З `append` було інакше: він змінив спільний список і нічого не присвоював.

</details>

---

## 8. Області видимості (LEGB) і класи

```python
X = "глобальна"

class MyClass:
    X = "класова"

    def show(self):
        X = "локальна"
        print(X)       # локальна
        print(self.X)  # класова

    def show_global(self):
        print(X)       # глобальна

obj = MyClass()
obj.show()
obj.show_global()
```

**Два незалежні механізми пошуку:**

Пошук імені зупиняється на першому знайденому значенні. Для атрибутів діє інший механізм.

```mermaid
flowchart TD
    A["print(X)"] --> L{"L: локальне ім'я?"}
    L -->|так| LR["локальна"]
    L -->|ні| E["E: зовнішні функції, не клас"]
    E -->|"не знайдено"| G["G: глобальні імена"]
    G -->|"не знайдено"| B["B: вбудовані імена"]
    B -->|"не знайдено"| NE["NameError"]
    S["print(self.X)"] --> I["Атрибути екземпляра"]
    I -->|"якщо X відсутній"| C["Атрибути MyClass і базових класів"]
    C --> CR["класова"]
```

**Правило:**

- `print(X)` без `self` → шукає L → E → G → B. Простір імен класу не є E для звичайного методу.
- `print(self.X)` → пошук атрибута: у простому випадку в екземплярі, потім у класі й базових класах. Дескриптори можуть змінити пріоритет ([точніша картина](classes_model_lifecycle.md)).

---

## 9. `isinstance`, `type` та `issubclass`: у чому різниця

```python
class Animal:
    pass

class Bird(Animal):
    pass

class Fish(Animal):
    pass

duck = Bird()
```

| Перевірка | Результат | Чому |
|---|---|---|
| `type(duck) is Bird` | `True` | Точний тип |
| `type(duck) is Animal` | `False` | Точний тип не враховує успадкування |
| `isinstance(duck, Bird)` | `True` | Екземпляр Bird |
| `isinstance(duck, Animal)` | `True` | Враховує базові класи |
| `issubclass(Bird, Animal)` | `True` | Bird успадковує Animal |
| `issubclass(Bird, Fish)` | `False` | Це різні гілки ієрархії |

---

## 10. Магічні методи (dunder): шпаргалка

| Метод | Коли викликається | Приклад |
|-------|-------------------|---------|
| `__init__(self, ...)` | `MyClass(args)` | Ініціалізація об'єкта |
| `__str__(self)` | `print(obj)`, `str(obj)` | Людиночитабельний вивід |
| `__repr__(self)` | `repr(obj)`, консоль | Технічний вивід для дебагу |
| `__len__(self)` | `len(obj)` | Довжина об'єкта |
| `__eq__(self, other)` | `obj1 == obj2` | Порівняння на рівність |
| `__add__(self, other)` | `obj1 + obj2` | Оператор `+` |

---

## 🧭 Перевір розуміння

<details markdown="1">
<summary>Метод додали в клас уже після створення <code>front</code>. Чи матиме його <code>front</code>?</summary>

Так. Пошук відбувається при кожному зверненні, а в класі новий метод на той час уже є.

</details>

<details markdown="1">
<summary>Чому <code>@staticmethod</code> незручний для <code>close</code>?</summary>

Він не отримує `self`, тож не знатиме, яку зміну закривати. Статичний метод пасує коду, якому не потрібні ні об'єкт, ні клас.

</details>

<details markdown="1">
<summary>У методі написано <code>print(X)</code>, а <code>X</code> оголошено лише в тілі класу. Що станеться?</summary>

`NameError`. Простір імен класу не входить у пошук LEGB для методу. До атрибута класу звертаються через `self.X` або `MyClass.X`.

</details>

<details markdown="1">
<summary>Чому для перевірки «це доставка?» беруть <code>isinstance</code>, а не <code>type(x) is Delivery</code>?</summary>

`type(x) is Delivery` дає `False` для кожного нащадка. `isinstance` враховує базові класи, тож `TaxiDelivery` теж вважається доставкою.

</details>

## Практика

- [Класи та екземпляри](../../practice/05_oop/01_classes_instances.ipynb) — картка класу, `self`, `__repr__` з автоматичною перевіркою.
- [Атрибути класу](../../practice/05_oop/02_class_attributes.ipynb) — спільні й власні дані, пастка зі списком.

## Документація Python

- [Класи](https://docs.python.org/uk/3/tutorial/classes.html) — простори імен, екземпляри, спільні змінні класу.
- [`isinstance` та `issubclass`](https://docs.python.org/3/builtins/functions.html#isinstance) — що саме перевіряє кожна.

## Далі

**Точка росту.** `front.close` без дужок уже є чимось: у нього є `__func__` і `__self__`. Отже, метод — теж об'єкт, і його можна покласти у змінну. Що це за об'єкт, коли він створюється і чим відрізняється від функції, лямбди чи замикання: [«Функції, методи, `classmethod` і `staticmethod`»](classes_model_functions.md).
