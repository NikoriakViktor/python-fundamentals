# SOLID на класах розділу ООП

> **Розділ:** [ООП: класи, наслідування, інкапсуляція, дескриптори](index.md) · **Інтерактивна версія:** [solid_principles.html](../../interactive/solid_principles.html)
> **Як читати UML і всі патерни розділу:** [зміст](index.md) · ментальна модель класів — [`classes_mental_model.md`](classes_mental_model.md)
> Усі приклади — для Python 3.12.

## Чи можна ще раз натиснути «Оплатити»?

Ірина зателефонувала вранці. Учора, якраз коли Анна розраховувалася за вечерю, у принтері закінчився папір. Тепер новий рулон на місці, а кнопки «Копія» в застосунку немає.

— Натисни ще раз… — почала Анна й осіклася. — Зачекай. Я спершу перевірю на навчальній касі.

Кожен виклик `pay` у цій моделі додає запис про списання. Замість банку маємо список. Скільки записів буде після другої спроби?

```python
charges = []
copies = []

def pay(amount, paper):
    charges.append(amount)
    if not paper:
        raise OSError("Out of paper")
    copies.append(amount)

try:
    pay(180, paper=False)
except OSError:
    pay(180, paper=True)

print(charges, copies)
assert charges == [180, 180] and copies == [180]
```

— Один чек і два списання. А я ж учора навчила [журнал](analytics_architecture.md) відкидати повтори. Тепер бачу, що журнал може відмовитися записати другий продаж, коли гроші вже списані вдруге. **Я навіть не знаю, яку частину операції мені дозволено повторити.**

Спробуй закрити рукою всі рядки, які після успішної оплати більше не можна виконувати. Що знадобиться принтеру з першого виклику?

<details markdown="1">
<summary>Максим дістає квиток із гаманця</summary>

— Коли я попросив тебе ще раз надіслати фото квитка, ти відкрила форму купівлі чи галерею?

</details>

— Галерею. Я вже мала квиток. Так само тут маю оплачений продаж. Передам функції копії тільки цей запис і спосіб видати текст. Доступу до списання їй не дам.

— Це **розділення відповідальності**. А тепер обери, чим у тесті замінити принтер.

Анна відкрила чистий список. Функції досить передати його метод `append`. Для вправи відтворимо незмінний запис про оплачений продаж із попереднього проєкту.

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Sale:
    order_id: int
    amount: int

def receipt_text(sale):
    return f"№{sale.order_id} · {sale.amount} UAH"


def issue_copy(sale, send_text):
    send_text(receipt_text(sale))


sale = Sale(7, 180)
printed = []
issue_copy(sale, printed.append)
assert printed == ["№7 · 180 UAH"]
```

## Що станеться з номером чека?

Новий принтер Ірини приймає байти UTF-8. Анна підставила `bytearray().extend` замість `printed.append`. Обидва методи приймають один аргумент. Чи цього досить?

```python
device = bytearray()
try:
    issue_copy(sale, device.extend)
except TypeError as error:
    print(error)
```

— Я перевіряла кількість аргументів. А що саме пристрій зробить із символом `№`, не запитала. Як зберегти один текст для телефона й принтера?

<details markdown="1">
<summary>Підказка Максима</summary>

— Набери `"№".encode("utf-8")`. Який із двох пристроїв потребує цього перетворення?

</details>

— Лише принтер. Перетворю текст на байти перед самим записом. І прочитаю їх назад, щоб звірити весь чек.

— Такий перекладач називають **адаптером**.

Анна взяла ще один продаж, повністю оплачений купоном. Спробуй самостійно перевірити, чи не загубиться нуль.

```python
def utf8_output(write_bytes):
    def send_text(text):
        write_bytes(text.encode("utf-8"))

    return send_text

