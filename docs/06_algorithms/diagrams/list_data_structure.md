---
title: "Зв'язний список на схемах: вставка, видалення, черга"
description: "У масиві елементи лежать поруч, у зв'язному списку кожен вузол вказує на наступний. Тому вставка поруч із відомим вузлом змінює лише посилання й коштує O(1)."
---

# Зв'язний список на схемах: вставка, видалення, черга

### Де поділася лікарня?

— Перепишу стрілку з кафе на пекарню. Готово, — Анна простягла Максиму маршрут.

Він провів пальцем від кафе до пекарні й зупинився.

— А далі?

— Лікарня… Я ще пам’ятаю адресу. **А звідки її візьме кур’єр, якщо я стерла єдину стрілку до неї?**

Спробуй додати пекарню, змінюючи по одній стрілці. З якої почнеш?

<details markdown="1">
<summary>Максим дає Анні ще одну картку</summary>

— Поки на картці кафе ще написано «лікарня», що можна переписати звідти на картку пекарні?

— Наступну зупинку! Спочатку пекарня вказуватиме на лікарню. Тепер можна скерувати кур’єра з кафе до пекарні.

— Це **вставка після відомого вузла**. Дві зміни посилань, незалежно від довжини маршруту.

</details>

**Твій маршрут.** Після пекарні додай аптеку. Перевір, що від кафе до лікарні тепер рівно три переходи.

<details markdown="1">
<summary>Звірити код</summary>

```python
head = ["cafe", ["hospital", None]]
head[1] = ["bakery", head[1]]
bakery = head[1]
bakery[1] = ["pharmacy", bakery[1]]
assert head[1][1][1] == ["hospital", None]
print(bakery[1][0], bakery[1][1][0])
```

</details>

**Коротко.** У масиві елементи лежать поруч, у зв'язному списку кожен вузол вказує на наступний. Тому вставка поруч із відомим вузлом змінює лише посилання й коштує `O(1)`.

Схеми до розділу [«Список як структура даних»](../05_list_data_structure.ipynb) і до [лабораторії з чергою диспетчера таксі](../06_list_data_structure_lab.ipynb). Анна дивиться сюди, коли треба згадати, чому `list.pop(0)` у черзі дзвінків зсуває всі елементи, а вузли зв'язного списку лише перемикають вказівники. Вказівник — це посилання на місце в пам'яті, де лежить наступний елемент.


---

## 1. Архітектура пам'яті: Масив проти Зв'язного Списку

```mermaid
graph TD
    subgraph ARRAY["Python list (Динамічний масив)"]
        direction LR
        B0["ptr[0]→42"] --- B1["ptr[1]→'hi'"] --- B2["ptr[2]→True"] --- B3["ptr[3]→[...]"]
    end

    subgraph LINKED["Зв'язний список (Вузли в RAM)"]
        direction LR
        N1["Node<br>data=10<br>next→"] --> N2["Node<br>data=20<br>next→"] --> N3["Node<br>data=30<br>next=None"]
    end

    ARRAY --- |"O(1) доступ<br>O(n) insert"| A_LABEL[" "]
    LINKED --- |"O(n) доступ<br>O(1) insert"| L_LABEL[" "]

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class ARRAY decision
    class LINKED warning
    class N1,N2,N3,B0,B1,B2,B3 step
```

**Де використовується:**

- Масив: читання даних, довільний доступ, ітерація, binary search
- Зв'язний список: часті вставки/видалення на початку, черги, undo-стеки

---

## 2. Алгоритм: Вставка у Зв'язний Список (O(1))

```mermaid
flowchart LR
    subgraph BEFORE["До вставки"]
        A1["Node A<br>next→"] --> B1["Node B<br>next=None"]
    end

    subgraph AFTER["Після вставки X між A і B"]
        A2["Node A<br>next→"] --> X2["Node X<br>next→"] --> B2["Node B<br>next=None"]
    end

    BEFORE -->|"1. new_node = Node(X)<br>2. new_node.next = B<br>3. A.next = new_node"| AFTER

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class X2 success
```

**Де використовується:**

- Планувальники задач (вставка з пріоритетом)
- Текстові редактори (вставка символів у середину)
- Операційні системи (управління процесами)

---

## 3. Алгоритм: Видалення з Зв'язного Списку (O(1) при наявності вказівника)

```mermaid
flowchart TD
    subgraph BEFORE["До видалення вузла B"]
        A1["Node A<br>next→"] --> B1["Node B ❌<br>next→"] --> C1["Node C<br>next=None"]
    end

    subgraph AFTER["Після видалення B"]
        A2["Node A<br>next→"] --> C2["Node C<br>next=None"]
        B2["Node B 🗑️<br>(ізольований → GC)"]
    end

    BEFORE -->|"A.next = C<br>(обхідний шлях)"| AFTER

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class B2 error
```

**Де використовується:**

