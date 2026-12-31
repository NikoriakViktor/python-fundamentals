---
title: "Бінарний пошук і хеш-таблиця на схемах: кроки й колізії"
description: "Бінарний пошук щоразу відкидає половину відсортованих даних. Хеш-таблиця рахує хеш ключа і йде одразу до комірки, а коли та зайнята іншим ключем, розв'язує колізію."
---

# Бінарний пошук і хеш-таблиця на схемах: кроки й колізії

**Коротко.** Бінарний пошук щоразу відкидає половину відсортованих даних. Хеш-таблиця рахує хеш ключа і йде одразу до комірки, а коли та зайнята іншим ключем, розв'язує колізію.

Схеми до розділів [«Лінійний і бінарний пошук у Python, два вказівники»](../03_search_dispatcher.ipynb), [«Хеш-структури»](../04_hashing_dispatcher.ipynb) і [«Алгоритми пошуку в Python: бінарний пошук, хеш-таблиця»](../08_search_hashing.ipynb). Тут видно три способи, якими Анна шукала поїздку в журналі: перебір, ділення навпіл і хеш, що одразу обчислює місце ключа.

## Два досліди перед схемами

### Два пакети на межі зміни

Анна розділила журнал о 19:00. Кур’єр приніс п’ять пакетів, а у двох звітах разом вийшло сім.

— **Як я могла порахувати зайві два, якщо не додала до журналу жодного рядка?**

Хвилини від півночі — `[1139, 1140, 1140, 1141, 1200]`. Побудуй звіти за проміжки від 18:00 до 19:00 та від 19:00 до 21:00. На папері обведи кожен запис тільки раз.

<details markdown="1">
<summary>Максим дає одну лінійку на два звіти</summary>

— Поклади її перед першим чеком о сьомій. Де закінчиться перша зміна і звідки почнеться друга?

— В обох звітах мені потрібна одна й та сама межа. Чеки підуть праворуч, обидва до другої зміни.

— Такий проміжок називають **напіввідкритим**. Він включає початок і виключає кінець.

</details>

**Перевір себе.** Перенеси межу на 19:01. Якими стануть два лічильники?

<details markdown="1">
<summary>Звірити розв’язок</summary>

```python
from bisect import bisect_left

minutes = [1139, 1140, 1140, 1141, 1200]
def counts(boundary):
    left, split, right = [bisect_left(minutes, x) for x in (1080, boundary, 1260)]
    return split - left, right - split

assert counts(1140) == (1, 4)
assert counts(1141) == (3, 2)
print(counts(1140), counts(1141))
```

</details>

### Порожній журнал без жодної вільної від позначок комірки

У п’яти комірках лежать лише перевернуті картки. Ключ 9 починає пошук із комірки 4.

— Я бачу, що записів нуль. **А як пошук дізнається, що ключа немає, якщо жодна картка не дозволяє зупинитись?**

<details markdown="1">
<summary>Максим просить підписати кожну відвідану комірку</summary>

— Яку цифру доведеться написати вдруге?

— Четвірку. Після 4, 0, 1, 2, 3 я вже перевірила все.

— Це **повний цикл зондування**. У нашій моделі з кроком один він триває щонайбільше стільки перевірок, скільки є комірок.

</details>

**Перевір себе.** У комірці 1 з’явився запис із ключем 9. Передбач, після скількох перевірок його знайдеш.

<details markdown="1">
<summary>Звірити розв’язок</summary>

```python
deleted = object()
slots = [deleted] * 5

def trace(key):
    visited = []
    for step in range(len(slots)):
        pos = (key + step) % len(slots)
        visited.append(pos)
        if slots[pos] is None:
            break
        if slots[pos] is not deleted and slots[pos] == key:
            return True, visited
    return False, visited

assert trace(9) == (False, [4, 0, 1, 2, 3])
slots[1] = 9
assert trace(9) == (True, [4, 0, 1])
print(trace(9))
```

</details>


## Чи можна вже зупинитися?

