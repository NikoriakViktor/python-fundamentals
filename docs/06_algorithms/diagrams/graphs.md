# Діаграми: графи та Neo4j

Схеми до розділу [«Графи: BFS, DFS, алгоритм Дейкстри та Neo4j»](../14_graphs.ipynb) і до [лабораторії з графом зон таксі Нью-Йорка](../15_graphs_lab.ipynb). Анна відкриває цю сторінку, коли хоче побачити, як BFS розходиться хвилею, а Дейкстра обирає найдешевший маршрут, — без коду, лише потік. Вузол — це зона, ребро — маршрут між зонами.


---

## 1. Що таке граф? Основна анатомія

```mermaid
graph LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    A["🏙️ Вузол A<br>(Node / Vertex)"]
    B["🏙️ Вузол B"]
    C["🏙️ Вузол C"]
    D["🏙️ Вузол D"]
    E["🏙️ Вузол E"]

    A -->|"Ребро (Edge)"| B
    A -->|"Ребро"| C
    B -->|"Ребро"| D
    C -->|"Ребро"| D
    D -->|"Ребро"| E

    class A,B,C,D,E decision
```

**Граф G = (V, E)**, де:
- **V** — множина вузлів (vertices): `{A, B, C, D, E}`
- **E** — множина ребер (edges): `{(A,B), (A,C), (B,D), (C,D), (D,E)}`

> **Ключова ідея:** вузол — це сутність, ребро — це зв'язок.
> Граф зберігає реальність такою, якою вона є, не спотворюючи її у таблиці.

---

## 2. Спрямований vs. Неспрямований граф

```mermaid
graph LR
    subgraph НЕСПРЯМОВАНИЙ
        U1["👤 Аліса"] --- U2["👤 Боб"]
        U2 --- U3["👤 Катя"]
        U1 --- U3
    end

    subgraph СПРЯМОВАНИЙ
        D1["👤 Аліса"] --> D2["👤 Боб"]
        D3["👤 Катя"] --> D2
        D2 --> D3
    end
```

| Властивість | Неспрямований | Спрямований |
|-------------|---------------|-------------|
| Ребро | `{u, v}` — симетричне | `(u, v)` — від u до v |
| Приклад | Facebook-дружба, дорога (2-смугова) | Twitter-підписка, одностороння вулиця |
| In/Out degree | Немає різниці | `in-degree` ≠ `out-degree` |
| Алгоритми | BFS, DFS без перевірки напрямку | Топологічне сортування, Dijkstra |

---

## 3. Зважений граф — реальні «витрати» на ребрах

```mermaid
graph LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    NYC["🗽 NYC<br>зона 132"] 
    JFK["✈️ JFK<br>зона 132→138"]
    BK["🏢 Brooklyn<br>зона 11"]
    QNS["🏡 Queens<br>зона 92"]
    BX["🌉 Bronx<br>зона 3"]

    NYC -->|"⚡ 2.1 miles"| JFK
    NYC -->|"🚗 4.7 miles"| BK
    NYC -->|"🚕 8.3 miles"| QNS
    NYC -->|"🚖 12.6 miles"| BX
    BK -->|"3.4 miles"| QNS

    class NYC,JFK,BK,QNS,BX decision
```

**Навіщо потрібні ваги:**
- Без ваги: BFS знаходить шлях з мінімальною кількістю переходів (хопів)
- З вагою: Dijkstra / A\* знаходить шлях з **мінімальною вартістю** (дистанція, час, $)
- Для пріоритетної черги вагового пошуку: складність `O((V + E) log V)`

---

## 4. Дерево vs. Граф — ієрархія проти мережі

```mermaid
graph TB
    %% ===== TREE =====
    subgraph Tree["🌳 ДЕРЕВО"]
        T_CEO["👔 CEO"]
        T_VP1["👔 VP Sales"] 
        T_VP2["👔 VP Tech"]
        T_M1["👨 Manager 1"]
        T_M2["👨 Manager 2"]
        T_M3["👨 Manager 3"]

        T_CEO --> T_VP1
        T_CEO --> T_VP2
        T_VP1 --> T_M1
        T_VP1 --> T_M2
        T_VP2 --> T_M3
    end

    %% ===== NETWORK =====
    subgraph Network["🕸️ ГРАФ-МЕРЕЖА"]
        N_A["🏢 A"]
        N_B["🏢 B"]
        N_C["🏢 C"]
        N_D["🏢 D"]

        N_A -->|"40%"| N_B
        N_B -->|"25%"| N_C
        N_C -->|"15%"| N_A
        N_A -->|"60%"| N_D
        N_D -->|"30%"| N_B
    end

    
```

> **Корпоративна власність утворює цикли** — класичне дерево не може це представити.
> Граф — може. Саме тому Neo4j застосовується для Anti-Money Laundering (AML) аналізу.

---

## 5. BFS — обхід у ширину (хвиля)

