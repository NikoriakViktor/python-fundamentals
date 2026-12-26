# Патерн 1: Callback (Зворотний виклик)

> **Рівень:** Beginner → Intermediate
> **Розділ:** [«Замикання в Python: `nonlocal`, callback і фабрика функцій»](../../03_functions/12_callbacks_closures.ipynb) · **Інтерактивна версія:** [pattern_01_callback.html](../../interactive/pattern_01_callback.html)

Ще в частині про функції Анна передавала функцію як аргумент — `key=` у `sorted`, обробники команд сервісу. Максим каже, що в цього прийому є назва — **зворотний виклик** (callback), і він ще не раз трапиться: у класах, потоках, веб-фреймворках. Приклад нижче навмисно абстрактний (обробка числа), щоб нічого не відволікало від самої ідеї.

---

> 🧭 **Цей файл — не визначення. Це подорож.**
> Ти сам відкриєш патерн Callback через реальну проблему.

---

## 🔴 Крок 1 — Проблема

Є функція, яка обробляє дані:

```python
def process_data(data):
    result = data * 2
    print(f"Результат: {result}")
```

Все працює. Але приходить нове завдання:

> «Іноді треба друкувати результат. Іноді — зберігати у файл. Іноді — відправляти в API.»

---

❓ **Питання до тебе:**
Як би ти це вирішив? Подумай хвилину перед тим, як читати далі.

---

## 🟡 Крок 2 — Наївне рішення

Перше, що спадає на думку — додати параметр `mode`:

```python
def process_data(data, mode):
    result = data * 2

    if mode == "print":
        print(f"Результат: {result}")
    elif mode == "save":
        save_to_file(result)
    elif mode == "api":
        send_to_api(result)
```

Виглядає логічно. Але подивись уважніше.

---

❓ **Питання:**
Що станеться, коли з'явиться четвертий варіант? П'ятий? Десятий?

> Відповідь: функція буде рости нескінченно. Кожне нове завдання — ще один `elif`. Функція, яка мала обробляти дані, перетворюється на монстра, що знає все про всі можливі виходи.

---

## 🔴 Крок 3 — Три причини, чому це погано

```
❌ Функція порушує SRP (Single Responsibility Principle)
   → вона і обробляє дані, і вирішує що з ними робити

❌ Функцію важко тестувати
   → щоб перевірити обробку, треба ще й мокати save_to_file і send_to_api

❌ Систему важко розширювати
   → кожне нове джерело даних потребує зміни self функції
```

---

❓ **Питання:**
Яка саме частина функції є «чужою»? Що вона робить таке, що не є її справою?

> Відповідь: рядки з `print`, `save_to_file`, `send_to_api` — це **не обробка даних**. Це **реакція на результат**. `process_data` не повинна знати про це нічого.

---

## 💡 Крок 4 — Ідея: винести «що робити» назовні

Якщо функція не повинна знати, що робити з результатом — хай **хтось інший це скаже**.

```
Функція: «Я вмію обробляти дані. Але що робити з результатом — вирішуй ти.»
Викликач: «Окей, ось функція — виконай її, коли буде готово.»
```

---

❓ **Питання:**
Якщо функцію можна передати як аргумент (ти це вже знаєш з розділу [«Замикання в Python: `nonlocal`, callback і фабрика функцій»](../../03_functions/12_callbacks_closures.ipynb)) — як би виглядала нова сигнатура `process_data`?

---

## 🤯 Крок 5 — Злом: передаємо функцію

```python
def handle_result(result):
    print(f"Результат: {result}")

# Передаємо функцію як аргумент — БЕЗ дужок!
def process_data(data, handler):
    result = data * 2
    handler(result)      # викликаємо тоді, коли готово


process_data(10, handle_result)   # Результат: 20
```

Зупинись і перечитай рядок `handler(result)`.

`process_data` не знає, що таке `handle_result`. Вона знає лише одне: «є якась функція, і я маю викликати її з результатом». **Що саме вона зробить — не моя справа.**

---

❓ **Питання:**
Хто тут знає **коли** викликати? А хто знає **що** робити?