- LRU-кеш (видалення найстарішого елемента)
- Doubly linked list (O(1) без пошуку попередника)
- Черга принтера (скасування завдання)

---

## 4. ADT: Контракт проти Реалізації

```mermaid
graph TB
    CLIENT["👤 Клієнтський код"]

    subgraph CONTRACT["🔒 Публічний інтерфейс (Контракт)"]
        I1["append(data)"]
        I2["remove(key)"]
        I3["__len__()"]
        I4["__iter__()"]
        I5["__contains__(item)"]
    end

    subgraph SECRET["🔐 Реалізація (Секрет)"]
        S1["_head: Node | None"]
        S2["_size: int"]
        S3["class _Node:<br>  data<br>  next"]
        S4["while current.next:<br>  current = current.next"]
    end

    CLIENT -->|"використовує"| CONTRACT
    CONTRACT -->|"делегує до"| SECRET
    CLIENT -.->|"❌ НЕ ЗНАЄ"| SECRET

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class CONTRACT success
    class SECRET error
    class S1,S2,S3,S4,I1,I2,I3,I4,I5 step
```

**Принцип:** Змінити реалізацію (масив → дерево → хеш) — клієнтський код не зламається.

---

## 5. Патерн Ітератор: Механізм `yield`

```mermaid
sequenceDiagram
    participant CLIENT as 👤 for x in my_list
    participant ITER as ⚙️ __iter__() генератор
    participant NODE as 🔗 _Node (прихований)

    CLIENT->>ITER: iter(my_list) → генераторний об'єкт
    loop Кожна ітерація
        CLIENT->>ITER: next()
        ITER->>NODE: current = current.next
        NODE-->>ITER: current.data
        ITER-->>CLIENT: yield current.data
    end
    ITER-->>CLIENT: StopIteration (current = None)
```

**Де використовується:**

- Обхід будь-якої кастомної структури даних
- Lazy evaluation (генерація елементів по одному)
- Патерн Observer, pipeline-обробка даних

---

## 6. Node-based Stack: Алгоритм Push/Pop (LIFO)

```mermaid
flowchart TD
    subgraph PUSH["push(X) — O(1)"]
        direction LR
        P1["1. new = Node(X)"]
        P2["2. new.next = top"]
        P3["3. top = new"]
        P1 --> P2 --> P3
    end

    subgraph STACK_STATE["Стан стека після push(A), push(B), push(C)"]
        direction TB
        TOP["⬆️ top"] --> NC["Node C<br>next→"] --> NB["Node B<br>next→"] --> NA["Node A<br>next=None"]
    end

    subgraph POP["pop() — O(1)"]
        direction LR
        Q1["1. data = top.data"]
        Q2["2. top = top.next"]
        Q3["3. return data"]
        Q1 --> Q2 --> Q3
    end

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class NC success
```

**Де використовується:** рекурсія, DFS, undo/redo, перевірка дужок, call stack

---

## 7. Node-based Queue: Алгоритм Enqueue/Dequeue (FIFO)

```mermaid
flowchart LR
    subgraph QUEUE_STATE["Стан черги: head → [A] → [B] → [C] ← tail"]
        H["🔼 head"] --> QA["Node A<br>next→"] --> QB["Node B<br>next→"] --> QC["Node C<br>next=None"]
        T["🔽 tail"] --> QC
    end

    subgraph ENQUEUE["enqueue(D) — O(1)"]
        E1["1. new = Node(D)"]
        E2["2. tail.next = new"]
        E3["3. tail = new"]
        E1 --> E2 --> E3
    end

    subgraph DEQUEUE["dequeue() — O(1)"]
        D1["1. data = head.data"]
        D2["2. head = head.next"]
        D3["3. return data"]
        D1 --> D2 --> D3
    end
```

**Де використовується:** HTTP request queue, BFS, принтер, планувальник ОС, Celery tasks

---

## 8. Doubly Linked List: Архітектура з Sentinel-вузлами

```mermaid
graph LR
    SH["🛡️ sentinel<br>_head<br>(dummy)"]
    N1["Node A<br>prev→SH<br>next→"]
    N2["Node B<br>prev→A<br>next→"]
    N3["Node C<br>prev→B<br>next→ST"]
    ST["🛡️ sentinel<br>_tail<br>(dummy)"]

    SH -->|next| N1
    N1 -->|next| N2
    N2 -->|next| N3
    N3 -->|next| ST

    ST -->|prev| N3
    N3 -->|prev| N2
    N2 -->|prev| N1
    N1 -->|prev| SH

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class SH,ST step
```

**Sentinel (dummy) усуває граничні випадки:**

- Порожній список: `SH.next = ST`, `ST.prev = SH`
- Вставка/видалення: завжди однаковий код, без `if head is None`

---

## 9. Складність Операцій: Повна Таблиця

