# UML лабораторної «Машини»: інкапсуляція

> **Розділ:** [Приклад ООП у Python: клас `Car`, інкапсуляція, `__call__`](../06_cars_lab.ipynb) · **Інтерактивна версія:** [cars_uml_encapsulation.html](../../interactive/cars_uml_encapsulation.html)
> **Як читати UML і всі патерни розділу:** [зміст](index.md) · ментальна модель класів — [`classes_mental_model.md`](classes_mental_model.md)
> Усі приклади — для Python 3.12.

## Два ключі на сьомому столику

До п’ятничного сеансу година. Ірина чекає, який ключ повернути в прокат. Анна ставить на синю машину. На кожні сто кілометрів та бере на два літри менше.

Максим розгортає договір. Синя коштує на 100 грн дорожче за вечір. Бензин для обох по 50 грн за літр.

— У мене тепер дві переможниці, — каже Анна. — Одна виграє на заправці, друга в прокаті. Я навіть не знаю, де провести межу.

**Спершу припусти**, скільки має проїхати кур’єр, щоб економія на бензині покрила всю доплату.

<details markdown="1">
<summary>Підказка з конверта від квитків</summary>

Максим пише `100 / 50`.

— Скільки літрів можна купити за різницю в оренді?

</details>

— Два. Саме стільки синя заощадить за сто кілометрів! А якщо прокат змінить ціну, мені не доведеться міняти машину в програмі. Заміню пропозицію.

— Коли `Offer` зберігає машину як частину пропозиції, це **композиція**. Обчислення літрів вона **делегує** машині.

[Зміни відстань та ціну бензину](../../interactive/cars_uml_encapsulation.html). Для нового маршруту Анна взяла 80 км і ціну 60 грн/л. Чи вистачить економії?

```mermaid
classDiagram
    class Offer {
        +fee
        +total(km, price)
    }
    class Car {
        -rate
        +litres_for(km)
    }
    Offer --> Car : litres_for(km)
```

<details markdown="1">
<summary>Перевірка Анни</summary>

```python
blue = 300 + 6 * 80 / 100 * 60
white = 200 + 8 * 80 / 100 * 60
assert (blue, white) == (588, 584)
```

Біла дешевша на 4 грн. [Відтвори сцену в Python](../06_cars_lab.ipynb).

</details>

Схема до лабораторної про автопарк Ірини: Анна вчиться захищати дані машин від `car.mpg = -5` і навчити `sorted` порівнювати машини. **UML** — стандартна мова схем для класів: прямокутник — клас із полями й методами, стрілка — зв'язок між класами (як читати — у [змісті](index.md)).

---

## Інкапсуляція і порівняння

У наступних уроках `Car` описує картку з показником US mpg. Множники в `efficiency()` задають умовні бали. Вони не впливають на літри чи кВт·год.

**Проблема.** `car._mpg = -5` — і вся статистика парку зламана. А `sorted(cars)` для своїх класів просто падає: Python не знає, яка машина «менша».

**Рішення.**

- `_mpg` — «не чіпай ззовні» за домовленістю, `__weight` — ім'я спотворюється в `_Car__weight`. Для зміни показника передбачено `set_mpg`, для читання ваги є `get_weight`.
- `__lt__` і `__eq__` — тепер працюють `sorted`, `max`, `==`.
- `__call__` — машина «рахує пальне», як функція.
- `CarFleet` — контейнер (`__len__`, `__getitem__`) над списком машин.

```mermaid
classDiagram
    class Car {
        +name: str
        #_mpg: float  «захищене за домовленістю»
        -__weight: float  «стає _Car__weight»
        +origin: str
        +set_mpg(value) None  перевіряє > 0
        +get_weight() float
        +info() str
        +#95;#95;str#95;#95;() str
        +#95;#95;repr#95;#95;() str
        +#95;#95;eq#95;#95;(other) bool
        +#95;#95;lt#95;#95;(other) bool
        +#95;#95;len#95;#95;() int
    }
    class GasolineCar {
        +efficiency() float  mpg × 1.0
        +#95;#95;call#95;#95;(km) float  літри
    }
    class DieselCar {
        +efficiency() float
        +#95;#95;call#95;#95;(km) float  літри
    }
    class ElectricCar {
        +efficiency() float  mpg × 2.5
        +#95;#95;call#95;#95;(km) float  кВт·год ⚠
    }
    class CarFleet {
        +cars: list~Car~
        +#95;#95;len#95;#95;() int
        +#95;#95;getitem#95;#95;(i) Car
        +most_efficient() Car  max(cars)
        +sorted_by_efficiency() list  sorted(cars)
    }
    Car <|-- GasolineCar
    Car <|-- DieselCar
    Car <|-- ElectricCar
    CarFleet o-- "*" Car
    note for CarFleet "max() і sorted() працюють,<br>бо в Car є \_\_lt\_\_"
```

---

← [Патерн: скінченний автомат та інкапсуляція — `SafeOrder`](pattern_01_state_machine.md) · [зміст](index.md) · [Патерн: дескриптор — `Positive` у `Tariff`](pattern_01_descriptor.md) →

## Хто виправив пробіг у журналі?

— Пам’ятаєш [журнал кухні](../05a_property_scope.ipynb)? — Анна показала Максимові записи про техогляд. — Я знову повертаю кортеж. Можна віддавати механікові.

— А можна мені виправити одну цифру у твоєму примірнику?

**Перед запуском** виріши, чи побачить Анна 12000, 12 або помилку.

```python
class ServiceLog:
    def __init__(self):
        self._visits = [{"km": 12000}]

    @property
    def visits(self):
        return tuple(self._visits)


log = ServiceLog()
copy = log.visits
copy[0]["km"] = 12
print(log.visits)
```

— Дванадцять?! Я можу довести, що ніхто не замінив елемент кортежу. І бачу, що пробіг змінився. То що саме я скопіювала?

**Перевір здогадку.** Чи однаковими будуть результати `copy is log.visits` і `copy[0] is log.visits[0]`?

<details markdown="1">
<summary>Серветка Максима</summary>

Максим розгорнув серветку з їхніми іменами й поклав її між двома меню.

— У кожного своє меню. А скільки в нас серветок?

</details>

— Два кортежі, один словник! У кухні елементами були рядки. Тут я можу змінити число в словнику, поки сам словник лишається на місці.

— Саме так працює **поверхнева копія**. Коли ми будуємо кортеж зі списку, новий контейнер зберігає посилання на ті самі елементи.

Ірина попросила показати пробіги для графіка. Анна сама вибрала, що повертати. **Спробуй спершу написати гетер для `readings`.**

<details markdown="1">
<summary>Перевірка Анни</summary>

```python
class ChartLog:
    def __init__(self):
        self._visits = []

    def record(self, km):
        if type(km) is not int or km < 0:
            raise ValueError(km)
        self._visits.append({"km": km})

    @property
    def readings(self):
        return tuple(visit["km"] for visit in self._visits)


chart = ChartLog()
chart.record(12000)
first = chart.readings
chart.record(13500)
assert first == (12000,)
assert chart.readings == (12000, 13500)
```

— Для графіка вистачить чисел, — Анна склала меню. — А серветку я заберу.

— Я вже почав хвилюватися, що ти віддаси її разом із рахунком.

</details>