> Відповідь:
>
> - `process_data` знає **коли** (коли обробка завершена)
> - `handle_result` знає **що** (надрукувати)
>
> Ці дві відповідальності тепер розділені.

---

🧩 **Мінівправа:**
Напиши дві функції-обробники: `save_result(result)` і `send_to_api(result)`. Викликай `process_data` тричі — з різними обробниками. Переконайся, що сама `process_data` не змінюється.

---

## 💥 Крок 6 — Назва

Функція, яку ти **передаєш** іншій функції, щоб та викликала її «потім» — це і є **callback**.

```
callback = "передзвони мені"
```

```
process_data → знає КОЛИ викликати
handler      → знає ЩО робити
```

Ти не вигадав нічого нового. Ти просто зрозумів, чому це патерн.

---

## 🍕 Крок 7 — Аналогія: замовлення піци

```
Ти замовляєш піцу і залишаєш номер телефону.

Ти (викликач)   → передаєш номер (callback)
Піцерія         → process_data (знає коли дзвонити)
Твій телефон    → handle_result (знає що робити коли подзвонять)

Піцерія не знає, що ти будеш робити коли зателефонують.
Їй байдуже. Її справа — приготувати піцу і натиснути кнопку дзвінка.
```

Саме так працює callback у коді.

---

## ⚠️ Крок 8 — Критична помилка початківців

Ось помилка, яку роблять усі хоча б раз:

```python
# ❌ НЕПРАВИЛЬНО — викликаємо функцію одразу!
process_data(10, handle_result())

# ✅ ПРАВИЛЬНО — передаємо об'єкт функції
process_data(10, handle_result)
```

Різниця між `handle_result` і `handle_result()`:

| Запис | Що це | Результат |
|---|---|---|
| `handle_result` | Сам об'єкт функції | Передається як аргумент |
| `handle_result()` | Виклик функції прямо зараз | Передається **результат** (можливо `None`) |

---

❓ **Питання:**
Що станеться, якщо `handle_result()` повертає `None`, і `process_data` спробує викликати цей `None` як функцію?

> Відповідь: `TypeError: 'NoneType' object is not callable`. Python скаже, що `None` не можна викликати.

---

🧩 **Мінівправа-пастка:**
Запусти обидва варіанти і подивись на помилки. Запам'ятай відчуття від `TypeError` — ти зустрінеш цю помилку в реальному коді.

---

## ⚙️ Крок 9 — Реальний патерн: Success / Error

У реальних системах обробка може завершитись успіхом або помилкою. Callback можна мати два:

```python
def process_data(data, on_success, on_error):
    try:
        result = data * 2
        on_success(result)          # викликаємо якщо все ок
    except Exception as e:
        on_error(str(e))            # викликаємо якщо щось пішло не так


def success(result):
    print(f"✅ Успіх: {result}")

def error(msg):
    print(f"❌ Помилка: {msg}")


process_data(10, on_success=success, on_error=error)   # ✅ Успіх: 20
process_data("x", on_success=success, on_error=error)  # ❌ Помилка: ...
```

`process_data` не знає, що робити з успіхом і помилкою. Вона знає лише **коли** щось трапилось — і делегує реакцію.

---

❓ **Питання:**
Яку перевагу дає цей підхід у порівнянні з `try/except` прямо у `process_data`?

> Відповідь: ти можеш підключати різні реакції без зміни `process_data`. У тестах — `on_success` зберігає результат у змінну. У production — відправляє в Slack. У логах — пише у файл. Один код, різна поведінка.

---

## 📐 Діаграма: Базовий Callback

```mermaid
flowchart TD
    Client["👤 Викликач<br>(знає що треба зробити)"]
    Main["⚙️ process_data(data, handler)<br>(знає коли викликати)"]
    CB["🔧 handler(result)<br>(знає як реагувати)"]
    Result["✅ Готово"]

    Client -->|"передає функцію як аргумент"| Main
    Main -->|"handler(result) — коли готово"| CB
    CB --> Result

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class Client decision
    class Main,Result success
    class CB warning
```

