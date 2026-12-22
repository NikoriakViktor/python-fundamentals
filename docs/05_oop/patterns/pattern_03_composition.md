# Патерн: композиція замість успадкування — `ComposedDelivery`

> **Розділ:** [Наслідування і поліморфізм](../03_inheritance_polymorphism.ipynb) · **Інтерактивна версія:** [pattern_03_composition.html](../../interactive/pattern_03_composition.html)
> **Як читати UML і всі патерни розділу:** [зміст](index.md) · ментальна модель класів — [`classes_mental_model.md`](classes_mental_model.md)
> Усі приклади — для Python 3.12.

## Чому вийшло 207 замість 210?

Замовлення коштує 200 грн. Знижка учасника діє на товари, кур’єр бере 10 грн за кілометр. Максим закриває останню колонку. «Що зміниться, якщо замість самовивозу обрати доставку за три кілометри?»

| Покупець | Самовивіз | Кур’єр, 3 км |
| --- | ---: | ---: |
| Звичайна ціна | 200 | 230 |
| Знижка 10 % | 180 | 210 |

Анна спочатку отримала 207, бо зменшила на 10 % і плату кур’єра. Тепер вона обчислює ціну товарів і доставку окремо та додає результати. Для нового транспорту достатньо замінити правило доставки.

Ірина хоче нічну надбавку, промокоди, а скоро ще й експрес-доставку. Анна порахувала: класів-комбінацій стає більше, ніж способів доставки. Максим спитав: «А якщо доставка не **є** нічною, а **має** правило ціни?» Відповідь — композиція (розділ [Наслідування і поліморфізм](../03_inheritance_polymorphism.ipynb)).

---

**Проблема.** Види доставки × нічна надбавка × промокод × експрес — підкласів стає `NightPromoExpressTaxi`. Кожна нова «добавка» подвоює кількість класів.

**Рішення.** Не успадковувати поведінку, а **передати її об'єктом**. `ComposedDelivery` не знає формули ціни: вона приходить ззовні функцією `pricing`.

```mermaid
classDiagram
    direction LR
    class ComposedDelivery {
        +order_id: int
        +district: str
        +kind: str
        +pricing: Callable
        +fare() int  pricing(district)
    }
    class Pricing {
        <<interface>>
        +#95;#95;call#95;#95;(district) int
    }
    class flat_price {
        <<function>>
    }
    class night_price {
        <<function>>
    }
    ComposedDelivery o-- Pricing : має
    Pricing <|.. flat_price
    Pricing <|.. night_price
```

```python
class ComposedDelivery:
    def __init__(self, order_id, district, pricing, kind):
        self.order_id, self.district, self.pricing, self.kind = order_id, district, pricing, kind

    def fare(self):
        return self.pricing(self.district)

flat = lambda district: 40
night = lambda district: round(60 * 1.3)
print(ComposedDelivery(5, "Поділ", flat, "Кур'єр").fare(),
      ComposedDelivery(6, "Поділ", night, "Таксі вночі").fare())
```

```text
40 78
```

**Навіщо.** Нова формула — нова функція, без нового класу. Формулу можна змінити **під час роботи** програми (`d.pricing = night`) — успадкування так не вміє.

**Коли що.** «Таксі — це різновид доставки» → успадкування. «Доставка має спосіб рахувати ціну» → композиція. Відома порада з книги «Design Patterns» (GoF): *віддавай перевагу композиції над успадкуванням*.

---

← [Патерн: міксин — `NightMixin`](pattern_02_mixin.md) · [зміст](index.md) · [UML «Титанік»](titanic_uml_inheritance.md) →
