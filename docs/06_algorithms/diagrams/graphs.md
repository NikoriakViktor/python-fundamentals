---
title: "BFS, DFS і Дейкстра на схемах: обхід графа покроково"
description: "BFS розходиться хвилею від старту й знаходить шлях із найменшою кількістю ребер. DFS іде вглиб однією гілкою."
---

# BFS, DFS і Дейкстра на схемах: обхід графа покроково

**Коротко.** BFS розходиться хвилею від старту й знаходить шлях із найменшою кількістю ребер. DFS іде вглиб однією гілкою. Дейкстра щоразу бере найдешевшу вершину, тому враховує ваги ребер.

Схеми до розділу [«Графи в Python: BFS, DFS і алгоритм Дейкстри»](../14_graphs.ipynb) і до [лабораторії з графом зон таксі Нью-Йорка](../15_graphs_lab.ipynb). Анна відкриває цю сторінку, коли хоче побачити, як BFS розходиться хвилею, а Дейкстра обирає найдешевший маршрут, — без коду, лише потік. Дані — ті самі, що в розділі: шість районів Києва, між якими їздять машини «Смачно + Таксі» (`district_graph`), і вартість поїздок у гривнях (`fare_graph`). Вузол — район, ребро — маршрут між районами. Схема зон Нью-Йорка (розділ 10 цієї сторінки) — до лабораторії, де граф будується з вибірки поїздок.

## Об’їзд для Олега

На звороті конверта із запрошенням на каву Анна намалювала дві дороги до лікарні. Прямий проїзд від кухні закритий.

| Шлях | Хвилини на відрізках |
| --- | --- |
| Кухня → парк → лікарня | 3 + 9 |
| Кухня → ринок → міст → лікарня | 2 + 2 + 3 |

— Відправлю Олега через парк. Там на один переїзд менше.

Максим написав поряд із парком «12», а поряд із мостом «7».

— **Я ж знайшла найкоротший шлях. Що саме я виміряла, якщо вечеря приїде пізніше?**

<details markdown="1">
<summary>Підказка Максима</summary>

— Закрий праву колонку. На яке запитання досі можна відповісти? Відкрий її. Що тепер можна додати?

</details>

<details markdown="1">
<summary>Що відкрила Анна</summary>

— Переїздів менше через парк, а хвилин менше через міст. Якщо закриють міст, шлях через парк усе одно залишиться.

— **BFS** мінімізує кількість ребер. **Алгоритм Дейкстри** мінімізує суму невід’ємних ваг. А **DFS** допоможе перевірити, чи після перекриття взагалі можна дістатися лікарні.

</details>

**Твоя зміна.** На мості тепер черга. Скільки хвилин можна додати до маршруту через міст, перш ніж він перестане бути єдиним найшвидшим? Перевір затримки 4, 5 і 6 хвилин.

<details markdown="1">
<summary>Звірити відповідь</summary>

Після п’яти хвилин затримки обидва шляхи займають 12 хвилин. Якщо Ірина хоче за однакового часу менше переїздів, тепер можна обрати парк.

```python
def quickest(delay):
    times = {"P": 3 + 9, "B": 2 + 2 + 3 + delay}
    best = min(times.values())
    return {route for route, minutes in times.items() if minutes == best}

assert quickest(4) == {"B"}
assert quickest(5) == {"P", "B"}
assert quickest(6) == {"P"}
print(sorted(quickest(5)))
```

</details>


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
        U1["👤 Анна"] --- U2["👤 Максим"]
        U2 --- U3["👤 Ірина"]
        U1 --- U3
    end

    subgraph СПРЯМОВАНИЙ
        D1["👤 Анна"] --> D2["👤 Максим"]
        D3["👤 Ірина"] --> D2
        D2 --> D3
    end
```

| Властивість | Неспрямований | Спрямований |
|-------------|---------------|-------------|
| Ребро | `{u, v}` — симетричне | `(u, v)` — від u до v |
| Приклад | Facebook-дружба, дорога (2-смугова) | Twitter-підписка, одностороння вулиця |
| In/Out degree | Немає різниці | `in-degree` ≠ `out-degree` |
| Алгоритми | BFS, DFS, Dijkstra: ребро працює в обидва боки | Ті самі алгоритми, але лише за стрілками; топологічне сортування |

---

## 3. Зважений граф — реальні «витрати» на ребрах

```mermaid
graph LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    POD["Поділ"]
    LUK["Лук'янівка"]
    PEC["Печерськ"]
    VOK["Вокзал"]
    KHR["Хрещатик"]
    HOL["Голосіїв"]

    POD -->|"60 грн"| LUK
    POD -->|"125 грн"| PEC
    POD -->|"225 грн"| VOK
    LUK -->|"145 грн"| KHR
    PEC -->|"75 грн"| KHR
    KHR -->|"100 грн"| HOL
    VOK -->|"190 грн"| HOL

    class POD,LUK,PEC,VOK,KHR,HOL decision
