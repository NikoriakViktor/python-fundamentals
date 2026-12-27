# Патерн: об'єкт-значення — `Money`

> **Розділ:** [Приклад `@dataclass` у Python: кошик, гроші, замовлення](../07a_dataclass_value_entity.ipynb) · **Інтерактивна версія:** [pattern_02_value_object.html](../../interactive/pattern_02_value_object.html)
> **Як читати UML і всі патерни розділу:** [зміст](index.md) · ментальна модель класів — [`classes_mental_model.md`](classes_mental_model.md)
> Усі приклади — для Python 3.12.

Розробник мобільного застосунку Ірини склав 95 гривень із 20 хвилинами — і програма не заперечила: для неї обидва — просто `int`. Максим запропонував Анні клас для грошей, який знає, що він гроші (розділ [Приклад `@dataclass` у Python: кошик, гроші, замовлення](../07a_dataclass_value_entity.ipynb)).

---

**Проблема.** Гроші як `int`: `100 + 5` — це 105 гривень чи 100 гривень плюс 5 кілометрів? Число не знає, що воно означає.

**Рішення.** Маленький **незмінний** клас, у якого рівність — за значенням, а операції дозволені лише між однаковими величинами.

```mermaid
classDiagram
    class Money {
        <<value object>>
        +amount: int
        +#95;#95;add#95;#95;(other: Money) Money
        +#95;#95;mul#95;#95;(times: int) Money
        +#95;#95;eq#95;#95;(other) bool  за значенням
        +#95;#95;hash#95;#95;() int
        +#95;#95;str#95;#95;() str
    }
    note for Money "@dataclass(frozen=True)<br>не змінюється: кожна операція повертає НОВИЙ Money"
```

```python
@dataclass(frozen=True)
class Money:
    amount: int

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return Money(self.amount + other.amount)

    def __mul__(self, times):
        return Money(self.amount * times)

    def __str__(self):
        return f"{self.amount} грн"

a = Money(100) + Money(50)
print(a, a == Money(150), hash(Money(1)) == hash(Money(1)), {Money(5), Money(5)})
Money(1) + 5
```

```text
150 грн True True {Money(amount=5)}
TypeError: unsupported operand type(s) for +: 'Money' and 'int'
```

**`return NotImplemented`** — не помилка, а сигнал Python: «я не вмію, спитай другий операнд». Якщо й той не вміє — Python сам кидає зрозумілий `TypeError`.

**Чому `frozen=True`.** Незмінний об'єкт можна класти в `set` і ключем у `dict`, передавати куди завгодно — ніхто не змінить суму «за спиною».

**Де ще зустрінеш:** `datetime`, `Decimal`, `Path`, `str` — усе це об'єкти-значення.

---

← [Патерн: дескриптор — `Positive` у `Tariff`](pattern_01_descriptor.md) · [зміст](index.md) · [Патерн: стратегія — способи оплати і знижки](pattern_03_strategy.md) →
