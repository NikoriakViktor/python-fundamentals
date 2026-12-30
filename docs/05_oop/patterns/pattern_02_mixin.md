# Патерн: міксин — `NightMixin`

> **Розділ:** [Наслідування і поліморфізм](../03_inheritance_polymorphism.ipynb) · **Інтерактивна версія:** [pattern_02_mixin.html](../../interactive/pattern_02_mixin.html)
> **Як читати UML і всі патерни розділу:** [зміст](index.md) · ментальна модель класів — [`classes_mental_model.md`](classes_mental_model.md)
> Усі приклади — для Python 3.12.

У [досліді з двома чеками](../03c_mro.ipynb) таксі на Печерськ коштувало 90 грн. Максим змінює район на Оболонь, де базова ціна 80 грн. Анна ділить 80 на десять й отримує 8. Три такі частини дають 24 грн надбавки. Де на схемі взяти 80, а де додати 24?

---

**Проблема.** Нічна надбавка 30 % потрібна і таксі, і дронам, і кур'єрам. Підкласи `NightTaxi`, `NightDrone`, `NightCourier`, кожен з копією формули, — це дублювання.

У `NightMixin.fare` виклик `super().fare()` шукає перший метод `fare` після `NightMixin` у MRO конкретного об’єкта. Для таксі його дає `TaxiDelivery`. Міксин отримує 80 і повертає 104.

```mermaid
classDiagram
    class Delivery {
        +fare() int
        +describe() str
    }
    class TaxiDelivery {
        +fare() int
        +describe() str
    }
    class NightMixin {
        <<mixin>>
        +fare() int  super().fare() * 1.3
        +describe() str  super() + " (ніч)"
    }
    class NightTaxi
    Delivery <|-- TaxiDelivery
    TaxiDelivery <|-- NightTaxi
    NightMixin <|-- NightTaxi
    note for NightTaxi "class NightTaxi(NightMixin, TaxiDelivery)<br>MRO: NightTaxi → NightMixin → TaxiDelivery → Delivery → object"
```

```python
class NightMixin:
    def fare(self):
        return round(super().fare() * 1.3)

    def describe(self):
        return super().describe() + " (ніч)"

class NightTaxi(NightMixin, TaxiDelivery):
    pass

print(NightTaxi(3, "Оболонь", "Іра").describe())
print([c.__name__ for c in NightTaxi.__mro__])
```

```text
Таксі №3: Оболонь, 104 грн, ~25 хв, водій Іра (ніч)
['NightTaxi', 'NightMixin', 'TaxiDelivery', 'Delivery', 'object']
```

**Чому міксин першим.** Python шукає метод зліва направо за `__mro__`. `NightMixin.fare` знаходиться раніше, бере `super().fare()` у `TaxiDelivery` (80) і множить: `round(80 * 1.3) = 104`.

**Де ще зустрінеш:** у Django `LoginRequiredMixin`, `PermissionRequiredMixin` у класах-представленнях. Правило те саме: міксин — зліва, основний клас — справа.

**Пастка:** міксин без `super()` обриває ланцюжок, і батьківська логіка тихо зникає.

---

← [Патерн: шаблонний метод і поліморфізм — `Delivery`](pattern_01_template_method.md) · [зміст](index.md) · [Патерн: композиція замість успадкування — `ComposedDelivery`](pattern_03_composition.md) →