```

Ваги — з `fare_graph` розділу: вартість поїздки в один бік. Туди й назад ціна трохи різна (затори), тому на схемі показано напрям від Подолу до Голосієва.

**Навіщо потрібні ваги:**

- Без ваги: BFS знаходить шлях з мінімальною кількістю переходів (хопів)
- З вагою: Dijkstra / A\* знаходить шлях з **мінімальною вартістю** (відстань, час, гривні)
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
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph B0["Старт: машина на Подолі"]
        direction LR
        B0Q["черга: [Поділ]"] ~~~ B0V["visited: Поділ"]
    end
    subgraph B1["Беремо Поділ: сусіди — рівень 1"]
        direction LR
        B1P["Поділ"] --> B1A["Вокзал<br>Лук'янівка, Печерськ"]
    end
    subgraph B2["Беремо Вокзал: новий сусід"]
        direction LR
        B2P["Вокзал"] --> B2A["Голосіїв<br>рівень 2"]
    end
    subgraph B3["Беремо Лук'янівку: новий сусід"]
        direction LR
        B3P["Лук'янівка"] --> B3A["Хрещатик<br>рівень 2"]
    end
    subgraph B4["Беремо Печерськ"]
        direction LR
        B4P["Печерськ"] --> B4A["Хрещатик уже<br>у visited"]
    end
    subgraph B5["Результат"]
        direction LR
        B5A["Поділ → Вокзал → Голосіїв<br>2 переходи"]
    end
    B0 --> B1 --> B2 --> B3 --> B4 --> B5

    class B0Q,B0V step
    class B1P,B2P,B3P,B4P warning
    class B1A,B2A,B3A step
    class B4A error
    class B5A success
```

Черга по кроках: `[Поділ]` → `[Вокзал, Лук'янівка, Печерськ]` → `[Лук'янівка, Печерськ, Голосіїв]` → `[Печерськ, Голосіїв, Хрещатик]` → `[Голосіїв, Хрещатик]`. Рівень 1 — три райони за один перехід, рівень 2 — Голосіїв і Хрещатик, як у виводі `bfs_all_distances`.

**BFS Гарантія:** перший раз коли алгоритм знаходить цільовий вузол — це **найкоротший шлях** (мінімум хопів).

**Складність:**

- Час: `O(V + E)`
- Пам'ять: `O(V)` — у найгіршому випадку черга містить усі вузли одного рівня

---

## 6. DFS — обхід у глибину (занурення)

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph D0["Старт"]
        direction LR
        D0P["беремо Поділ"] --> D0S["стек: Печерськ,<br>Лук'янівка, Вокзал"]
    end
    subgraph D1["Глибше: верх стеку"]
        direction LR
        D1P["беремо Вокзал"] --> D1S["стек: Печерськ,<br>Лук'янівка, Голосіїв"]
    end
    subgraph D2["Ще глибше"]
        direction LR
        D2P["беремо Голосіїв"] --> D2S["стек: Печерськ,<br>Лук'янівка, Хрещатик"]
    end
    subgraph D3["Ще глибше"]
        direction LR
        D3P["беремо Хрещатик"] --> D3S["кладемо Печерськ<br>і Лук'янівку ще раз"]
    end
    subgraph D4["Далі нікуди: повертаємось"]
        direction LR
        D4P["беремо Лук'янівку,<br>потім Печерськ"] --> D4S["решта записів —<br>уже у visited"]
    end
    subgraph D5["Порядок обходу"]
        direction LR
        D5A["Поділ → Вокзал → Голосіїв →<br>Хрещатик → Лук'янівка → Печерськ"]
    end
    D0 --> D1 --> D2 --> D3 --> D4 --> D5

    class D0P,D1P,D2P,D3P,D4P warning
    class D0S,D1S,D2S,D3S step
    class D4S error
    class D5A success
