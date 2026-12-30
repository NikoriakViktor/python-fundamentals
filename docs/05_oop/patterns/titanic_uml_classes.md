# UML лабораторної «Титанік»: класи

> **Розділ:** [ООП на реальних даних: пасажири Титаніка](../02_classes_titanic_lab.ipynb) · **Інтерактивна версія:** [titanic_uml_classes.html](../../interactive/titanic_uml_classes.html)
> **Як читати UML і всі патерни розділу:** [зміст](index.md) · ментальна модель класів — [`classes_mental_model.md`](classes_mental_model.md)
> Усі приклади — для Python 3.12.

Максим накрив долонею три з чотирьох карток. На четвертій стояв плюс.

— Ця людина вижила, — сказала Анна. — А скільки всього вижило, я ж не бачу. Забери руку.

Він відкрив ще два плюси й один мінус.

— Троє з чотирьох. Тепер можу й частку порахувати. Три поділити на чотири — 75 %.

У [четвертому уроці](../02_survival.ipynb) Анна повторює дослід у Python. На схемі кожен прямокутник показує клас, його дані й методи.

---

## Пасажир і аналізатор

У таблиці з лабораторної `df.iloc[0]` повертає один рядок як `Series`. Метод `Passenger.from_series` бере з нього вік, клас квитка та інші дані й створює одну картку.

`Passenger` може сказати, чи вижила ця людина. Щоб знайти частку, `TitanicAnalyzer` бере весь список карток. Лічильник `Passenger.count` враховує навіть пробні картки, тому ділити треба на довжину списку, який ми досліджуємо.

```mermaid
classDiagram
    direction LR
    class Passenger {
        +species: str = "Homo sapiens"  «атрибут класу»
        +allowed_embark_ports: tuple  «атрибут класу»
        +count: int  «лічильник об’єктів»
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