free = Sale(8, 0)
messages = []
device = bytearray()
issue_copy(free, messages.append)
issue_copy(free, utf8_output(device.extend))
assert device.decode("utf-8") == messages[0] == "№8 · 0 UAH"
```

## П’ять запитань Ірини

| Ірина запитує | Що перевіряє Анна |
|---|---|
| S · Чи треба міняти оплату через новий текст чека? | Формат змінюється в `receipt_text`. |
| O · Додамо ще й екран? | Під’єднаємо новий спосіб показати текст, залишивши `issue_copy` як є. |
| L · Чи можна замінити принтер? | За нашим контрактом пристрій має прийняти весь текст, зберегти його зміст і повідомити про збій винятком. Мовчки пропущений чек порушує обіцянку. |
| I · Чи потрібне екрану керування папером? | Для видачі копії вистачає одного виклику з текстом. |
| D · Хто обирає пристрій? | Застосунок під’єднує пристрій до операції, яку потребує видача чека. Правило видачі працює з будь-яким сумісним отримувачем тексту. |

Разом ці принципи називають **SOLID**. Якщо зв’язок обірвався й результат оплати невідомий, спершу треба з’ясувати її статус. Кнопка копії в нашій моделі працює лише з підтвердженим продажем.

Ірина простягнула Анні копію. На звороті Максим написав «Тепер запрошую я».

— Ти хоч раз обереш місце, де я не обслуговую касу?

— Уже обрав. Я готую.

[Перевір обидва пристрої в практикумі](../../practice/05_oop/07_patterns.ipynb) або відкрий [код і тести «Смачно»](https://github.com/NikoriakViktor/python-fundamentals/tree/main/projects/smachno_reports).

## Де ще ми зустрічали ці принципи

| Літера | Принцип | Одним реченням | Де в книзі |
|---|---|---|---|
| **S** | Single Responsibility | у класу одна причина змінюватися | `TitanicAnalyzer` рахує **і** малює |
| **O** | Open/Closed | додаємо варіант через наявний контракт | `Delivery` → `DroneDelivery`; `Passenger` → `FairRescueSystem` |
| **L** | Liskov Substitution | підклас можна підставити замість батька | `ElectricCar.__call__` повертає кВт·год замість літрів |
| **I** | Interface Segregation | малі інтерфейси замість одного великого | `Gateway.send`, `PaymentMethod.pay`, `Menu` лише для читання |
| **D** | Dependency Inversion | залежати від абстракції, отримувати її ззовні | `notify_client(gateway)`, `RescueSystem(lifeboats)`, `Dispatcher(price_function)` |

## S — принцип єдиної відповідальності

**Порушення.** `TitanicAnalyzer` має дві причини змінюватися: зміниться формула статистики або зміниться бібліотека графіків (`seaborn` → `plotly`). Обидві зміни зачеплять один клас.

```mermaid
classDiagram
    direction LR
    class TitanicAnalyzer_before["TitanicAnalyzer (до)"] {
        +survival_rate() float
        +survival_by_class() dict
        +to_dataframe() DataFrame
        +plot_survival_hist() None
    }
    class TitanicStats {
        +survival_rate() float
        +survival_by_class() dict
    }
    class TitanicTable {
        +to_dataframe() DataFrame
    }
    class TitanicPlots {
        +plot_survival_hist(df) None
    }
    TitanicTable ..> TitanicStats : дані
    TitanicPlots ..> TitanicTable : DataFrame
```

**Виправлення.** Статистика окремо, таблиця окремо, графіки окремо. `TitanicStats` тепер можна тестувати без `matplotlib`:

```text
0.6 {1: 0.0, 2: 1.0, 3: 0.67}
```

**Як помітити.** Опиши клас одним реченням без «і». «Рахує статистику пасажирів **і** малює графіки» — два класи.

## O — принцип відкритості/закритості

**Виконано.** `RescueSystem.evacuate` сортує за `p.lifeboat_priority()`. Новий клас `CrewMember(Passenger)` зі своїм пріоритетом додається **без жодної правки** в `evacuate`. Так само `DroneDelivery(Delivery)` не змінює `describe`.

**Порушення виглядало б так:**

```python
def priority(p):                    # кожен новий клас пасажира → правка тут
    if p.pclass == 1: return 3
    elif p.pclass == 2: return 2
    elif p.pclass == 3: return 1
```

**Як помітити.** Ланцюжок `if/elif` за типом чи «видом» об'єкта, який росте з кожною новою вимогою. Ліки — поліморфізм ([патерн «шаблонний метод»](pattern_01_template_method.md)) або стратегія ([патерн «стратегія»](pattern_03_strategy.md)).

## L — принцип підстановки Лісков

**Порушення в лабораторній.** Обидві машини мають `__call__(km)`, але `GasolineCar` повертає **літри**, а `ElectricCar` — **кВт·год**. Код, що працює з «будь-якою `Car`», отримує безглуздий результат і **не падає**:

```python
print("сума «пального» на 100 км:", sum(c(100) for c in fleet))
```

```text
сума «пального» на 100 км: 35.91 ← літри + кВт·год
```

**Виправлення.** Однакова обіцянка для всіх підкласів: повертати величину **разом з одиницею**.

```python
@dataclass(frozen=True)
class Energy:
    amount: float
    unit: str

class GasolineCar2(GasolineCar):
    def __call__(self, km):
        return Energy(super().__call__(km), "л")

class ElectricCar2(ElectricCar):
    def __call__(self, km):
        return Energy(super().__call__(km), "кВт·год")