На першій прогулянці після зміни Анна пояснювала Максиму, як знайшла шарф. Біля зупинки він попросив її відтворити один крок пошуку.

— У журналі шість імен. Я прочитав п’ять. Можна йти?

— Я сама мало не пішла. Мені бракувало однієї картки. А в розкладі я пропустила одразу пів списку. **Що я знала в другому випадку?**

[Пройди п’ять ситуацій диспетчерської](../../interactive/flow_06_dispatch_lookup.html). Спершу виріши, що дозволено відкинути. Потім звір рішення.

<details markdown="1">
<summary>Максим показує на табло з часом відправлення</summary>

Якщо табло впорядковане за часом, а посередині 15:30, чи може раніше в списку бути 18:40? Спробуй відповісти на таке саме питання про імена пасажирів.

</details>

— У розкладі одна картка розповідає мені й про сусідні. В іменах жодного такого порядку немає.

— Так ти обираєш між лінійним та бінарним пошуком.

Анна перевірила свою думку ще на трьох задачах.

| Задача | Що можна відкинути | Що треба зберегти |
|---|---|---|
| Ваучер на 500 грн | 410, бо навіть 120 + 410 завелика сума | 120, бо може підійти до 380 |
| Три години з `[9, 1, 8, 7]` | При зсуві відняти 9 | Спільні 1 і 8, потім додати 7 |
| Пошук №1136 у восьми кошиках | Решту сім кошиків | Повні номери 1120 і 1128 для перевірки в кошику 0 |

**Перевір себе.** Якщо часи перемішати, чи залишиться правильним пошук за номером у словнику? Вважай, що значеннями є самі поїздки. А що доведеться оновити, якщо словник зберігає позиції рядків?

---

## 1. Дві Фундаментальні Стратегії Пошуку

```mermaid
flowchart TD

    INPUT["Ключ пошуку"]

    subgraph NAV["Стратегія A: навігація по даних"]
        direction LR
        L1["Лінійний<br>O(n)"]
        L2["Бінарний<br>O(log n)"]
        L1 -->|"Покращення: сортуємо"| L2
    end

    subgraph TELE["Стратегія B: хешування"]
        H1["Хешування<br>O(1)"]
    end

    RESULT["Результат ✓"]

    INPUT --> NAV
    INPUT --> TELE

    NAV -->|"Порівняння елементів"| RESULT
    TELE -->|"Обчислюємо адресу"| RESULT

    %% ---- STYLE SYSTEM ----
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    class INPUT,RESULT step;
    class NAV,L1,L2 decision;
    class TELE,H1 success;
```

**Де використовується:**

- Лінійний: невідсортовані списки, малі об'єми
- Бінарний: відсортовані колекції, `bisect` модуль
- Хешування: `dict`, `set` — будь-який ключ → миттєво

---

## 2. Лінійний Пошук: Алгоритм O(n)

```mermaid
flowchart LR
    subgraph ARRAY["Масив: [10, 42, 7, 99, 55]<br>ціль = 99"]
        E0["10"] --> E1["42"] --> E2["7"] --> E3["99 ✓"] --> E4["55"]
    end

    subgraph STEPS["Кроки пошуку"]
        S1["10 == 99? → ні"]
        S2["42 == 99? → ні"]
        S3["7 == 99? → ні"]
        S4["99 == 99? → так → індекс = 3"]
        S1 --> S2 --> S3 --> S4
    end

    %% ---- STYLE SYSTEM ----
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    class E0,E1,E2,E4,S1,S2,S3 step;
    class E3,S4 success;
    class STEPS warning;
```

**Складність:** O(n) — у найгіршому випадку перевіряємо всі елементи

---

## 3. Бінарний Пошук: «Поділяй і Володарюй» O(log n)

```mermaid
flowchart TD
    START["Відсортований масив [2, 5, 8, 12, 16, 23, 38, 42, 56, 72, 91]<br> target = 23<br> low=0, high=10"]

    S1["mid=5 → 23<br>23 == 23 → FOUND ✓"]

    START --> S1

    %% ---- STYLE SYSTEM ----
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    class START step;
    class S1 success;
```

