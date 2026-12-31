---
title: "Стек, черга й дек на схемах: LIFO, FIFO, стек викликів"
description: "Стек обслуговує останнього, хто прийшов (LIFO), черга першого (FIFO), а дек працює з обох кінців. Для черги в Python бери deque.popleft(), а не list.pop(0)."
---

# Стек, черга й дек на схемах: LIFO, FIFO, стек викликів

### Третій дзвінок

— На планшеті два рядки. Поставлю `maxlen=2`, — вирішила Анна.

Надійшли виклики 41, 42 і 43. На екрані 42 і 43. Жодна машина ще не виїхала.

— **Я сховала 41 чи видалила його? Як довідатися, якщо екран в обох випадках виглядає однаково?**

<details markdown="1">
<summary>Максим пропонує одну перевірку</summary>

— Уяви, що звільнилася машина. Який номер поверне `popleft()`?

— 42. Отже, я вже втратила 41! Треба зберегти всі заявки й окремо вибрати два рядки для екрана.

— У **двобічній черзі обмеженої довжини** додавання справа до заповненої черги витісняє запис зліва.

</details>

**Твоя зміна.** Надійшли 51, 52 і 53. Покажи два найновіші дзвінки, а машину віддай тому, хто чекає найдовше. Перед запуском запиши всі три номери в порядку їх появи у виводі.

<details markdown="1">
<summary>Звірити код</summary>

```python
from collections import deque

waiting = deque()
screen = deque(maxlen=2)
for call in (51, 52, 53):
    waiting.append(call)
    screen.append(call)
first = waiting.popleft()
print(list(screen), first)
assert list(screen) == [52, 53] and first == 51
assert list(waiting) == [52, 53]
```

</details>

**Коротко.** Стек обслуговує останнього, хто прийшов (LIFO), черга першого (FIFO), а дек працює з обох кінців. Для черги в Python бери `deque.popleft()`, а не `list.pop(0)`.

Схеми до розділу [«Стек, черга й дек»](../07_stack_queue_deque.ipynb). Анна повертається до них, коли вирішує, кого з тих, що чекають, обслужити першим: останнього (стек), першого (черга) чи брати з обох кінців (дек).


Mermaid-схеми для візуалізації потоку даних у стеках, чергах та двосторонніх чергах.

---

## 1. Stack (LIFO) — Потік «Переривання»

```mermaid
flowchart TB
    subgraph stack["🗂 Stack (LIFO — Last-In, First-Out)"]
        direction TB
        T3["[TOP] Task C: ТЕРМІНОВО 🔴"]
        T2["      Task B: виправити баг"]
        T1["[BOT] Task A: написати тести"]
    end

    PUSH["append(item)"] -->|"O(1) — додаємо зверху"| T3
    T3 -->|"O(1) — знімаємо зверху"| POP["pop() → Task C"]

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class T3 warning
    class T2,T1 step
    class PUSH decision
    class POP success
```

---

## 2. Queue (FIFO) — Потік «Справедливість»

```mermaid
flowchart LR
    IN["append(item)<br>O(1)"]

    subgraph queue["🚶 Queue (FIFO — First-In, First-Out)"]
        direction LR
        R1["Request-001<br>(найстаріший)"]
        R2["Request-002"]
        R3["Request-003"]
        R4["Request-004<br>(найновіший)"]
        R1 --- R2 --- R3 --- R4
    end

    OUT["popleft()<br>O(1) → Request-001"]

    IN -->|"ENQUEUE<br>(в кінець)"| R4
    R1 -->|"DEQUEUE<br>(з початку)"| OUT

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class R1 warning
    class R4 step
    class IN decision
    class OUT success
```

---

## 3. Деградація list при використанні як черга

```mermaid
flowchart LR
    subgraph before["Список до pop(0): 1M елементів"]
        direction LR
        E0["[0]<br>First"]:::warning
        E1["[1]"]
        E2["[2]"]
        EN["...<br>[999999]"]
        E0 --- E1 --- E2 --- EN
    end

    subgraph after["Після pop(0): потрібно зсунути 999999 елементів!"]
        direction LR
        A0["[0]<br>← shift"]
        A1["[1]<br>← shift"]
        AN["...<br>← shift"]
        A0 --- A1 --- AN
    end

    before -->|"❌ O(n) зсув усіх елементів"| after

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class before,after error
    class A0,A1,AN,E1,E2,EN step
```

### Рішення: `deque.popleft()` — O(1)

```mermaid
flowchart LR
    subgraph deque_mem["deque: doubly-linked list"]
        direction LR
        HEAD["HEAD<br>вказівник"]
        N1["Node<br>First<br>⟷"]:::warning
        N2["Node<br>..."]
        N3["Node<br>Last"]
        TAIL["TAIL<br>вказівник"]
        HEAD -->|ptr| N1
        N1 -->|next| N2
        N2 -->|next| N3
        N3 -->|ptr| TAIL
    end

    OUT["popleft()<br>→ First"]

    N1 -->|"✅ лише переключити HEAD ptr<br>O(1)"| OUT

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class OUT success
```

---

## 4. Deque — Двосторонній Потік

```mermaid
flowchart LR
    AL["appendleft(x)<br>O(1)"] -->|"← лівий кінець"| LEFT

    subgraph deque["🃏 deque (Double-Ended Queue)"]
        direction LR
        LEFT["[LEFT]<br>elem_1"]
        E2["elem_2"]
        E3["elem_3"]
        RIGHT["[RIGHT]<br>elem_N"]
        LEFT --- E2 --- E3 --- RIGHT
    end

    RIGHT -->|"правий кінець →"| AR["append(x)<br>O(1)"]
    LEFT  -->|"← лівий кінець"| PL["popleft()<br>O(1)"]
    RIGHT -->|"правий кінець →"| PR["pop()<br>O(1)"]

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class LEFT,AL,PL decision
    class RIGHT,AR,PR warning
```