```

```text
ford Energy(amount=13.07, unit='л')
leaf Energy(amount=15.0, unit='кВт·год')
```

Тепер скласти літри з кВт·год «тихо» неможливо: `Energy` не підтримує `+`, і помилку видно одразу.

```mermaid
classDiagram
    direction LR
    class Car {
        +#95;#95;call#95;#95;(km) Energy
    }
    class GasolineCar2 {
        +#95;#95;call#95;#95;(km) Energy  unit = "л"
    }
    class ElectricCar2 {
        +#95;#95;call#95;#95;(km) Energy  unit = "кВт·год"
    }
    class Energy {
        <<value object>>
        +amount: float
        +unit: str
    }
    Car <|-- GasolineCar2
    Car <|-- ElectricCar2
    Car ..> Energy
```

**Як помітити.** Підклас повертає інший тип чи одиниці, кидає виняток, якого батько не кидав, або ігнорує параметр. Перевірка: «чи працюватиме код, написаний для батька, з цим підкласом **без `isinstance`**?»

## I — принцип розділення інтерфейсів

**Виконано.** У розділах про ООП «інтерфейси» дуже маленькі, і саме тому їх легко реалізувати й підмінити:

| Інтерфейс | Методи | Хто реалізує |
|---|---|---|
| шлюз сповіщень | `send(phone, text)` | `SmsGateway`, `FakeGateway`, `Mock` |
| спосіб оплати | `pay(amount)` | `CardPayment`, `CashPayment` |
| знижка | `apply(amount)` | `StudentDiscount`, `NightDiscount` |
| меню | `len`, `in`, `[]`, `for` — без запису | `Menu` |

**Порушення виглядало б так:** один великий `class Notifier` з `send_sms`, `send_email`, `send_push`, `send_telegram`. `FakeGateway` у тесті мусив би реалізувати всі чотири, хоча `notify_client` користується одним.

**Ще одне місце — `Car`.** Поле `mpg` (милі на галон) для електромобіля не має сенсу, але `ElectricCar` мусить його мати, бо воно в батьківському класі. Чесніше: спільне `Car` без `mpg` і окремі «бензинова» та «електрична» частини.

## D — принцип інверсії залежностей

**Виконано в трьох місцях розділу:**

```mermaid
classDiagram
    direction LR
    class notify_client {
        <<function>>
    }
    class Gateway {
        <<interface>>
        +send(phone, text)
    }
    class RescueSystem {
        +lifeboats
    }
    class Lifeboat
    class Dispatcher {
        -_price_function
    }
    class PriceFunction {
        <<interface>>
        +#95;#95;call#95;#95;(a, b) int
    }
    notify_client ..> Gateway : параметр gateway
    RescueSystem o-- Lifeboat : передані в #95;#95;init#95;#95;
    Dispatcher o-- PriceFunction : price_function=estimate_price
    Gateway <|.. SmsGateway
    Gateway <|.. FakeGateway
```

- `notify_client(order_id, phone, minutes, gateway)` не створює `SmsGateway` сам — отримує будь-який об'єкт з `send`;
- `RescueSystem(lifeboats)` отримує шлюпки ззовні — у тесті можна дати одну шлюпку на 2 місця;
- `Dispatcher(price_function=estimate_price)` — повільний сервіс цін підміняється швидкою функцією.

**Порушення виглядало б так:**

```python
def notify_client(order_id, phone, minutes):
    gateway = SmsGateway()          # жорстко прив'язано: тест піде в мережу
    ...
```

**Як помітити.** Усередині методу є `SomeClient()`, `open(...)`, `requests.get(...)` чи глобальна змінна з ресурсом. Ліки — отримати це параметром ([патерн «впровадження залежності»](pattern_01_dependency_injection.md)). У FastAPI для цього є `Depends`.

## SOLID — не правила, а питання

| Питання до класу | Принцип |
|---|---|
| Які незалежні причини змушують мене змінювати клас? | S |
| Чи можна під’єднати новий варіант через чинний контракт? | O |
| Чи збережеться обіцяна поведінка після підстановки підкласу? | L |
| Чи не змушую я реалізовувати методи, які нікому не потрібні? | I |
| Чи можу я підмінити ресурс у тесті, не чіпаючи код? | D |

> Принципи — інструмент огляду коду, а не обов'язкова архітектура. Почни з конкретної зміни й перевір, які частини програми вона зачіпає.

---

← [Патерн: шаблонний метод в аналітиці — `DatasetAnalyzer`](pattern_template_method_analytics.md) · [зміст](index.md) · [Практика частини «ООП і патерни»](../../practice/05_oop/index.md) →
