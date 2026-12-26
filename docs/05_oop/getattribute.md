---
title: "Як Python шукає атрибут: __getattribute__ і __getattr__"
description: "Для obj.attr Python перевіряє по черзі: data-дескриптор у класі, словник obj.__dict__, звичайний атрибут або метод класу за MRO."
---

# Як Python шукає атрибут: `__getattribute__` і `__getattr__`

**Коротко.** Для `obj.attr` Python перевіряє по черзі: data-дескриптор у класі, словник `obj.__dict__`, звичайний атрибут або метод класу за MRO. Якщо нічого не знайшлося, він викликає `__getattr__`, а без нього дає `AttributeError`.

Анна вже бачила три різні відповіді на питання «звідки береться `obj.attr`»: зі словника екземпляра `__dict__` (розділ [Класи](01_classes.ipynb)), з `@property` (розділ [`@property` й область видимості](05a_property_scope.ipynb)) і з дескриптора `Positive` (розділ [Дескриптори](07a_descriptors.ipynb)). Вона плутається, що з них перемагає, і Максим малює їй один алгоритм для всіх випадків. Два слова, без яких його не прочитати: **дескриптор** — об'єкт, що лежить у класі й має методи `__get__` / `__set__` (так влаштовані `property` і звичайні методи); **`__getattribute__`** — спеціальний метод, який Python викликає при кожному `obj.attr` і який іде цим алгоритмом.

