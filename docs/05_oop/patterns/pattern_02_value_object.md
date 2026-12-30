# Патерн: об'єкт-значення — `Money`

> **Розділ:** [Приклад `@dataclass` у Python: кошик, гроші, замовлення](../07a_dataclass_value_entity.ipynb) · **Інтерактивна версія:** [pattern_02_value_object.html](../../interactive/pattern_02_value_object.html)
> **Як читати UML і всі патерни розділу:** [зміст](index.md) · ментальна модель класів — [`classes_mental_model.md`](classes_mental_model.md)
> Усі приклади — для Python 3.12.

## Один борщ чи два?

У «Смачно» прийшли два однакові повідомлення. В обох борщ за 95 гривень.

— Видалю друге, — сказала Анна. — Не хочу, щоб через обрив зв’язку ми приготували зайву порцію.

— А якщо це я замовив собі таку ж? — Максим обернув до неї свій телефон.

Анна зупинилася.

— За стравою, ціною і навіть часом я не відрізню твоє замовлення від повторної спроби надіслати моє. А що я тоді взагалі порівнюю?

[Відкрий екран кухні](../../interactive/pattern_02_value_object.html). Спочатку передбач результат повторного надсилання, тоді підтвердь нове замовлення з таким самим складом.

<details markdown="1">
<summary>Підказка Максима</summary>

Дві фотографії одного квитка чи два квитки на сусідні місця? Що перевірятимуть на вході до зали?

</details>

— Суму можна замінити іншою такою самою сумою. А талон я знайду за номером, навіть якщо на ньому вже написано «Готово».

— Ціну ми називаємо **об’єктом-значенням**, а замовлення **сутністю**. Для ціни важать сума й валюта. Для замовлення потрібен сталий ідентифікатор.

**Спробуй на іншому екрані.** Ірина продала два сертифікати по 500 грн. Один гість переслав свій сертифікат двічі. Скільки сертифікатів можна погасити? Яка їхня загальна вартість?

<details markdown="1">
<summary>Перевірка Анни</summary>

```python
vouchers = {"A": 500, "B": 500}
received = ["A", "A", "B"]
codes = set(received)
assert len(codes) == 2
assert sum(vouchers[code] for code in codes) == 1000
```

</details>

[Повернутися до замовлень і кошика](../07a_dataclass_value_entity.ipynb).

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

**Чому `frozen=True`.** Цю суму з цілим числом можна класти в `set` і ключем у `dict`, передавати куди завгодно — ніхто не змінить суму «за спиною».

**Де ще зустрінеш:** `datetime`, `Decimal`, `Path`, `str` — усе це об'єкти-значення.

---

← [Патерн: дескриптор — `Positive` у `Tariff`](pattern_01_descriptor.md) · [зміст](index.md) · [Патерн: стратегія — способи оплати і знижки](pattern_03_strategy.md) →
