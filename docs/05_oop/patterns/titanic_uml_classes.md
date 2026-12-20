# UML лабораторної «Титанік»: класи

> **Розділ:** [ООП на реальних даних: пасажири Титаніка](../02_classes_titanic_lab.ipynb) · **Інтерактивна версія:** [titanic_uml_classes.html](../../interactive/titanic_uml_classes.html)
> **Як читати UML і всі патерни розділу:** [зміст](index.md) · ментальна модель класів — [`classes_mental_model.md`](classes_mental_model.md)
> Усі приклади запущено на Python 3.12; вивід під кодом — справжній.

Схема до першої тренувальної лабораторної, яку Максим дав Анні на відкритих даних «Титаніка» (не з кафе — це окрема вправа на справжніх даних). **UML** — стандартна мова схем для класів: прямокутник — клас із полями й методами, стрілка — зв'язок між класами (як читати — у [змісті](index.md)).

---

## Пасажир і аналізатор

Тут на одному наборі даних видно чотири патерни одразу: **фабричний метод** (`from_series`), **шаблонний метод з поліморфізмом** (`lifeboat_priority`), **композиція** (`RescueSystem` має шлюпки) і **аналітичний сервіс** (`TitanicAnalyzer`).

**Проблема.** Рядок `DataFrame` — це словник з 15 колонок. Питання «чи це дитина?», «який рівень квитка?» доводиться ставити рядку щоразу заново.

**Рішення.** `Passenger` знає **одного** пасажира і відповідає на питання про нього. `TitanicAnalyzer` знає **список** пасажирів і рахує статистику. Створення з рядка — фабричні методи.

```mermaid
classDiagram
    direction LR
    class Passenger {
        +species: str = "Homo sapiens"  «атрибут класу»
        +allowed_embark_ports: tuple  «атрибут класу»
        +count: int  «лічильник усіх пасажирів»
        +sex: str
        +age: float
        +pclass: int
        +fare: float
        +survived: int
        +embarked: str
        +sibsp: int
        +parch: int
        +is_child() bool
        +survived_text() str
        +ticket_level() str
        +family_size() int
        +from_dict(data)$ Passenger
        +from_series(row)$ Passenger
        +is_valid_port(port)$ bool
    }
    class TitanicAnalyzer {
        +passengers: list~Passenger~
        +survival_rate() float
        +survived_passengers() list
        +non_survivors() list
        +children() list
        +average_fare() float
        +survival_by_class() dict
        +women_who_survived() list
        +to_dataframe() DataFrame
        +plot_survival_hist() None
    }
    class DataFrame {
        <<pandas>>
    }
    TitanicAnalyzer o-- "*" Passenger : аналізує
    Passenger ..> DataFrame : from_series(row)
    TitanicAnalyzer ..> DataFrame : to_dataframe()
```

**Що видно з діаграми.** `species` і `allowed_embark_ports` — атрибути **класу**: одні на всіх пасажирів. `sex`, `age` — атрибути **екземпляра**. `count` змінюється через `Passenger.count += 1`, а не `self.count += 1`: інакше кожен пасажир отримав би власну копію лічильника.

**Запах для SOLID.** `TitanicAnalyzer` і рахує, і малює (`plot_survival_hist`). Це дві причини змінюватися — див. [SRP](solid_principles.md#s--принцип-єдиної-відповідальності).

---

← [Патерн: сервіс і агрегат — `DeliveryService`](pattern_02_service_aggregate.md) · [зміст](index.md) · [Патерн: шаблонний метод і поліморфізм — `Delivery`](pattern_01_template_method.md) →