---

## 5. Circular Buffer (maxlen=5)

```mermaid
flowchart LR
    subgraph full["Буфер повний (maxlen=5)"]
        direction LR
        B1["log_1<br>(найстаріший)"]:::error
        B2["log_2"]
        B3["log_3"]
        B4["log_4"]
        B5["log_5<br>(найновіший)"]
        B1 --- B2 --- B3 --- B4 --- B5
    end

    NEW["append(log_6)"]

    subgraph after["Після append(log_6)"]
        direction LR
        C2["log_2"]
        C3["log_3"]
        C4["log_4"]
        C5["log_5"]
        C6["log_6<br>(новий)"]:::success
        C2 --- C3 --- C4 --- C5 --- C6
    end

    full -->|"log_1 автоматично<br>видаляється ✅ O(1)"| after
    NEW --> after

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
```

---

## 6. Call Stack — Рекурсія fact(3)

```mermaid
sequenceDiagram
    participant Main
    participant fact3 as fact(3)
    participant fact2 as fact(2)
    participant fact1 as fact(1)

    Main->>fact3: виклик fact(3)
    Note over fact3: PUSH frame: n=3
    fact3->>fact2: виклик fact(2)
    Note over fact2: PUSH frame: n=2
    fact2->>fact1: виклик fact(1)
    Note over fact1: PUSH frame: n=1 (BASE CASE)
    fact1-->>fact2: return 1
    Note over fact2: POP frame → n=2, result=2*1=2
    fact2-->>fact3: return 2
    Note over fact3: POP frame → n=3, result=3*2=6
    fact3-->>Main: return 6
```

---

## 7. DFS vs BFS — Порядок обходу

```mermaid
flowchart TD
    A(("A"))
    B(("B"))
    C(("C"))
    D(("D"))
    E(("E"))
    F(("F"))
    G(("G"))

    A --- B
    A --- C
    B --- D
    B --- E
    C --- F
    C --- G

    subgraph DFS_order["DFS (Stack/LIFO) — занурення"]
        direction LR
        D1(("1<br>A")):::warning --- D2(("2<br>B")):::warning --- D3(("3<br>D")):::warning --- D4(("4<br>E")):::warning --- D5(("5<br>C")):::warning --- D6(("6<br>F")):::warning --- D7(("7<br>G")):::warning
    end

    subgraph BFS_order["BFS (Queue/FIFO) — рівні"]
        direction LR
        B1(("1<br>A")):::decision --- B2(("2<br>B")):::decision --- B3(("3<br>C")):::decision --- B4(("4<br>D")):::decision --- B5(("5<br>E")):::decision --- B6(("6<br>F")):::decision --- B7(("7<br>G")):::decision
    end

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
```

---

## 8. Порівняльна таблиця: list vs deque vs queue.Queue

```mermaid
quadrantChart
    title Структури даних: Швидкість vs Безпека
    x-axis "Повільні кінцеві операції" --> "Швидкі кінцеві операції O(1)"
    y-axis "Однопотокова" --> "Багатопотокова (Thread-Safe)"
    quadrant-1 "черги у конкурентних системах"
    quadrant-2 "Безпечна але повільна"
    quadrant-3 "Повільна і небезпечна"
    quadrant-4 "Швидка, однопотокова"
    "list черга": [0.1, 0.15]
    deque: [0.85, 0.45]
    "queue.Queue": [0.65, 0.9]
    "list як стек": [0.9, 0.3]
```

---

## 9. Producer-Consumer з `queue.Queue`

```mermaid
sequenceDiagram
    participant P as Producer Thread
    participant Q as queue.Queue
    participant W1 as Worker-1 Thread
    participant W2 as Worker-2 Thread

    P->>Q: put("Task-01")
    P->>Q: put("Task-02")
    P->>Q: put("Task-03")

    Q-->>W1: get() → "Task-01" (блокує, якщо черга порожня)
    Q-->>W2: get() → "Task-02"

    Note over W1: Обробка Task-01
    Note over W2: Обробка Task-02

    W1->>Q: task_done()
    W2->>Q: task_done()

    Q-->>W1: get() → "Task-03"
    Note over W1: Обробка Task-03
    W1->>Q: task_done()
```

---

## 10. Архітектурне рішення: коли що використовувати

```mermaid
flowchart TD
    START([Вибір структури даних]) --> Q1{"Потрібен доступ за індексом data[i] часто?"}

    Q1 -->|Так| LIST["list: O(1) random access"]
    Q1 -->|Ні| Q2{"Операції тільки на одному кінці?"}

    Q2 -->|"Stack"| LIST_STACK["list як Stack: append/pop O(1)"]
    Q2 -->|"Deque"| Q3{"Фіксований розмір буфера?"}

    Q3 -->|Так| DEQUE_MAX["deque(maxlen=N): circular buffer"]
    Q3 -->|Ні| Q4{"Потрібна багатопоточність?"}

    Q4 -->|Ні| DEQUE["deque: append + popleft O(1)"]
    Q4 -->|Так| QUEUE_Q["queue.Queue: thread-safe"]

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class LIST,LIST_STACK,DEQUE,DEQUE_MAX,QUEUE_Q success
    class Q1,Q2,Q3,Q4 decision
```