```

Верх стеку — останній у списку: `dfs_iterative` кладе сусідів у зворотному порядку, тож першим береться перший сусід зі списку (Вокзал). Райони, покладені в стек двічі, при другій зустрічі пропускаються через `visited`. Рекурсивний `dfs_find_all_paths` на тих самих даних знаходить усі три маршрути Поділ → Голосіїв.

**DFS застосування:**

- Пошук зв'язних компонент (окремих острівців у мережі)
- Топологічне сортування (порядок компіляції файлів)
- Пошук циклів у графі (виявлення fraud rings)
- Розв'язання лабіринтів

---

## 7. Алгоритм Дейкстри — найдешевший маршрут

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph K0["Старт"]
        direction LR
        K0A["Поділ = 0 грн<br>решта = ∞"]
    end
    subgraph K1["Найдешевший у купі: Поділ (0)"]
        direction LR
        K1P["Поділ"] --> K1A["Лук'янівка 60<br>Печерськ 125, Вокзал 225"]
    end
    subgraph K2["Найдешевший: Лук'янівка (60)"]
        direction LR
        K2P["Лук'янівка"] --> K2A["Хрещатик<br>60 + 145 = 205"]
    end
    subgraph K3["Найдешевший: Печерськ (125)"]
        direction LR
        K3P["Печерськ"] --> K3A["Хрещатик<br>125 + 75 = 200 < 205"]
    end
    subgraph K4["Найдешевший: Хрещатик (200)"]
        direction LR
        K4P["Хрещатик"] --> K4A["Голосіїв<br>200 + 100 = 300"]
    end
    subgraph K5["Вокзал (225)"]
        direction LR
        K5P["Вокзал"] --> K5A["Голосіїв через Вокзал<br>225 + 190 = 415 > 300"]
    end
    subgraph K6["Результат"]
        direction LR
        K6A["Поділ → Печерськ → Хрещатик → Голосіїв<br>300 грн"]
    end
    K0 --> K1 --> K2 --> K3 --> K4 --> K5 --> K6

    class K0A step
    class K1P,K2P,K3P,K4P,K5P warning
    class K1A,K2A,K4A step
    class K3A success
    class K5A error
    class K6A success
```

Між кроками 4 і 5 купа віддає застарілий запис `(205, Хрещатик)` — Хрещатик уже у `visited`, і запис пропускається. BFS на тих самих даних обрав Поділ → Вокзал → Голосіїв: 2 переходи, але 415 грн. Найменше пересадок і найменша ціна — різні маршрути.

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
        SQL1["SELECT * FROM users u1<br>JOIN friendships f1 ON u1.id = f1.user_id<br>JOIN users u2 ON f1.friend_id = u2.id<br>JOIN friendships f2 ON u2.id = f2.user_id<br>... (JOIN-и ще для 2 рівнів)<br><br>⏱️ 1500 секунд при 1M користувачів"]
        SQL_WARN["⚠️ Проблема: кожен рівень JOIN<br>множить кількість проміжних рядків<br>Їх кількість росте з глибиною<br>ЕКСПОНЕНЦІАЛЬНО"]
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

На схемі — класичний формат записів. Нові бази, починаючи з Neo4j 2026.11, типово використовують формат `block`: там властивості лежать поруч зі своїм вузлом чи зв'язком (докладніше — на сторінці [про Neo4j](../neo4j.md)).

---

## 10. NYC Taxi Zone Graph — наш сценарій

```mermaid
graph LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    Z132["✈️ Зона 132<br>JFK, хаб: 33 маршрути"]
    Z216["Зона 216"]
    Z93["Зона 93"]
    Z10["Зона 10"]
    Z138["✈️ Зона 138<br>LaGuardia"]
    Z129["Зона 129<br>разом $78.5"]

    Z132 -->|"$25.1"| Z216
    Z132 -->|"$34.4"| Z93
    Z132 -->|"$40.0"| Z10
    Z132 -->|"$57.8"| Z138
    Z138 --> Z129

    class Z132 warning
    class Z216,Z93,Z10,Z138 decision
    class Z129 success
```

Це вже не райони Києва, а справжні дані лабораторії: вибірка з 5 000 поїздок жовтого таксі Нью-Йорка за січень 2023 року. Вага ребра — середня ціна поїздки між зонами, у доларах, як у самих даних. Найдешевші маршрути із зони 132 — з виводу Дейкстри в лабораторії; до зони 129 найдешевше доїхати з пересадкою в зоні 138.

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

    P1["📦 Product 1<br>(купили A, B і C)"]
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

    WARNING["⚠️ Neo4j знаходить:<br>Account A, B і C пов'язані з відомим шахраєм<br>через спільні телефон, IP і пристрій<br>У SQL це довгий ланцюжок JOIN або рекурсивний запит"]

    class ACC1,ACC2,ACC3 warning
    class KNOWN error
    class PHONE,IP,DEVICE step
    class WARNING error
```