```mermaid
graph TD
    subgraph COMPLEXITY["Порівняльна складність операцій"]
        direction TB

        subgraph ARRAY_COL["Python list (масив)"]
            A_READ["Читання list[i]: O(1) ✅"]
            A_APPEND["append(): O(1) амортизовано ✅"]
            A_INSERT0["insert(0, x): O(n) ❌"]
            A_DELETE0["pop(0): O(n) ❌"]
            A_SEARCH["in оператор: O(n)"]
        end

        subgraph LL_COL["Linked List (вузли)"]
            L_READ["Читання [i]: O(n) ❌"]
            L_PREPEND["prepend(): O(1) ✅"]
            L_INSERT["insert (з вказівником): O(1) ✅"]
            L_DELETE["delete (з вказівником): O(1) ✅"]
            L_SEARCH["search(): O(n)"]
        end

        subgraph DEQUE_COL["collections.deque"]
            D_LEFT["appendleft/popleft: O(1) ✅"]
            D_RIGHT["append/pop: O(1) ✅"]
            D_MIDDLE["deque[i] середина: O(n) ❌"]
        end
    end
```

---

## 10. Патерни ООП у Структурах Даних

```mermaid
graph TB
    subgraph ADAPTER["Патерн Адаптер (Stack)"]
        CLI1["Клієнт: push(x), pop()"] --> ADAPT["Stack обгортка"] --> LST["list._data.append/pop"]
        CLI1 -.->|"❌ заблоковано"| HIDDEN["insert(0,x), del[i]"]
    end

    subgraph VISITOR["Патерн Відвідувач (Tree)"]
        TREE["TreeNode<br>(лише дані + зв'язки)"] -->|"accept"| VIS["NodeVisitor<br>(бізнес-логіка)"]
        VIS --> SV["SizeVisitor"]
        VIS --> PV["PrintVisitor"]
        VIS --> XV["XMLVisitor"]
    end

    subgraph ITERATOR["Патерн Ітератор"]
        STRUCT["Структура даних<br>__iter__()"] -->|"yield data"| GEN["Генератор<br>(приховує Node)"] -->|"next()"| CL["for x in obj"]
    end

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class ADAPTER success
    class VISITOR decision
    class ITERATOR warning
    class CLI1,ADAPT,LST,HIDDEN,STRUCT,GEN,CL,TREE,VIS,SV,PV,XV step
```

---

## 11. Де Застосовуються Зв'язні Списки: Реальні Приклади

```mermaid
flowchart TD
    ROOT(("Linked List<br>у реальному світі"))

    subgraph OS["OS / Системи"]
        OS1["Управління процесами ОС"] ~~~ OS2["Файлова система FAT"] ~~~ OS3["Управління пам'яттю heap"]
    end
    subgraph STD["Python stdlib"]
        STD1["collections.deque"] ~~~ STD2["queue.Queue"] ~~~ STD3["asyncio event loop"]
    end
    subgraph ALG["Алгоритми"]
        ALG1["LRU Cache"] ~~~ ALG2["DFS via explicit stack"] ~~~ ALG3["BFS via queue"] ~~~ ALG4["Граф adjacency list"]
    end
    subgraph WEB["Веб / Бек"]
        WEB1["Черга HTTP-запитів"] ~~~ WEB2["Celery task queue"] ~~~ WEB3["Redis list"]
    end
    subgraph HW["Апаратне забезпечення"]
        HW1["Буфер клавіатури"] ~~~ HW2["DMA scatter-gather"] ~~~ HW3["Network packet queue"]
    end

    ROOT --> OS & STD & ALG & WEB & HW

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class ROOT decision
    class OS1,OS2,OS3,STD1,STD2,STD3,ALG1,ALG2,ALG3,ALG4,WEB1,WEB2,WEB3,HW1,HW2,HW3 step
```

---

## 12. Еволюція Структур: Від Лінійних до Ієрархічних

```mermaid
flowchart TD
    NODE["🔷 Node<br>(data + pointer)"]

    NODE -->|"+next"| SLL["Singly Linked List<br>→→→"]
    NODE -->|"+next +prev"| DLL["Doubly Linked List<br>←→←→"]
    NODE -->|"+left +right"| BST["Binary Search Tree<br>(розділ «Дерева»)"]
    NODE -->|"+children[]"| TREE["N-арне Дерево"]
    NODE -->|"+neighbors{}"| GRAPH["Граф"]

    SLL -->|"maxlen="| CIRC["Кільцевий буфер<br>collections.deque(maxlen=N)"]
    DLL -->|"optimized in C"| DEQUE["collections.deque"]

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class NODE warning
    class BST decision
    class DEQUE success
```

**Головний інсайт:** Розуміння Node → розуміння будь-якої нелінійної структури даних.
Дерева, графи, хеш-таблиці з chaining — всі побудовані на тому самому принципі вузлів і вказівників.