---

## 📐 Діаграма: Success / Error розгалуження

```mermaid
flowchart TD
    Input["📥 process_data(data, on_success, on_error)"]
    Try{"Обробка<br>успішна?"}
    S["✅ on_success(result)"]
    E["❌ on_error(message)"]
    End["🏁 Done"]

    Input --> Try
    Try -->|"так"| S --> End
    Try -->|"ні"| E --> End

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class Try warning
    class S success
    class E error
```

---

## 📐 Діаграма: Event-driven (GUI / Web)

```mermaid
sequenceDiagram
    participant Dev as 👨‍💻 Developer
    participant Sys as 🖥️ Framework / System
    participant CB as 🔧 Callback

    Dev->>Sys: button.on_click(my_handler)
    Note over Sys: Зберігає посилання<br/>на функцію. Не викликає одразу.
    Note over Sys: ... пізніше, коли користувач клікнув ...
    Sys->>CB: my_handler(event)
    CB-->>Sys: result
```

---

## 🌍 Де це в реальному світі

Callback — один з найпоширеніших патернів у Python. Ти вже використовував його, не знаючи назви.

### `sorted()` з ключем

```python
words = ["banana", "fig", "apple", "date"]

# len — це callback! sorted викликає len(word) для кожного елемента
sorted(words, key=len)       # ['fig', 'date', 'apple', 'banana']

# lambda — анонімний callback
sorted(words, key=lambda w: w[-1])  # сортування за останньою літерою
```

### Pandas `.apply()`

```python
import pandas as pd

df = pd.DataFrame({"price": [100, 250, 80]})

# apply передає кожне значення у callback-функцію
df["discounted"] = df["price"].apply(lambda x: x * 0.9)
```

### GUI / Tkinter

```python
import tkinter as tk

def on_click():
    print("Кнопку натиснуто!")

button = tk.Button(text="Click me", command=on_click)  # on_click — callback
# button не викликає on_click зараз — тільки коли користувач натисне
```

### asyncio / Celery

```python
# Celery: виконай задачу і виклич callback коли готово
result = add.delay(4, 6)
result.then(on_success=notify_user, on_error=log_error)
```

---

## 🏗️ Крок 10 — Архітектурна ідея

Callback — це не просто «передача функції». Це **архітектурний принцип**:

```
Core Logic   → не знає деталей реакції
Callbacks    → підключають конкретну поведінку
```

Це основа двох великих ідей:

| Принцип | Що означає |
|---|---|
| **Extensibility** | Додаєш нову поведінку без зміни існуючого коду |
| **Dependency Inversion** | Модуль залежить від абстракції (функція), а не від конкретики (print/save/api) |

Саме тому всі фреймворки використовують callbacks: вони не можуть знати, що **твій** код хоче зробити з результатом. Тому вони залишають «гачок» — місце, куди ти передаєш свою функцію.

---

## 🧩 Приклад: одна функція — три реакції

`process_number(n, callback)` подвоює число й передає результат у callback. Три різні callback-функції реагують по-різному, а сама `process_number` не змінюється жодного разу:

```python
def process_number(n, callback):
    result = n * 2
    callback(result)

def print_result(result):
    print("Результат:", result)

def square_result(result):
    print("Квадрат:", result ** 2)

def cube_result(result):
    print("Куб:", result ** 3)

for callback in (print_result, square_result, cube_result):
    process_number(5, callback)
```

```text
Результат: 10
Квадрат: 100
Куб: 1000
```

Чому працює: `process_number` знає, **коли** реагувати, а callback — **як**. Нова реакція — нова маленька функція, а не правка `process_number`.

---

## 📋 Ключові правила

| Правило | Чому важливо |
|---|---|
| `handler` без дужок | Передаємо об'єкт, а не результат виклику |
| Callback знає **що** | Основна функція знає тільки **коли** |
| Один код — різна поведінка | Підмінюй callbacks без зміни логіки |
| `on_success` + `on_error` | Стандартний патерн для асинхронних операцій |
| Callbacks = «гачки» | Фреймворки залишають місця для твого коду |
