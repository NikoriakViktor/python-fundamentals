# Патерн: фасад — `Dispatcher`

> **Розділ:** [Структури даних диспетчерської → пакет `dispatch`](../../06_algorithms/17_data_structures_package.ipynb) · **Інтерактивна версія:** [pattern_01_facade.html](../../interactive/pattern_01_facade.html)
> **Як читати UML і всі патерни розділу:** [зміст](index.md) · ментальна модель класів — [`classes_mental_model.md`](classes_mental_model.md)
> Усі приклади запущено на Python 3.12; вивід під кодом — справжній.

Забігаємо наперед: коли доставка виросте в диспетчерську (частина про алгоритми), в Анни з'явиться п'ять структур даних — черга, купа, стек, префіксне дерево, кеш. Максим порадить сховати їх за одним класом із кількома зрозумілими діями. Ідею й схему можна прочитати вже зараз; самі структури пояснено в частині про алгоритми.

---

**Проблема.** Диспетчерській потрібні п'ять структур даних: черга, купа, стек, префіксне дерево, LRU-кеш. Якщо код, що приймає замовлення, працюватиме з ними напряму, він знатиме всі п'ять API і всі правила пріоритету.

**Рішення.** Один клас-**фасад** приховує структури і дає три-чотири зрозумілі дії: `receive`, `assign`, `undo`, `suggest`.

```mermaid
classDiagram
    direction TB
    class Dispatcher {
        <<facade>>
        -_regular: Queue
        -_urgent: MinHeap
        -_returned: Stack
        -_history: Stack
        -_addresses: Trie
        -_prices: LRUCache
        -_assigned: dict
        +receive(order, urgent) None
        +next_order() Order
        +assign(courier) Order
        +undo() tuple
        +suggest(prefix) list
        +route_price(a, b) int
    }
    class Queue {
        +enqueue(x)
        +dequeue() x
    }
    class MinHeap {
        +push(x)
        +pop() x
    }
    class Stack {
        +push(x)
        +pop() x
    }
    class Trie {
        +add(word)
        +starts_with(prefix) list
    }
    class LRUCache {
        +get(key)
        +put(key, value)
    }
    class EmptyError {
        <<exception>>
    }
    LookupError <|-- EmptyError
    Dispatcher *-- Queue : звичайні, FIFO
    Dispatcher *-- MinHeap : термінові, за дедлайном
    Dispatcher *-- "2" Stack : повернуті + історія для undo
    Dispatcher *-- Trie : автодоповнення адрес
    Dispatcher *-- LRUCache : ціни маршрутів
    Dispatcher ..> EmptyError : кидає
```

Порядок видачі: **повернуте → термінове → найстаріше звичайне**. Спрощена версія на `deque` і `heapq`:

```python
d = Dispatcher()
d.receive("#1"); d.receive("#2"); d.receive("#3", deadline="12:00")
print(d.assign("Оля"), d.assign("Петро"), d.undo(), d.assign("Іра"), d.assign("Оля"))
```

```text
#3 #1 ('Петро', '#1') #1 #2
```

`#3` терміновий — іде першим. `undo` повертає `#1` у стек повернутих, тому наступна видача — знову `#1`, і лише потім `#2`.

**Де ще зустрінеш:** сервісний шар у вебзастосунку — фасад над репозиторіями, кешем і сторонніми API. `requests.get(...)` — фасад над сокетами, TLS і HTTP.

---

← [Патерн: впровадження залежності і тестовий двійник — `SmsGateway`](pattern_01_dependency_injection.md) · [зміст](index.md) · [Патерн: контекстний менеджер — `ListTransaction` і `DataLoader`](../../04_program/context_manager_pattern.md) →