```mermaid
flowchart TD
    START2["target = 16<br>[2,5,8,12,16,23,38,42,56,72,91]<br>low=0, high=10"]

    ST1["mid=5 → 23<br>16 < 23 → high=4"]
    ST2["mid=2 → 8<br>16 > 8 → low=3"]
    ST3["mid=3 → 12<br>16 > 12 → low=4"]
    ST4["mid=4 → 16<br>FOUND ✓"]

    START2 --> ST1 --> ST2 --> ST3 --> ST4

    %% ---- STYLE SYSTEM ----
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    class START2,ST1,ST2,ST3 step;
    class ST4 success;
```
```mermaid
flowchart TD
    START["Start<br>low=0, high=n-1"]

    CHECK{"low ≤ high?"}
    MID["mid = (low+high)//2"]

    COMPARE{"target ? arr[mid]"}

    LEFT["target < arr[mid]<br>high = mid - 1"]
    RIGHT["target > arr[mid]<br>low = mid + 1"]

    FOUND["FOUND ✓"]
    NOTFOUND["NOT FOUND"]

    START --> CHECK
    CHECK -->|yes| MID --> COMPARE
    CHECK -->|no| NOTFOUND

    COMPARE -->|==| FOUND
    COMPARE -->|<| LEFT --> CHECK
    COMPARE -->|>| RIGHT --> CHECK

    %% STYLE
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    class START,MID,LEFT,RIGHT step;
    class CHECK,COMPARE decision;
    class FOUND success;
    class NOTFOUND error;
```


**Математика O(log n):**
```
n = 1 024 → максимум 11 кроків  (log₂(1024) + 1 = 11)
n = 1 000 000 → максимум 20 кроків
n = 1 000 000 000 → максимум 30 кроків
```

---

## 4. Архітектура Хеш-Таблиці

```mermaid
graph LR
    subgraph KEYS["Ключі"]
        K1["'apple'"]
        K2["'banana'"]
        K3["'grape'"]
    end

    subgraph HASH["Хеш-функція hash()"]
        HF["hash(key) % capacity<br>→ bucket index"]
    end

    subgraph TABLE["Розріджений масив buckets"]
        B0["[0] None"]
        B1["[1] None"]
        B2["[2] ('apple', 5)"]
        B3["[3] ('banana', 3)"]
        B4["[4] None"]
        B5["[5] None"]
        B6["[6] ('grape', 12)"]
        B7["[7] None"]
    end

    K1 --> HASH --> B2
    K2 --> HASH --> B3
    K3 --> HASH --> B6

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    class KEYS,TABLE step;
    class HASH,HF warning;
    class B0,B1,B4,B5,B7 step;
    class B2,B3,B6 success;
    class K1,K2,K3 step
```

**Чому O(1)?** Ми **обчислюємо** індекс, а не **шукаємо** — один стрибок в пам'яті.

---

## 5. Внутрішній Процес Пошуку у Python `dict` (5 кроків)

```mermaid
flowchart TD
    START["my_dict[key]"]
    
    S1["Крок 1: hash_val = hash(key)"]
    S2["Крок 2: idx = hash_val & mask"]
    S3{"Крок 3: bucket[idx]?"}
    
    EMPTY["None (порожньо)"]
    MATCH["Key збігається"]
    COLLISION["Інший key (колізія)"]
    
    KEYERROR["KeyError або вставка"]
    RETURN["return value ✓"]
    
    S4["Probing:<br>new_idx = (5*idx + perturb + 1) % size"]

    START --> S1 --> S2 --> S3
    S3 --> EMPTY --> KEYERROR
    S3 --> MATCH --> RETURN
    S3 --> COLLISION --> S4
    S4 -->|"repeat"| S3

    %% ---- DESIGN SYSTEM ----
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    class START,S1,S2 step;
    class S3 decision;
    class RETURN success;
    class KEYERROR error;
    class S4 warning;
```

