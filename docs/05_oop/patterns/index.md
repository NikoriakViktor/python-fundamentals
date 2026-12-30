# 🏛️ Класи як архітектурні патерни — зміст

> Кожен патерн — **окремий файл** у цій папці, з посиланням на розділ, де він з'являється. Тут — як читати UML-діаграми і карта: який файл відкрити.

Наприкінці частини про ООП в Анни вже десятки класів: `Order`, `DeliveryService`, `Delivery` з нащадками, `SafeOrder`, `Money`, `Menu`. Максим каже, що більшість із них — не її винахід: досвідчені розробники давно дали таким рішенням назви — **патерни**. Ця сторінка — карта: з якого розділу прийшов клас Анни і як називається його роль.

Цей файл — **загальний зміст** усіх матеріалів книги про класи. Звідси можна перейти до трьох видів матеріалів:

1. **Як влаштовані класи Python.** [Класи та об'єкти в Python](classes_mental_model.md) пояснює, що відбувається при `Order(...)`, де шукаються атрибути і звідки береться `self`. Це сім глав, кожна закінчується питанням до наступної:
    - механізм: [функції, методи, `classmethod` і `staticmethod`](classes_model_functions.md) → [`type`, метаклас і «object is not callable»](classes_model_type.md) → [`__new__`, `__init__` і MRO](classes_model_lifecycle.md);
    - карта вбудованих класів у Mermaid: [типи даних](classes_map_data.md) → [ітератори, генератори, контекстні менеджери](classes_map_behavior.md) → [ієрархія винятків, `Mock`, потоки](classes_map_errors.md).
2. **Інтерактивна карта і сторінки класів.** [Інтерактивна карта](../../interactive/classes_object_map.html) має три вкладки. «Схема» (Beginner / Advanced) — тут можна викликати методи самому; там є `module` і метаклас `ABCMeta`. «Групування» показує всі класи за родинами. Кожен клас — посилання на свою сторінку: пояснення, ієрархія, протоколи, методи з прикладами і справжнім виводом Python. Усі сторінки разом зібрано в [списку класів](../../interactive/classes/index.html).
3. **Як будувати архітектуру.** Вкладка [«Архітектура»](../../interactive/classes_object_map.html#arch) інтерактивної карти описує п'ять кроків від картки класу до зібраної програми. Для кожного принципу SOLID і 13 патернів там є проблема, засоби Python, якими їх реалізують (`ABC`, `Protocol`, `@classmethod`, функції, `@dataclass`, `with`…), приклад зі справжнім виводом і пояснення.
4. **Наші класи як архітектурні патерни.** Це 21 файл, кожен пов'язаний з ноутбуком свого розділу. Нижче є короткий опис кожного й таблиця «патерн → файл».

---

## З якого рішення почати

Ірина просить додати нічний тариф. Анна вже пише другий клас доставки. Максим запитує, чи змінився шлях кур’єра. «Ні, тільки розрахунок ціни». Тоді спробуй передати [функцію розрахунку](pattern_01_callback.md). Чи доведеться змінити доставку, коли з’явиться святковий тариф?

Коли потрібно міняти правила незалежно, порівняй [стратегію](pattern_03_strategy.md) та [композицію](pattern_03_composition.md). Якщо складно перевірити тариф без справжньої зовнішньої служби, відкрий [впровадження залежностей](pattern_01_dependency_injection.md). До [SOLID](solid_principles.md) повернися з власним прикладом зміни, яка зачепила забагато класів.

Для першого проходу вистачить одного такого рішення та [практики](../../practice/05_oop/07_patterns.ipynb). Решту схем відкривай за потреби.

## Що де лежить: коротко про кожен файл

### [Класи і простір імен](../01_classes.ipynb)
- [Фабричний метод](pattern_01_factory_method.md): `Order.from_line` і `Promo.from_text` розбирають «сирий» рядок в одному місці замість десяти.
- [Сервіс і агрегат](pattern_02_service_aggregate.md): `DeliveryService` володіє клієнтами й замовленнями і стежить за правилами між ними.
- [Титанік: класи](titanic_uml_classes.md): `Passenger.from_series` і `TitanicAnalyzer` перетворюють рядок таблиці на об'єкт з поведінкою.

### [Успадкування і поліморфізм](../03_inheritance_polymorphism.ipynb)
- [Шаблонний метод](pattern_01_template_method.md): `Delivery.describe()` однаковий для всіх, а `fare()` у кожного підкласу свій.
- [Міксин](pattern_02_mixin.md): `NightMixin` додає нічну надбавку будь-якій доставці. Тут же пояснено MRO і `super()`.
- [Композиція](pattern_03_composition.md): `ComposedDelivery` складає доставку з частин, коли підкласів стає забагато.
- [Титанік: успадкування](titanic_uml_inheritance.md): ієрархія пасажирів за класами кают, `Lifeboat` і `RescueSystem` для евакуації за пріоритетом.

### [Інкапсуляція](../05_encapsulation.ipynb)
- [Скінченний автомат](pattern_01_state_machine.md): `SafeOrder` змінює статус лише дозволеними переходами; `_status` закрито через `@property`.
- [Машини: інкапсуляція](cars_uml_encapsulation.md): `Car`, `GasolineCar`, `ElectricCar` і `CarFleet`, захищені поля пального й заряду.

### [property, декоратори, дандери](../07_property_dunder.ipynb)
- [Дескриптор](pattern_01_descriptor.md): один клас `Positive` перевіряє всі три поля `Tariff`.
- [Об'єкт-значення](pattern_02_value_object.md): `Money` не дає скласти гривні з кілометрами.
- [Стратегія](pattern_03_strategy.md): способи оплати і знижки взаємозамінні, без ланцюжка `if kind == ...`.
- [Об'єкт-функція](pattern_04_callable_object.md): `Surge` має налаштування і викликається як функція (`__call__`).
- [Контейнер](pattern_05_container.md): `Menu` і `Cart` підтримують `len`, `in`, `[]` і `for`, як вбудовані колекції.
- [Машини: дескриптори](cars_uml_descriptors.md): дескриптори `PositiveNumber`, `RangedNumber`, `ValidatedChoice` і порівняння машин (`__lt__`, `__eq__`).

### [Ітератори і генератори](../../03_functions/09_iterators_advanced.ipynb)
- [Ітератор](pattern_01_iterator.md): `ShiftLog` можна обходити, не знаючи, як він зберігає записи. Ще тут `ShiftLogIterator` і `Peekable`.

### [Тестування](../../04_program/09_pytest.ipynb)
- [Впровадження залежності](pattern_01_dependency_injection.md): `notify_client` отримує шлюз ззовні, тому тест підставляє `FakeGateway` або `Mock`.

### [Структури даних](../../06_algorithms/17d_dispatch_package.ipynb)
- [Фасад](pattern_01_facade.md): `Dispatcher` ховає п'ять структур за трьома простими діями.

### Поглиблення
- [Контекстний менеджер](../../04_program/context_manager_pattern.md): `ListTransaction` відкочує зміни при помилці, `DataLoader` гарантовано закривається.
- [«Смачно» і ShopHub — від каси до звіту](analytics_architecture.md)
- [Шаблонний метод в аналітиці](pattern_template_method_analytics.md): `DatasetAnalyzer` — спільний «двигун» звітів для продажів і повернень.

### Принципи
- [SOLID](solid_principles.md): п'ять принципів на класах книги. Тут же реальна помилка LSP: `ElectricCar` повертав кВт·год там, де всі чекали літри.

---

## Як читати UML-діаграму класу

Прямокутник — клас. У ньому три частини: **назва**, **атрибути** (що об'єкт знає), **методи** (що вміє).

```mermaid
classDiagram
    direction LR
    class Order {
        +id: int
        +bill: float
        -_status: str
        +from_line(line, order_id)$ Order
        +meal() str
        -_move(new_status) None
    }
    note for Order "+ публічне, - внутрішнє (_ на початку)<br>$ у кінці — classmethod / staticmethod"
```

Стрілки між класами — це **зв'язки**. Їх лише п'ять, і саме вони відрізняють архітектуру від купи класів:

| Стрілка | Як пишеться | Що означає | Приклад з книги |
|---|---|---|---|
| `A <\|-- B` | трикутник | **успадкування**: `B` є різновидом `A` | `Delivery <\|-- TaxiDelivery` |
| `A <\|.. B` | трикутник пунктиром | **реалізація інтерфейсу**: `B` вміє те, що обіцяє `A` | `PaymentMethod <\|.. CardPayment` |
| `A *-- B` | зафарбований ромб | **композиція**: `A` створює `B` і володіє ним; без `A` немає `B` | `Dispatcher *-- Queue` |
| `A o-- B` | порожній ромб | **агрегація**: `A` тримає `B`, але `B` живе й сам | `Customer o-- Order` |
| `A ..> B` | пунктирна стрілка | **залежність**: `A` лише користується `B` | `DeliveryService ..> Order` (викликає `from_line`) |

---

## Карта: патерн → розділ → файл

| # | Патерн | Розділ | Класи | Яку проблему вирішує | Файл |
|---|---|---|---|---|---|
| 1 | Фабричний метод | [Правила класу](../01a_class_rules.ipynb) | `Order.from_line`, `Promo.from_text` | об'єкт треба створити з «сирого» рядка | [`pattern_01_factory_method.md`](pattern_01_factory_method.md) |
| 2 | Сервіс + агрегат | [Сервіс доставки](../01b_delivery_service.ipynb) | `DeliveryService`, `Customer` | хтось має керувати багатьма об'єктами і правилами між ними | [`pattern_02_service_aggregate.md`](pattern_02_service_aggregate.md) |
| 3 | Шаблонний метод + поліморфізм | [Наслідування](../03_inheritance_polymorphism.ipynb) | `Delivery` → `Pickup`, `TaxiDelivery`, `CourierDelivery` | однаковий алгоритм, різні кроки | [`pattern_01_template_method.md`](pattern_01_template_method.md) |
| 4 | Міксин | [Наслідування](../03_inheritance_polymorphism.ipynb) | `NightMixin`, `NightTaxi` | одну добавку треба приєднати до різних класів | [`pattern_02_mixin.md`](pattern_02_mixin.md) |
| 5 | Композиція замість успадкування | [Наслідування](../03_inheritance_polymorphism.ipynb) | `ComposedDelivery` | комбінацій стає забагато для підкласів | [`pattern_03_composition.md`](pattern_03_composition.md) |
| 6 | Скінченний автомат + інкапсуляція | [Інкапсуляція](../05_encapsulation.ipynb) | `SafeOrder`, `ReturnableOrder` | статус не можна міняти як заманеться | [`pattern_01_state_machine.md`](pattern_01_state_machine.md) |
| 7 | Дескриптор | [Дескриптори](../07a_descriptors.ipynb) | `Positive`, `Tariff` | однакова перевірка для багатьох полів | [`pattern_01_descriptor.md`](pattern_01_descriptor.md) |
| 8 | Об'єкт-значення | [Приклад `@dataclass` у Python: кошик, гроші, замовлення](../07a_dataclass_value_entity.ipynb) | `Money` | гроші не можна плутати з числами | [`pattern_02_value_object.md`](pattern_02_value_object.md) |
| 9 | Стратегія | [Декоратори класів у Python: реєстр і `total_ordering`](../07b_class_decorators.ipynb) | `CardPayment`, `CashPayment`, `StudentDiscount` | спосіб дії міняється, а код, що його викликає, — ні | [`pattern_03_strategy.md`](pattern_03_strategy.md) |
| 10 | Об'єкт-функція | [Dunder-методи](../07_property_dunder.ipynb) | `Surge` | функції потрібна пам'ять (налаштування) | [`pattern_04_callable_object.md`](pattern_04_callable_object.md) |
| 11 | Контейнер | [Dunder-методи](../07_property_dunder.ipynb) | `Menu`, `Cart` | свій клас має поводитися як `dict` чи `list` | [`pattern_05_container.md`](pattern_05_container.md) |
| 12 | Ітератор | [Ітератори](../../03_functions/09_iterators_advanced.ipynb) | `ShiftLog`, `ShiftLogIterator`, `Peekable` | обійти дані, не знаючи, як вони зберігаються | [`pattern_01_iterator.md`](pattern_01_iterator.md) |
| 13 | Контекстний менеджер (транзакція) | [Контекстні менеджери](../../04_program/07_context_managers.ipynb) | `ListTransaction`, `DataLoader` | ресурс треба гарантовано закрити або відкотити | [`context_manager_pattern.md`](../../04_program/context_manager_pattern.md) |
| 14 | Впровадження залежності + тестовий двійник | [pytest](../../04_program/09_pytest.ipynb) | `SmsGateway`, `FakeGateway`, `Mock` | код ходить у мережу, а тест — не повинен | [`pattern_01_dependency_injection.md`](pattern_01_dependency_injection.md) |
| 15 | Фасад | [Структури даних](../../06_algorithms/17d_dispatch_package.ipynb) | `Dispatcher` над `Queue`, `MinHeap`, `Stack`, `Trie`, `LRUCache` | п'ять структур даних, а користувачу потрібні три дії | [`pattern_01_facade.md`](pattern_01_facade.md) |
| 16 | Шаблонний метод у аналітиці | [Проєкт аналітики](../09_analytics_engine_project.ipynb) | `DatasetAnalyzer` → `SalesAnalyzer`, `ReturnAnalyzer` | спільний «двигун» звітів, різні метрики | [`pattern_template_method_analytics.md`](pattern_template_method_analytics.md) |
| 17 | Титанік | [Титанік: класи](../02_classes_titanic_lab.ipynb), [Приклад наслідування в Python: MRO на даних «Титаніка»](../04_inheritance_titanic_lab.ipynb) | `Passenger` → `FirstClassPassenger`…, `Lifeboat`, `RescueSystem`, `TitanicAnalyzer` | дані з таблиці стають поведінкою; евакуація за пріоритетом | [`titanic_uml_classes.md`](titanic_uml_classes.md) · [`titanic_uml_inheritance.md`](titanic_uml_inheritance.md) |
| 18 | Машини | [Машини: інкапсуляція](../06_cars_lab.ipynb), [Машини: дескриптори](../08_descriptors_lab.ipynb) | `Car` → `GasolineCar`, `ElectricCar`, `CarFleet`, `PositiveNumber` | захист полів, порівняння, однакові перевірки | [`cars_uml_encapsulation.md`](cars_uml_encapsulation.md) · [`cars_uml_descriptors.md`](cars_uml_descriptors.md) |
| 19 | SOLID | усі розділи ООП | усі вище | як писати класи, щоб зміна не ламала інше | [`solid_principles.md`](solid_principles.md) |

---

## Підсумок: як обрати патерн

| Якщо ти бачиш у коді… | Спробуй | Файл |
|---|---|---|
| той самий розбір рядка в багатьох місцях | фабричний метод `@classmethod` | [1](pattern_01_factory_method.md) |
| правила між об'єктами розкидані по коду | сервіс, що володіє колекціями | [2](pattern_02_service_aggregate.md) |
| копії одного алгоритму з різними кроками | шаблонний метод | [3](pattern_01_template_method.md), [16](pattern_template_method_analytics.md) |
| ту саму добавку в різних підкласах | міксин | [4](pattern_02_mixin.md) |
| вибух кількості підкласів | композиція | [5](pattern_03_composition.md) |
| `obj.status = ...` будь-де | автомат + `@property` | [6](pattern_01_state_machine.md) |
| однакові `@property`-перевірки | дескриптор | [7](pattern_01_descriptor.md) |
| числа, які легко переплутати | об'єкт-значення | [8](pattern_02_value_object.md) |
| `if kind == ...: ... elif ...` | стратегія | [9](pattern_03_strategy.md) |
| функцію з налаштуваннями | об'єкт з `__call__` | [10](pattern_04_callable_object.md) |
| клас, який мав би поводитися як `dict` / `list` | протокол контейнера | [11](pattern_05_container.md) |
| обхід, що залежить від сховища | ітератор / генератор | [12](pattern_01_iterator.md) |
| `try/finally` для закриття ресурсу | контекстний менеджер | [13](../../04_program/context_manager_pattern.md) |
| функцію, що сама створює мережевий клієнт | впровадження залежності | [14](pattern_01_dependency_injection.md) |
| багато структур, а дій потрібно мало | фасад | [15](pattern_01_facade.md) |

> Патерн — не мета, а відповідь на конкретну незручність. Якщо незручності немає, патерн лише додає класів.

## Далі

Сторінки патернів стоять у меню за абеткою, а читати їх зручніше в порядку розділів — так, як їх з'єднують стрілки ← → унизу кожної сторінки: почни з [фабричного методу `Order.from_line`](pattern_01_factory_method.md) і йди до [SOLID на класах розділу ООП](solid_principles.md). Після патернів — [практика частини «ООП і патерни»](../../practice/05_oop/index.md), а потім частина «Алгоритми»: [Що таке Big O: складність алгоритмів на прикладах Python](../../06_algorithms/01_big_o.ipynb).