```mermaid
graph TB
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    S["🚀 Старт (S)<br>Черга: [S]"]
    A["A — Рівень 1"]
    B["B — Рівень 1"]
    C["C — Рівень 1"]
    D["D — Рівень 2"]
    E["E — Рівень 2"]
    F["F — Рівень 3"]

    S --> A
    S --> B
    S --> C
    A --> D
    B --> D
    C --> E
    D --> F
    E --> F

    Q1["📦 Черга (FIFO Queue)<br>Крок 1: [S]<br>Крок 2: [A, B, C]<br>Крок 3: [D, E]<br>Крок 4: [F]"]

    class S success
    class A,B,C decision
    class D,E warning
    class F error
    class Q1 step
```

**BFS Гарантія:** перший раз коли алгоритм знаходить цільовий вузол — це **найкоротший шлях** (мінімум хопів).

**Складність:**
- Час: `O(V + E)`
- Пам'ять: `O(V)` — у найгіршому випадку черга містить усі вузли одного рівня

---

## 6. DFS — обхід у глибину (занурення)

```mermaid
graph LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph DFS_Path["DFS: занурюємось по одному шляху"]
        direction LR
        S2["🚀 S"] -->|"1️⃣ йдемо"| A2["A"]
        A2 -->|"2️⃣ йдемо"| D2["D"]
        D2 -->|"3️⃣ глухий кут"| A2
        A2 -->|"4️⃣ інший шлях"| E2["E"]
        E2 -->|"5️⃣ йдемо"| G2["🎯 Ціль!"]
    end

    %% spacer
    DFS_Path ~~~ Stack

    subgraph Stack["📚 Стек (LIFO)"]
        ST["S → A → E → G"]
    end


    class S2,A2,E2 success
    class D2 error
    class G2 warning
```

**DFS застосування:**
- Пошук зв'язних компонент (окремих острівців у мережі)
- Топологічне сортування (порядок компіляції файлів)
- Пошук циклів у графі (виявлення fraud rings)
- Розв'язання лабіринтів

---

## 7. Алгоритм Дейкстри — найдешевший маршрут

```mermaid
graph LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph Dijkstra["Dijkstra від вузла S до T"]
        S3["🚀 S<br>dist=0"] -->|"4"| A3["A<br>dist=4"]
        S3 -->|"7"| B3["B<br>dist=7"]
        A3 -->|"2"| C3["C<br>dist=6"]
        A3 -->|"5"| B3
        B3 -->|"3"| T3["🎯 T<br>dist=9"]
        C3 -->|"3"| T3
    end

    subgraph Steps["Кроки алгоритму"]
        ST2["Крок 1: обрати S (dist=0)<br>Оновити: A=4, B=7"]
        ST3["Крок 2: обрати A (dist=4) — найменший<br>Оновити: C=6, B=min(7, 4+5)=7"]
        ST4["Крок 3: обрати C (dist=6)<br>Оновити: T=min(∞, 6+3)=9"]
        ST5["Крок 4: обрати B (dist=7)<br>Оновити: T=min(9, 7+3)=9 (не змінилось)"]
        ST6["✅ Результат: S→A→C→T, вартість=9"]
    end

    class S3 success
    class A3,C3 success
    class B3 warning
    class T3 step
```

**Dijkstra vs BFS:**

| | BFS | Dijkstra |
|--|-----|---------|
| Граф | Незважений | Зважений |
| Структура | FIFO черга | Пріоритетна черга (min-heap) |
| Складність | `O(V + E)` | `O((V + E) log V)` |
| Гарантія | Мін. кількість хопів | Мін. вартість шляху |

---

## 8. SQL JOIN vs. Graph Traversal — проблема глибини

```mermaid
graph TB
    subgraph SQL_Problem["🐌 SQL: друзі друзів — 4 рівні глибини"]
        SQL1["SELECT * FROM users u1<br>JOIN friendships f1 ON u1.id = f1.user_id<br>JOIN users u2 ON f1.friend_id = u2.id<br>JOIN friendships f2 ON u2.id = f2.user_id<br>... (ще 2 JOINs)<br><br>⏱️ 1500 секунд при 1M користувачів"]
        SQL_WARN["⚠️ Проблема: кожен JOIN<br>генерує Cartesian Product<br>Продуктивність деградує<br>ЕКСПОНЕНЦІАЛЬНО"]
    end

    subgraph Neo4j_Solution["⚡ Neo4j: та сама задача"]
        CYP["MATCH (p:Person {name: 'Alice'})<br>-[:FRIENDS_WITH*1..4]->(friend:Person)<br>RETURN friend.name<br><br>⏱️ 1.3 секунди — та сама кількість даних!"]
        NEO_WHY["✅ Чому швидко:<br>Index-Free Adjacency<br>Кожен вузол = прямий pointer<br>на сусідів на диску<br>O(1) замість O(log N) для JOINs"]
    end

    SQL_Problem -->|"Та сама задача"| Neo4j_Solution
```

---

## 9. Neo4j Index-Free Adjacency — архітектура зберігання