---

## 6. Колізії: Chaining vs Open Addressing

```mermaid
flowchart TD

    COLLISION["Колізія<br>hash('Alice') % 4 = 0<br>hash('Bob') % 4 = 0"]

    subgraph CHAIN["Метод ланцюжків (Chaining)<br>Java, C++"]
        CB0["bucket[0]: Alice → Bob → None"]
        CB2["bucket[2]: None"]
        CB4["bucket[3]: Carol → None"]
    end

    subgraph OPEN["Відкрита адресація<br>Python dict ✓"]
        OB0["bucket[0]: Alice"]
        OB1["bucket[1]: Bob (зсув через колізію)"]
        OB2["bucket[2]: None"]
        OB3["bucket[3]: Carol"]
    end

    COLLISION --> CHAIN
    COLLISION --> OPEN

    %% ---- STYLE SYSTEM ----
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    class COLLISION warning;
    class CHAIN,OPEN decision;
    class CB0,CB2,CB4,OB0,OB2,OB3 step;
    class OB1 warning;
```

**Чому Python вибрав Open Addressing?**

- Немає накладних витрат на вказівники зв'язного списку
- Всі дані в одному суцільному масиві → CPU cache locality
- Псевдовипадкове зондування рівномірно розподіляє елементи

---

## 7. Hashable: Контракт `__hash__` + `__eq__`

```mermaid
graph TB
    subgraph CONTRACT["Контракт Hashable об'єкта"]
        R1["1. __hash__() → int<br>Значення НІКОЛИ не змінюється"]
        R2["2. __eq__() → bool<br>Коректне порівняння"]
        R3["3. Золоте правило:<br>якщо a == b → hash(a) == hash(b) ОБОВ'ЯЗКОВО"]
    end

    subgraph LOOKUP["Двоетапний пошук у dict"]
        L1["Крок 1: hash(key) → знаходимо bucket (O(1))"]
        L2["Крок 2: key == found_key (через __eq__) → вирішуємо колізії"]
        L1 --> L2
    end

    subgraph IMMUTABLE["Чому незмінність критична: якби список був hashable"]
        M1["my_list = [1, 2]<br>d[my_list] = 'val'  → bucket #42"]
        M2["my_list.append(3)  → hash змінився!"]
        M3["d[my_list]  → шукає в bucket #99<br>'val' назавжди загублено в bucket #42 ❌"]
        M1 --> M2 --> M3
    end

    CONTRACT --> LOOKUP
    CONTRACT --> IMMUTABLE

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class M3 warning
```

---

## 8. Компроміс: Пам'ять проти Швидкості

```mermaid
graph LR
    subgraph LIST["list (масив вказівників)"]
        LA["n=1000<br>~8 KB"]
        LB["Пошук: O(n)"]
        LC["Вставка O(1) в кінець"]
    end

    subgraph DICT["dict (хеш-таблиця)"]
        DA["n=1000<br>~36 KB (≈4.5x більше)"]
        DB["Пошук: O(1)"]
        DC["≥1/3 bucket порожні ЗАВЖДИ"]
    end

    TRADEOFF["⚖️ Компроміс:<br>Пам'ять ↑↑ → Час ↓↓"]

    LIST --- TRADEOFF
    DICT --- TRADEOFF

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    class LIST decision;
    class DICT success;
    class DA,DB,DC,LA,LB,LC step
```

**Rehashing (перебудова таблиці):**
```mermaid
flowchart LR
    A["load_factor > 0.67"] --> B["Виділяємо новий масив<br>(capacity × 2)"]
    B --> C["Перехешовуємо ВСІ елементи<br>(нові індекси через новий size)"]
    C --> D["Ітератори по старому масиву<br>стають НЕВАЛІДНИМИ → RuntimeError"]

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class D warning
```

---

## 9. Алгоритм Вибору Стратегії Пошуку

