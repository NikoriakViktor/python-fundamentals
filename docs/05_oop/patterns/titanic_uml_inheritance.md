# UML лабораторної «Титанік»: успадкування

> **Розділ:** [Приклад наслідування в Python: MRO на даних «Титаніка»](../04_inheritance_titanic_lab.ipynb) · **Інтерактивна версія:** [titanic_uml_inheritance.html](../../interactive/titanic_uml_inheritance.html)
> **Як читати UML і всі патерни розділу:** [зміст](index.md) · ментальна модель класів — [`classes_mental_model.md`](classes_mental_model.md)
> Усі приклади — для Python 3.12.

Схема до другої тренувальної лабораторної на даних «Титаніка»: ієрархія пасажирів і координатор евакуації. Саме тут Анна зрозуміла, що правило поведінки має жити там, де його неможливо оминути. Як читати UML — у [змісті](index.md).

---

## Класи пасажирів і рятувальна система

**Проблема.** Пріоритет у шлюпку залежить від класу квитка. Варіант з `if p.pclass == 1: ... elif ...` у функції евакуації змушує правити евакуацію при кожній зміні правил.

**Рішення.** Кожен клас пасажира **сам** знає свій пріоритет (`lifeboat_priority`). `RescueSystem` лише сортує за ним — і не знає, які класи пасажирів існують.

```mermaid
classDiagram
    class Passenger {
        +passenger_id: int
        +sex: str
        +age: float
        +fare: float
        +survived: int
        +pclass: int
        +who: str  man / woman / child
        +alone: bool
        +is_child() bool
        +survival_label() str
        +lifeboat_priority() int  базово 0
        +from_series(row)$ Passenger
    }
    class FirstClassPassenger {
        +lifeboat_priority() int  3, +2 жінка, +3 дитина
    }
    class SecondClassPassenger {
        +lifeboat_priority() int  2, +1 жінка, +2 дитина
    }
    class ThirdClassPassenger {
        +lifeboat_priority() int  1, +1 жінка, +2 дитина
    }
    class Lifeboat {
        +boat_id: int
        +capacity: int = 20
        +passengers: list
        +has_space() bool
        +add_passenger(p) bool
    }
    class RescueSystem {
        +lifeboats: list~Lifeboat~
        +saved: list
        +not_saved: list
        +evacuate(passengers) tuple
        +report() None
    }
    class FairRescueSystem {
        +evacuate(passengers) tuple  спершу жінки й діти
        +report_by_class() None
    }
    Passenger <|-- FirstClassPassenger
    Passenger <|-- SecondClassPassenger
    Passenger <|-- ThirdClassPassenger
    RescueSystem "1" *-- "*" Lifeboat : має шлюпки
    FairRescueSystem "1" *-- "*" Lifeboat
    Lifeboat "1" o-- "0..capacity" Passenger : садить
    RescueSystem ..> Passenger : sorted(key=lifeboat_priority)
```

```python
CLASSES = {1: FirstClassPassenger, 2: SecondClassPassenger, 3: ThirdClassPassenger}

def make_passenger(row):                       # фабрика: клас обирається за pclass
    return CLASSES[row["pclass"]].from_series(row)

people = [make_passenger(r) for r in rows]     # 5 пасажирів
rs = RescueSystem([Lifeboat(1, 2), Lifeboat(2, 1)])   # лише 3 місця
saved, lost = rs.evacuate(people)
```

```text
[First#1(man, p=3), Third#2(woman, p=2), Third#3(child, p=3), Secon#4(woman, p=3), Third#5(man, p=1)]
врятовані: [First#1(man, p=3), Third#3(child, p=3), Secon#4(woman, p=3)]
ні: [Third#2(woman, p=2), Third#5(man, p=1)]
[Lifeboat#1 [2/2], Lifeboat#2 [1/1]]
```

**Що показав запуск.** Чоловік з першого класу (пріоритет 3) потрапив у шлюпку, а жінка з третього (пріоритет 2) — ні. Правило «спершу жінки й діти» в такій формулі не виконується. Тому в лабораторній є `FairRescueSystem` — і завдяки поліморфізму її можна написати, **не змінюючи** жодного класу пасажира.

**Композиція, а не успадкування.** `RescueSystem` не є шлюпкою і не є пасажиром — вона **має** шлюпки. Перевірка «є чи має» з [пояснення UML](index.md#як-читати-uml-діаграму-класу) тут дає однозначну відповідь.

[Ромб успадкування](../04_mro.ipynb)

У досліді з чотирма картками Анна отримала D, B, C, A, object. Уяви, що B перевіряє суму, C готує звіт, а A записує його. Виклик super().save() у B продовжить пошук після B і знайде C.save. Якщо прибрати цей виклик, порядок класів не зміниться, але до запису звіту справа не дійде.

```mermaid
classDiagram
    direction BT
    class A {
        +save()
    }
    class B {
        +save()  super().save()
    }
    class C {
        +save()  super().save()
    }
    class D {
        +save()  super().save()
    }
    A <|-- B
    A <|-- C
    B <|-- D
    C <|-- D
    note for D "D.\_\_mro\_\_ = D → B → C → A → object<br>super() у B веде до C, а не до A"
```

## Дві галочки на серветці

— Я перевірила обидві шлюпки. У кожній по двоє, як і домовлялися.

Максим повернув серветку до Анни. Під першою шлюпкою стояли номери 1 і 2. Під другою — 2 і 4.

— А де третя картка?

— Чотири місця, чотири записи… — Анна зачепила його руку олівцем і завмерла. — Я б поставила дві галочки й віддала тобі цей звіт. Що ж я тоді перевірила?

**Затули праву шлюпку.** Чи видно помилку з лівої? Тепер відкрий обидві. Яку перевірку додаси, якщо в черзі стояли 1, 2, 3, 4?

<details>
<summary>Підказка Максима</summary>

— Уяви, що це квитки в кіно. Я відриваю корінець, коли ти заходиш. Скільки корінців від квитка №2 у мене може бути?

</details>

— Один. Дай мені всю чергу. Звірю, скільки разів кожна картка з’явилася у двох шлюпках разом. А якщо люди залишилися на березі, додам і їх до перевірки.

— Ти щойно сформулювала **інваріант**. Це умова, яка має виконуватися після кожної посадки. Місткість контролює окрема шлюпка. Звірити всі списки може координатор.

```python
from collections import Counter

queue = [1, 2, 3, 4]
left, right = [1, 2], [2, 4]
print(Counter(queue) - Counter(left + right))  # Counter({3: 1})
print(Counter(left + right) - Counter(queue))  # Counter({2: 1})
```

**Спробуй у кафе.** Кур’єри взяли замовлення 11, 12 і 12, 14. Замовлення 13 залишилося на касі. Що треба виправити у звіті, якщо кожне із замовлень 11–14 має бути або в одного кур’єра, або на касі?

[Перевір на двох списках Анни](../04c_manifest.ipynb) · [Хто отримує останні місця](../04e_boarding_rules.ipynb)


---

← [Патерн: композиція замість успадкування — `ComposedDelivery`](pattern_03_composition.md) · [зміст](index.md) · [Патерн: скінченний автомат та інкапсуляція — `SafeOrder`](pattern_01_state_machine.md) →