> 🧭 **Інтерактивна схема:** [Що робить Python при obj.attr](https://nikoriak.dev/python-fundamentals/interactive/flow_05_oop_attribute_lookup.html) — увесь алгоритм з цієї сторінки як клікабельні блоки ①–⑤ і чотири сценарії на класах книги: `order.bill`, затінення `FEES`, `pickup.describe()` за MRO і `day.per_km = -5` з дескриптором `Positive`.

## 🔍 Загальна ідея

```text
obj.attr → Python запускає алгоритм пошуку
```

---

## 🔁 Повний алгоритм

```mermaid
flowchart TD
    A["obj.attr"] --> B{"data-дескриптор<br>у класі?"}
    B -- так --> B1["виклик __get__"]
    B -- ні --> C{"attr є в<br>instance.__dict__?"}
    C -- так --> C1["повернути значення"]
    C -- ні --> D{"non-data<br>дескриптор?"}
    D -- так --> D1["виклик __get__"]
    D -- ні --> E{"attr є в класі<br>чи в MRO?"}
    E -- так --> E1["повернути значення"]
    E -- ні --> F["AttributeError,<br>потім __getattr__"]
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class A step;
    class B,C,D,E decision;
    class B1,C1,D1,E1 success;
    class F error;
```

---

## 🥇 1. Data-дескриптор (найвищий пріоритет)

👉 Атрибут у класі має:

* `__get__`
* і **`__set__` або `__delete__`**

---

### 💡 Приклад

```python
class A:
    @property
    def x(self):
        return 100

a = A()
a.x
```

---

### ⚠️ Навіть якщо:

```python
a.__dict__['x'] = 999
```

```python
print(a.x)  # → 100
```

---

### 🧠 Інсайт

```text
Data descriptor = повний контроль над атрибутом
```

---

### 🔁 Візуалізація

---

```mermaid
flowchart LR
    A["obj.attr"] --> B["data-дескриптор"]
    B --> C["виклик __get__"]
    C --> D["результат"]
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class A,C step;
    class B warning;
    class D success;
```

---

## 🥈 2. `instance.__dict__`

👉 Якщо data-дескриптора не знайдено:

```python
a.__dict__['x']
```

---

### 💡 Приклад

```python
class A:
    pass

a = A()
a.x = 10

print(a.x)  # → 10
```

---

### 🧠 Інсайт

```text
instance.__dict__ = реальний стан об’єкта
```

---

### 🔁 Візуалізація

```mermaid
flowchart LR
    A["obj.attr"] --> B["instance.__dict__"]
    B --> C["повернути значення"]
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class A step;
    class B warning;
    class C success;
```

---

## 🥉 3. Non-data дескриптор

👉 Має тільки `__get__`, без `__set__`

---

### 💡 Приклад

```python
class A:
    def method(self):
        return 42

a = A()
```

---

```python
print(a.method)  # bound method
```

---

### ⚠️ Можна перезаписати

```python
a.method = 100
print(a.method)  # → 100
```

---

### 🧠 Інсайт

```text
Non-data дескриптор можна перекрити значенням в instance.__dict__
```

---

### 🔁 Візуалізація

```mermaid
flowchart LR
    A["obj.attr"] --> B["non-data дескриптор"]
    B --> C["виклик __get__"]
    C --> D["результат"]
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class A,C step;
    class B warning;
    class D success;
```

---


## 🏁 4. Клас і MRO

👉 Якщо нічого не знайдено раніше:

```python
class A:
    x = 50

a = A()
print(a.x)
```

---

### 🧠 Інсайт

```text
class.__dict__ = запасний рівень (fallback)
```

---

### 🔁 Візуалізація

```mermaid
flowchart LR
    A["obj.attr"] --> B["клас і MRO"]
    B --> C["повернути значення"]
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class A step;
    class B warning;
    class C success;
```

---

## 💀 5. `__getattr__` (останній шанс)

```python
class A:
    def __getattr__(self, name):
        return "not found"
```

---

### 🔁 Візуалізація

```mermaid
flowchart LR
    A["AttributeError"] --> B["__getattr__"]
    B --> C["запасне значення"]
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class A error;
    class B warning;
    class C success;
```

---

## 🔥 Повна ієрархія (компактно)

```mermaid
flowchart TD
    A["obj.attr"]

    A --> B1["1. data-дескриптор"]
    B1 -->|так| R1["__get__ → результат"]

    B1 -->|ні| B2["2. instance.__dict__"]
    B2 -->|так| R2["результат"]

    B2 -->|ні| B3["3. non-data дескриптор"]
    B3 -->|так| R3["__get__ → результат"]

    B3 -->|ні| B4["4. клас і MRO"]
    B4 -->|так| R4["результат"]

    B4 -->|ні| B5["5. __getattr__"]
    B5 --> R5["результат<br>або AttributeError"]
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class A step;
    class B1,B2,B3,B4,B5 decision;
    class R1,R2,R3,R4 success;
    class R5 warning;
```

---

## 🧠 Мнемоніка

```text
CONTROL → INSTANCE → FLEX → DEFAULT → FALLBACK
контроль → екземпляр → гнучкість → значення класу → запасний варіант
```

---

## 💣 Ключовий експеримент

```python
class A:
    @property
    def x(self):
        return 1

    def y(self):
        return 2

a = A()

a.__dict__['x'] = 999
a.__dict__['y'] = 999

print(a.x)  # → 1
print(a.y)  # → 999
```

---

## 🧠 Архітектурна модель

```mermaid
flowchart TD
    A["доступ obj.attr"]

    A --> B["шар логіки"]
    B -->|data-дескриптор| C["перевірка й контроль"]

    A --> D["шар стану"]
    D -->|instance.__dict__| E["збережені дані"]

    A --> F["шар поведінки"]
    F -->|non-data дескриптор| G["методи"]

    A --> H["значення за замовчуванням"]
    H -->|class.__dict__| I["атрибути класу"]

    A --> J["запасний шлях"]
    J -->|__getattr__| K["динамічна обробка"]
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class A step;
    class B,D,F,H,J decision;
    class C warning;
    class E,G,I success;
    class K step;
```

---

```text
Python спочатку шукає логіку (дескриптор), потім стан (екземпляр), потім поведінку і лише в кінці значення за замовчуванням
```

## Далі

Алгоритм пошуку зібрано в одну схему. Наступна сторінка меню — [Класи як архітектурні патерни](patterns/index.md): з якого розділу прийшов кожен клас Анни і як називається його роль.