```mermaid
flowchart TD

    Q1{"Дані відсортовані?"}

    Q2{"Потрібна швидкість O(1)?"}
    Q3{"Часті повторні пошуки?"}
    Q4{"Ключі хешовані?"}

    R1["Лінійний пошук<br>list / in<br>O(n)"]
    R2["Бінарний пошук<br>bisect<br>O(log n)"]
    R3["dict / set<br>O(1) середнє"]

    Q1 -->|ні| Q2
    Q1 -->|так| Q3

    Q2 -->|ні| R1
    Q2 -->|так| Q4

    Q3 -->|ні| R1
    Q3 -->|так| R2

    Q4 -->|так| R3
    Q4 -->|ні| R2

    %% ---- STYLE SYSTEM ----
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    class Q1,Q2,Q3,Q4 decision;
    class R1 warning;
    class R2 step;
    class R3 success;
```

---

## 10. Порівняльна Складність: Повна Картина

```mermaid
graph TD
    subgraph COMPLEXITY["Складність операцій"]
        direction TB

        subgraph LINEAR["🟠 Лінійний пошук (list)"]
            LS1["Пошук: O(n)"]
            LS2["Пошук 1M елем: 1 000 000 кроків"]
        end

        subgraph BINARY["🟡 Бінарний пошук (bisect)"]
            BS1["Пошук: O(log n)"]
            BS2["Пошук 1M елем: ~20 кроків"]
            BS3["⚠️ Вимога: дані ВІДСОРТОВАНІ"]
        end

        subgraph HASH["🟢 Хешування (dict/set)"]
            HS1["Пошук: O(1) середнє"]
            HS2["Пошук 1M елем: ~1 крок"]
            HS3["⚠️ Ціна: пам'ять (sparse array)"]
            HS4["⚠️ Гірший випадок: O(n) (масові колізії)"]
        end
    end
```

---

## 11. Python `dict`: Порядок Вставки (CPython 3.7+)

```mermaid
graph LR

    subgraph OLD["До Python 3.6"]
        O1["Вставили:<br>'banana', 'apple', 'cherry'"]
        O2["Ітерація:<br>'apple', 'cherry', 'banana'<br>(хаотичний порядок)"]
        O1 --> O2
    end

    subgraph NEW["Python 3.7+"]
        N1["Вставили:<br>'banana', 'apple', 'cherry'"]
        N2["Ітерація:<br>'banana', 'apple', 'cherry'<br>(порядок збережено ✓)"]
        N1 --> N2
    end

    subgraph HOW["Як це працює (Compact Dict)"]
        H1["Index array:<br>[None, 2, 0, 1, ...]"]
        H2["Data array:<br>[('banana',3), ('apple',5), ('cherry',8)]"]
        H1 ---|"hash(key) → bucket → index → data"| H2
    end

    OLD --> HOW
    NEW --> HOW

    %% --- DESIGN SYSTEM ---
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    class OLD error;
    class NEW success;
    class HOW step;
    class H1,H2,N1,N2,O1,O2 step
```

---

## 12. Реальні Застосування

```mermaid
graph TD
    ROOT["Пошук та Хешування<br>у реальному світі"]

    ROOT --> BINARY["Бінарний пошук"]
    ROOT --> HASH["Хеш-таблиці"]
    ROOT --> LINEAR["Лінійний пошук"]
    ROOT --> COMBO["Комбінації"]

    BINARY --> B1["bisect"]
    BINARY --> B2["Відсортовані БД"]
    BINARY --> B3["git bisect"]
    BINARY --> B4["BST"]

    HASH --> H1["dict / set"]
    HASH --> H2["Кеш"]
    HASH --> H3["Індекс пошуку"]
    HASH --> H4["LRU"]
    HASH --> H5["DNS"]
    HASH --> H6["NLP частоти"]

    LINEAR --> L1["grep"]
    LINEAR --> L2["filter / find"]
    LINEAR --> L3["substring"]
    LINEAR --> L4["small data"]

    COMBO --> C1["hash + binary"]
    COMBO --> C2["LRU = dict + list"]
    COMBO --> C3["autocomplete"]
      
```