```mermaid
graph LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph NodeRecord["📦 Запис вузла (фіксований розмір)"]
        NR["Node Record<br>├─ in_use: bool<br>├─ first_rel_id: → R1 (pointer!)<br>├─ first_prop_id: → P1<br>└─ labels: Person"]
    end

    subgraph RelRecord["🔗 Запис ребра (relationship)"]
        R1["Rel Record R1<br>├─ type: FRIENDS_WITH<br>├─ start_node: → Alice<br>├─ end_node: → Bob<br>├─ next_rel_start: → R2<br>└─ next_rel_end: → R5"]
    end

    subgraph PropRecord["📝 Запис властивості"]
        P1["Prop Record P1<br>├─ key: name<br>├─ value: 'Alice'<br>└─ next_prop: → P2"]
    end

    NR -->|"O(1) pointer"| R1
    NR -->|"O(1) pointer"| P1

    class NR decision
    class R1 warning
    class P1 step
```

> **Секрет Neo4j:** обхід ребра — це просто **chase pointer** (слідувати по вказівнику).
> Не потрібно сканувати жодний глобальний індекс. Час: **O(1)**, незалежно від розміру БД.

---

## 10. NYC Taxi Zone Graph — наш сценарій

```mermaid
graph LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    Z132["🗽 Zone 132<br>Midtown<br>(багато поїздок)"]
    Z138["✈️ Zone 138<br>JFK Airport"]
    Z236["🏢 Zone 236<br>Upper West Side"]
    Z11["🌉 Zone 11<br>Brooklyn Heights"]
    Z92["🏡 Zone 92<br>Jackson Heights<br>Queens"]
    Z3["🌆 Zone 3<br>Bronx"]

    Z132 -->|"avg 4.2 mi<br>$18.5"| Z138
    Z132 -->|"avg 2.1 mi<br>$12.3"| Z236
    Z132 -->|"avg 6.7 mi<br>$24.1"| Z11
    Z236 -->|"avg 8.3 mi<br>$28.7"| Z92
    Z11 -->|"avg 3.4 mi<br>$15.2"| Z92
    Z92 -->|"avg 5.1 mi<br>$19.8"| Z3
    Z3 -->|"avg 14.2 mi<br>$45.3"| Z138

    class Z132,Z236 decision
    class Z11 success
    class Z92 warning
    class Z3 error
    class Z138 decision
```

**Задача лабораторії:**
1. Завантажити NYC Taxi дані через DuckDB (3M+ рядків)
2. Побудувати граф зон (adjacency list) з реальних поїздок
3. BFS: знайти найближчу зону за мін. кількістю переходів
4. Dijkstra: знайти найдешевший маршрут між зонами (за середньою вартістю)
5. Dispatch Optimizer: отримати запит — повернути ранжований список доступних таксі

---

## 11. Recommendation Engine — граф рекомендацій

```mermaid
graph LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    UA["👤 User A<br>(запит)"]
    UB["👤 User B<br>(схожий)"]
    UC["👤 User C<br>(схожий)"]

    P1["📦 Product 1<br>(купив A і B)"]
    P2["📦 Product 2<br>(купив B)"]
    P3["📦 Product 3<br>(купив C)"]

    UA -->|"BOUGHT"| P1
    UB -->|"BOUGHT"| P1
    UB -->|"BOUGHT"| P2
    UC -->|"BOUGHT"| P1
    UC -->|"BOUGHT"| P3

    REC["💡 Рекомендації для A:<br>Product 2 (через B)<br>Product 3 (через C)"]

    P2 -.->|"RECOMMEND →"| REC
    P3 -.->|"RECOMMEND →"| REC

    class UA,UB,UC decision
    class P1,P2,P3 success
    class REC warning
```

**Cypher запит (Neo4j):**
```cypher
MATCH (me:User {id: "A"})-[:BOUGHT]->(p:Product)<-[:BOUGHT]-(similar:User)
MATCH (similar)-[:BOUGHT]->(rec:Product)
WHERE NOT (me)-[:BOUGHT]->(rec)
RETURN rec.name, count(similar) AS score
ORDER BY score DESC
LIMIT 10
```

---

## 12. Fraud Detection — виявлення шахрайських кілець

```mermaid
graph LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    ACC1["💳 Account A<br>(нова)"]
    ACC2["💳 Account B<br>(нова)"]
    ACC3["💳 Account C<br>(нова)"]
    KNOWN["☠️ Відомий<br>шахрай"]

    PHONE["📱 Телефон<br>+380XX-XXX"]
    IP["🌐 IP<br>192.168.1.1"]
    DEVICE["💻 Device<br>MAC:AA:BB"]

    ACC1 -->|"USES"| PHONE
    ACC2 -->|"USES"| PHONE
    ACC3 -->|"USES"| IP
    KNOWN -->|"USES"| IP
    ACC2 -->|"USES"| DEVICE
    KNOWN -->|"USES"| DEVICE

    WARNING["⚠️ Neo4j знаходить:<br>ACC1, ACC2, ACC3 пов'язані через<br>спільні пристрої/IP з відомим шахраєм<br>SQL не знайде це за 5 JOINs"]

    class ACC1,ACC2,ACC3 warning
    class KNOWN error
    class PHONE,IP,DEVICE step
    class WARNING error
```
