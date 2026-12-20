# Патерн: стратегія — способи оплати і знижки

> **Розділ:** [`@property`, dunder-методи, дескриптори](../07_property_dunder.ipynb) · **Інтерактивна версія:** [pattern_03_strategy.html](../../interactive/pattern_03_strategy.html)
> **Як читати UML і всі патерни розділу:** [зміст](index.md) · ментальна модель класів — [`classes_mental_model.md`](classes_mental_model.md)
> Усі приклади запущено на Python 3.12; вивід під кодом — справжній.

Кафе приймає картку й готівку, а скоро — й оплату із застосунку. У першій версії Анни кожен новий спосіб оплати означав нову гілку `if` у кількох функціях. Максим показав, як зробити способи оплати взаємозамінними об'єктами (розділ [`@property`, декоратори класів, dunder](../07_property_dunder.ipynb)).

---

**Проблема.** `if payment == "card": ... elif payment == "cash": ...` — і такий `if` повторюється у кожній функції, що працює з оплатою. Новий спосіб оплати → правити всі `if`.

**Рішення.** Кожен спосіб — окремий клас з **однаковим методом** (`pay`, `apply`). Код, що їх використовує, викликає цей метод і не питає, який саме клас перед ним.

```mermaid
classDiagram
    direction LR
    class PaymentMethod {
        <<interface>>
        +pay(amount) str
    }
    class CardPayment {
        +pay(amount) str
    }
    class CashPayment {
        +pay(amount) str
    }
    class Discount {
        <<interface>>
        +apply(amount) int
    }
    class StudentDiscount {
        +apply(amount) int  −10 %
    }
    class NightDiscount {
        +apply(amount) int  −50 грн
    }
    class checkout {
        <<function>>
        +checkout(amount, discount, payment) str
    }
    PaymentMethod <|.. CardPayment
    PaymentMethod <|.. CashPayment
    Discount <|.. StudentDiscount
    Discount <|.. NightDiscount
    checkout ..> PaymentMethod
    checkout ..> Discount
```

```python
def checkout(amount, discount, payment):
    return payment.pay(discount.apply(amount))

print(checkout(300, StudentDiscount(), CardPayment()))
print(checkout(300, NightDiscount(), CashPayment()))
```

```text
картка: 270 грн
готівка кур'єру: 250 грн
```

**Інтерфейс без `class Interface`.** У Python `CardPayment` нічого не успадковує. Досить, щоб у нього був метод `pay` — це **качина типізація**: «якщо крякає як качка — це качка». На діаграмі інтерфейс `<<interface>>` показує саме цю домовленість. У коді її можна записати явно через `typing.Protocol`.

**Де ще зустрінеш:** `sorted(items, key=...)` — `key` теж стратегія. У FastAPI — різні способи автентифікації, у Django — `AUTHENTICATION_BACKENDS`.

---

← [Патерн: об'єкт-значення — `Money`](pattern_02_value_object.md) · [зміст](index.md) · [Патерн: об'єкт-функція — `Surge`](pattern_04_callable_object.md) →
