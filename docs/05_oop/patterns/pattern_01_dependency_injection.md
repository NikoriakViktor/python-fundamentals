# Патерн: впровадження залежності і тестовий двійник — `SmsGateway`

> **Розділ:** [Тестування з pytest](../../04_program/09_pytest.ipynb) · **Інтерактивна версія:** [pattern_01_dependency_injection.html](../../interactive/pattern_01_dependency_injection.html)
> **Як читати UML і всі патерни розділу:** [зміст](index.md) · ментальна модель класів — [`classes_mental_model.md`](classes_mental_model.md)
> Усі приклади запущено на Python 3.12; вивід під кодом — справжній.

Після п'ятничної історії з тарифом Анна пише тести на все. Але функція, що надсилає клієнтам кафе SMS «замовлення в дорозі», у тесті надсилала б справжні повідомлення — і кожне коштує гроші. Максим показує, як передати шлюз параметром, щоб у тесті підставити «двійника».

---

**Проблема.** `notify_client` надсилає SMS. Якщо функція сама створює `SmsGateway()`, тест щоразу піде в мережу і витратить гроші.

**Рішення.** Функція **отримує** шлюз параметром (впровадження залежності, Dependency Injection). У програмі передають справжній `SmsGateway`, у тесті — **двійника**: `FakeGateway` або `Mock`.

```mermaid
classDiagram
    direction LR
    class Gateway {
        <<interface>>
        +send(phone, text) None
    }
    class SmsGateway {
        +send(phone, text) None  мережа, гроші
    }
    class FakeGateway {
        +sent: list
        +send(phone, text) None  записує в список
    }
    class Mock {
        <<unittest.mock>>
        +send.assert_called_once_with(...)
        +send.side_effect
    }
    class notify_client {
        <<function>>
        +notify_client(order_id, phone, minutes, gateway) bool
    }
    Gateway <|.. SmsGateway
    Gateway <|.. FakeGateway
    Gateway <|.. Mock
    notify_client ..> Gateway : отримує параметром
```

```python
def notify_client(order_id, phone, minutes, gateway):
    try:
        gateway.send(phone, f"Замовлення №{order_id} буде за {minutes} хв")
    except ConnectionError:
        return False
    return True

fake = FakeGateway()
print(notify_client(7, "+380670000000", 40, fake), fake.sent,
      notify_client(7, "+380670000000", 40, SmsGateway()))
```

```text
True [('+380670000000', 'Замовлення №7 буде за 40 хв')] False
```

**Де ще зустрінеш:** `Depends(...)` у FastAPI — той самий принцип, тільки залежності передає фреймворк. У тестах FastAPI підміняють їх через `app.dependency_overrides`.

---

← [Патерн: ітератор — `ShiftLog` і `Peekable`](pattern_01_iterator.md) · [зміст](index.md) · [Патерн: фасад — `Dispatcher`](pattern_01_facade.md) →
