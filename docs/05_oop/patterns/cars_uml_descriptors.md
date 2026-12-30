# UML лабораторної «Машини»: дескриптори

> **Розділ:** [Від ручного контролю до автоматичного: дескриптори](../08_descriptors_lab.ipynb) · **Інтерактивна версія:** [cars_uml_descriptors.html](../../interactive/cars_uml_descriptors.html)
> **Як читати UML і всі патерни розділу:** [зміст](index.md) · ментальна модель класів — [`classes_mental_model.md`](classes_mental_model.md)
> Усі приклади — для Python 3.12.

Анна повертається до автопарку, який хоче Ірина. Максим просить її намалювати класи з лабораторної про дескриптори, щоб на одній схемі було видно, де живе правило «більше за 0». **UML** — стандартна мова схем для класів: прямокутник — клас із полями й методами, стрілка — зв'язок між класами (як читати — у [змісті](index.md)).

---

## Дескриптори замість однакових перевірок

**Проблема.** Після розділу [`@property` й область видимості](../05a_property_scope.ipynb) у `Car` три поля потребують однакової перевірки «число > 0»: `mpg`, `weight`, `horsepower`. Три `@property` з сеттерами — це три копії одного коду.

**Рішення.** Дескриптор `PositiveNumber` (той самий механізм, що `Positive` у [розділі 7](pattern_01_descriptor.md)). У лабораторній ще два: `RangedNumber(min, max)` і `ValidatedChoice(choices)`. А `MyProperty` показує, що сам `@property` — це просто дескриптор, який можна написати руками.

```mermaid
classDiagram
    direction LR
    class Descriptor {
        <<protocol>>
        +#95;#95;set_name#95;#95;(owner, name)
        +#95;#95;get#95;#95;(instance, owner)
        +#95;#95;set#95;#95;(instance, value)
    }
    class PositiveNumber {
        +name: str
        +storage: str  "_" + name
        +#95;#95;set#95;#95;() TypeError / ValueError
    }
    class RangedNumber {
        +min_val
        +max_val
    }
    class ValidatedChoice {
        +choices
    }
    class MyProperty {
        +fget
        +fset
        +setter(fset) MyProperty
    }
    class Car {
        +mpg: PositiveNumber
        +weight: PositiveNumber
        +horsepower: PositiveNumber
        +name: str
        +origin: str
        +efficiency() float
        +power_to_weight() float
        +#95;#95;lt#95;#95;(other) bool
        +#95;#95;eq#95;#95;(other) bool
    }
    class CarWithAcceleration {
        +acceleration: property  0 < a ≤ 30
    }
    Descriptor <|.. PositiveNumber
    Descriptor <|.. RangedNumber
    Descriptor <|.. ValidatedChoice
    Descriptor <|.. MyProperty
    Car *-- "3" PositiveNumber : атрибути класу
    Car <|-- CarWithAcceleration
```

```python
fleet = CarFleet([GasolineCar("ford", 18, 3500, 130, "usa"),
                  ElectricCar("leaf", 40, 3300, 110, "japan"),
                  GasolineCar("vw", 30, 2200, 70, "europe")])
print(len(fleet), fleet[0], fleet.most_efficient(), fleet.sorted_by_efficiency())
print([(c.name, c.efficiency()) for c in fleet])
Car("x", -5, 3000, 100, "usa")
Car("x", "20", 3000, 100, "usa")
```

```text
3 GasolineCar('ford', mpg=18) ElectricCar('leaf', mpg=40) [GasolineCar('ford', mpg=18), GasolineCar('vw', mpg=30), ElectricCar('leaf', mpg=40)]
[('ford', 18), ('leaf', 100.0), ('vw', 30)]
ValueError mpg має бути > 0, отримано -5
TypeError mpg має бути числом, отримано str
```

**Помітив?** `most_efficient()` повертає `leaf`, хоча `max` дивиться на `mpg` (40), а не на `efficiency()` (100). `__lt__` порівнює одне, а метод називається про інше. Такі розбіжності між назвою і поведінкою — перше, що ловить SOLID-огляд.

## Чи переживе картка другу правку?

Тарас змінив потужність із 86 на 90. Ірина дивиться на 90 миль на галон.

— Але ж я перевірила обидва числа, — каже Анна. — Як перевірити, що одне з них **лишилося на місці**?

Перед тим як розгорнути відповідь, намалюй стан машини після кожного запису. Почни з 25 миль на галон.

<details markdown="1">
<summary>Максим кладе поруч два квитки із сьомого ряду</summary>

— Зміни номер місця на моєму квитку. Що станеться з твоїм?

— Нічого. Отже, після зміни потужності я маю перевірити й економність. Для нашого дескриптора кожне поле потребує окремого екземпляра, бо той пам’ятає один ключ.

</details>

У [лабораторній](../08_descriptors_lab.ipynb) повтори дослід із вагою другої машини. Які три числа мають лишитися без змін?

---

← [Патерн: контейнер — `Menu`](pattern_05_container.md) · [зміст](index.md) · [Патерн: ітератор — `ShiftLog` і `Peekable`](pattern_01_iterator.md) →
