# Патерн: скінченний автомат та інкапсуляція — `SafeOrder`

> **Розділ:** [Інкапсуляція](../05_encapsulation.ipynb) · **Інтерактивна версія:** [pattern_01_state_machine.html](../../interactive/pattern_01_state_machine.html)
> **Як читати UML і всі патерни розділу:** [зміст](index.md) · ментальна модель класів — [`classes_mental_model.md`](classes_mental_model.md)
> Усі приклади — для Python 3.12.

> 🧭 **Інтерактивна схема:** [Життя замовлення](https://nikoriak.dev/python-fundamentals/interactive/flow_05_oop_order_lifecycle.html) — сценарії «Скасувати в дорозі» і «order.bill = …»: `_move` перевіряє `TRANSITIONS`, а властивість без сеттера відповідає `AttributeError`.

— Я вимкнув кнопку скасування, — Максим показав Анні телефон. — Поки кур’єр у дорозі, тепер усе гаразд.

— А якщо я викличу метод з іншої програми?

Він затримав палець над екраном.

— Дивно. Я дивлюсь на телефон і знаю, що натиснути не можна. А що відповість замовлення, я навіть не перевірив.

**Спробуй передбачити відповідь.** Якщо кухня викликала `cook()`, а водій уже викликав `send()`, що має лишитися в історії після невдалого `cancel()`?

<details>
<summary>Підказка Анни</summary>

Закрий долонею екран з кнопками. У тебе залишилися стан `on_the_way` і таблиця переходів. Знайди рядок цього стану. Чи є там `cancelled`?

</details>

— Дозвіл мусить перевірити саме замовлення, — сказав Максим. — Кнопка лише підказує, що доступно. Після відмови в журналі залишаться `new`, `cooking`, `on_the_way`.

Це приклад **скінченного автомата**. Дозволені дії залежать від поточного стану. [Перевір переходи у Python](../05_states.ipynb), а потім спробуй іншу ситуацію. Гість уже забрав пакунок сам. Яке правило зупинить повторну видачу з другого планшета, якщо обидва працюють із тим самим об’єктом?

---

**Проблема.** `order.status = "delivered"` одразу після створення — і замовлення «доставлено», хоча його навіть не готували. Будь-хто може записати будь-що.

**Рішення.** Дві речі разом:

- **скінченний автомат** — таблиця `TRANSITIONS`: з якого статусу в який можна перейти;
- **інкапсуляція** — статус лежить у `_status`, назовні лише `@property` для читання, а змінюють його тільки методи `cook`, `send`, `deliver`, `cancel`.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> new
    new --> cooking : cook()
    new --> cancelled : cancel()
    cooking --> on_the_way : send()
    cooking --> cancelled : cancel()
    on_the_way --> delivered : deliver()
    delivered --> returned : return_order() у ReturnableOrder
    delivered --> [*]
    cancelled --> [*]
```

```mermaid
classDiagram
    class SafeOrder {
        +TRANSITIONS: dict
        +MAX_DISCOUNT: int = 50
        +id: int
        -_bill: float
        -_status: str
        -_history: list
        +bill: float  «property, лише читання»
        +status: str  «property, лише читання»
        +history: tuple  «property, копія»
        +apply_discount(percent) None
        +cook() None
        +send() None
        +deliver() None
        +cancel() None
        -_move(new_status) None
    }
    class ReturnableOrder {
        +TRANSITIONS: dict  + delivered → returned
        -_return_reason: str
        +return_reason: str  «property»
        +return_order(reason) None
    }
    SafeOrder <|-- ReturnableOrder
```

```python
so = SafeOrder(7, 540)
so.cook(); so.send(); so.deliver()
print(so.status, so.history)
so.cancel()
so.status = "new"
```

```text
delivered ('new', 'cooking', 'on_the_way', 'delivered')
ValueError: замовлення №7: не можна delivered → cancelled
AttributeError: property 'status' of 'SafeOrder' object has no setter
```

**Чому `history` повертає `tuple`.** Якби властивість віддавала сам список `_history`, ззовні можна було б зробити `so.history.append("delivered")` в обхід автомата. Кортеж — незмінна копія.

**Розширення без поломки.** `ReturnableOrder` лише **додає** рядок у таблицю переходів. Метод `_move` не змінювався — автомат працює з будь-якою таблицею.

**Де ще зустрінеш:** статуси замовлень, оплат, заявок у будь-якому бекенді; у Django — бібліотека `django-fsm`.

---

← [UML «Титанік»](titanic_uml_inheritance.md) · [зміст](index.md) · [UML «Машини»](cars_uml_encapsulation.md) →
