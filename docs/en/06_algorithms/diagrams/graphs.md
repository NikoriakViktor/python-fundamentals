---
title: "BFS, DFS and Dijkstra diagrams: graph traversal step by step"
description: "BFS spreads like a wave from the start and finds the path with the fewest edges. DFS goes deep along one branch. Dijkstra always takes the cheapest vertex."
---

# BFS, DFS and Dijkstra diagrams: graph traversal step by step

**In short.** BFS spreads like a wave from the start and finds the path with the fewest edges. DFS goes deep along one branch. Dijkstra takes the cheapest vertex every time, so it respects the weights of the edges.

These diagrams go with the chapter [Graphs in Python: BFS, DFS and Dijkstra](../14_graphs.ipynb) and with the lab [BFS and Dijkstra for taxi dispatch in Python](../15_graphs_lab.ipynb). Anna opens this page when she wants to see how BFS spreads like a wave and how Dijkstra picks the cheapest route. There is no code here, only the flow. The page has its own small data set: six districts of Kyiv between which the cars of "Smachno + Taxi" travel, and the cost of the trips in UAH. A node is a district, and an edge is a route between two districts. "Station" is the district around the railway station. The map of New York zones (section 10 of this page) belongs to the topic of the lab, where the graph is built from trip records.

## Oleh’s detour

On the back of the envelope with the coffee invitation Anna drew two routes to the hospital. The direct road from the kitchen is closed.

| Route | Minutes per leg |
| --- | --- |
| Kitchen → park → hospital | 3 + 9 |
| Kitchen → market → bridge → hospital | 2 + 2 + 3 |

“I’ll send Oleh through the park. That’s one fewer leg.”

Maksym wrote 12 beside the park and 7 beside the bridge.

“**I found the shortest route. What exactly did I measure if dinner arrives later?**”

<details markdown="1">
<summary>Maksym’s hint</summary>

“Cover the right column. Which question can you still answer? Uncover it. What can you add up now?”

</details>

<details markdown="1">
<summary>What Anna discovered</summary>

“The park wins on legs. The bridge wins on minutes. If the bridge closes, the park route still exists.”

“**BFS** minimizes the number of edges. **Dijkstra’s algorithm** minimizes the sum of nonnegative weights. **DFS** can tell us whether we can still reach the hospital after a closure.”

</details>

**Your shift.** Traffic is backing up on the bridge. How much delay will make the bridge route lose its outright lead? Check delays of 4, 5 and 6 minutes.

<details markdown="1">
<summary>Check your answer</summary>

At five minutes of delay both routes take 12 minutes. If Iryna prefers fewer legs when times tie, the park now wins.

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

## 1. What is a graph? The basic anatomy

```mermaid
graph LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    A["🏙️ Node A<br>(Node / Vertex)"]
    B["🏙️ Node B"]
    C["🏙️ Node C"]
    D["🏙️ Node D"]
    E["🏙️ Node E"]

    A -->|"Edge"| B
    A -->|"Edge"| C
    B -->|"Edge"| D
    C -->|"Edge"| D
    D -->|"Edge"| E

    class A,B,C,D,E decision
```

**A graph G = (V, E)**, where:

- **V** is the set of nodes (vertices): `{A, B, C, D, E}`
- **E** is the set of edges: `{(A,B), (A,C), (B,D), (C,D), (D,E)}`

> **The key idea:** a node is a thing, and an edge is a connection.
> A graph stores reality as it is, without bending it to fit a table.

---

## 2. A directed graph vs an undirected one

```mermaid
graph LR
    subgraph UNDIRECTED
        U1["👤 Anna"] --- U2["👤 Maksym"]
        U2 --- U3["👤 Iryna"]
        U1 --- U3
    end

    subgraph DIRECTED
        D1["👤 Anna"] --> D2["👤 Maksym"]
        D3["👤 Iryna"] --> D2
        D2 --> D3
    end
```

| Property | Undirected | Directed |
|-------------|---------------|-------------|
| Edge | `{u, v}`: symmetric | `(u, v)`: from u to v |
| Example | Friends on Facebook, a two-way road | Following someone on Twitter, a one-way street |
| In/out-degree | No difference | `in-degree` and `out-degree` can differ |
| Algorithms | BFS, DFS, Dijkstra: an edge works both ways | The same algorithms, but only along the arrows; topological sorting |

---

## 3. A weighted graph: real "costs" on the edges

```mermaid
graph LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    POD["Podil"]
    LUK["Lukianivka"]
    PEC["Pechersk"]
    VOK["Station"]
    KHR["Khreshchatyk"]
    HOL["Holosiiv"]

    POD -->|"60 UAH"| LUK
    POD -->|"125 UAH"| PEC
    POD -->|"225 UAH"| VOK
    LUK -->|"145 UAH"| KHR
    PEC -->|"75 UAH"| KHR
    KHR -->|"100 UAH"| HOL
    VOK -->|"190 UAH"| HOL

    class POD,LUK,PEC,VOK,KHR,HOL decision
```

A weight here is the cost of a trip in one direction. The price there and the price back can differ a little because of traffic jams, so the diagram shows the direction from Podil to Holosiiv.

**Why we need weights:**

- Without weights, BFS finds the path with the smallest number of hops
- With weights, Dijkstra or A\* finds the path with the **lowest cost** (distance, time, money)
- With a priority queue, a weighted search takes `O((V + E) log V)`

---

## 4. A tree vs a graph: a hierarchy against a network

```mermaid
graph TB
    %% ===== TREE =====
    subgraph Tree["🌳 A TREE"]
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
    subgraph Network["🕸️ A GRAPH: A NETWORK"]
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

> **Companies that own shares in each other form cycles.** An ordinary tree cannot show this.
> A graph can. That is why Neo4j is used in anti-money laundering (AML) analysis.

---

## 5. BFS: breadth-first search (a wave)

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph B0["The start: the car is in Podil"]
        direction LR
        B0Q["queue: [Podil]"] ~~~ B0V["visited: Podil"]
    end
    subgraph B1["Take Podil: its neighbours are level 1"]
        direction LR
        B1P["Podil"] --> B1A["Station<br>Lukianivka, Pechersk"]
    end
    subgraph B2["Take Station: a new neighbour"]
        direction LR
        B2P["Station"] --> B2A["Holosiiv<br>level 2"]
    end
    subgraph B3["Take Lukianivka: a new neighbour"]
        direction LR
        B3P["Lukianivka"] --> B3A["Khreshchatyk<br>level 2"]
    end
    subgraph B4["Take Pechersk"]
        direction LR
        B4P["Pechersk"] --> B4A["Khreshchatyk is already<br>in visited"]
    end
    subgraph B5["The result"]
        direction LR
        B5A["Podil → Station → Holosiiv<br>2 hops"]
    end
    B0 --> B1 --> B2 --> B3 --> B4 --> B5

    class B0Q,B0V step
    class B1P,B2P,B3P,B4P warning
    class B1A,B2A,B3A step
    class B4A error
    class B5A success
```

The queue step by step: `[Podil]` → `[Station, Lukianivka, Pechersk]` → `[Lukianivka, Pechersk, Holosiiv]` → `[Pechersk, Holosiiv, Khreshchatyk]` → `[Holosiiv, Khreshchatyk]`. Level 1 is the three districts one hop away. Level 2 is Holosiiv and Khreshchatyk. The function `bfs` from the chapter returns the same kind of answer: the number of hops to every node it can reach.

**The BFS guarantee:** the first time the algorithm finds the target node, it has found the **shortest path** (the fewest hops).

**Complexity:**

- Time: `O(V + E)`
- Memory: `O(V)`, because in the worst case the queue holds all the nodes of one level

---

## 6. DFS: depth-first search (going deep)

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph D0["The start"]
        direction LR
        D0P["take Podil"] --> D0S["stack: Pechersk,<br>Lukianivka, Station"]
    end
    subgraph D1["Deeper: the top of the stack"]
        direction LR
        D1P["take Station"] --> D1S["stack: Pechersk,<br>Lukianivka, Holosiiv"]
    end
    subgraph D2["Still deeper"]
        direction LR
        D2P["take Holosiiv"] --> D2S["stack: Pechersk,<br>Lukianivka, Khreshchatyk"]
    end
    subgraph D3["Still deeper"]
        direction LR
        D3P["take Khreshchatyk"] --> D3S["push Pechersk<br>and Lukianivka once more"]
    end
    subgraph D4["Nowhere to go: we come back"]
        direction LR
        D4P["take Lukianivka,<br>then Pechersk"] --> D4S["the other entries are<br>already in visited"]
    end
    subgraph D5["The order of the traversal"]
        direction LR
        D5A["Podil → Station → Holosiiv →<br>Khreshchatyk → Lukianivka → Pechersk"]
    end
    D0 --> D1 --> D2 --> D3 --> D4 --> D5

    class D0P,D1P,D2P,D3P,D4P warning
    class D0S,D1S,D2S,D3S step
    class D4S error
    class D5A success
```

The top of the stack is the last item in the list. We push the unvisited neighbours in reverse order, so the first neighbour in the list (Station) is taken first. The function `dfs` from the chapter reverses the neighbours for the same reason. Some districts get onto the stack twice. When we meet them the second time, `visited` tells us to skip them. A recursive DFS that collects every path finds all three routes from Podil to Holosiiv in the same data.

**Where DFS is used:**

- Finding connected components (separate islands in a network)
- Topological sorting (the order in which files are compiled)
- Finding cycles in a graph (detecting fraud rings)
- Solving mazes

---

## 7. Dijkstra's algorithm: the cheapest route

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph K0["The start"]
        direction LR
        K0A["Podil = 0 UAH<br>the others = ∞"]
    end
    subgraph K1["The cheapest in the heap: Podil (0)"]
        direction LR
        K1P["Podil"] --> K1A["Lukianivka 60<br>Pechersk 125, Station 225"]
    end
    subgraph K2["The cheapest: Lukianivka (60)"]
        direction LR
        K2P["Lukianivka"] --> K2A["Khreshchatyk<br>60 + 145 = 205"]
    end
    subgraph K3["The cheapest: Pechersk (125)"]
        direction LR
        K3P["Pechersk"] --> K3A["Khreshchatyk<br>125 + 75 = 200 < 205"]
    end
    subgraph K4["The cheapest: Khreshchatyk (200)"]
        direction LR
        K4P["Khreshchatyk"] --> K4A["Holosiiv<br>200 + 100 = 300"]
    end
    subgraph K5["Station (225)"]
        direction LR
        K5P["Station"] --> K5A["Holosiiv through Station<br>225 + 190 = 415 > 300"]
    end
    subgraph K6["The result"]
        direction LR
        K6A["Podil → Pechersk → Khreshchatyk → Holosiiv<br>300 UAH"]
    end
    K0 --> K1 --> K2 --> K3 --> K4 --> K5 --> K6

    class K0A step
    class K1P,K2P,K3P,K4P,K5P warning
    class K1A,K2A,K4A step
    class K3A success
    class K5A error
    class K6A success
```

After Khreshchatyk (200) and before Station (225), the heap gives back an old entry, `(205, Khreshchatyk)`. Khreshchatyk is already in `visited`, so the entry is skipped. On the same data BFS chose Podil → Station → Holosiiv: 2 hops, but 415 UAH. The fewest hops and the lowest price are two different routes.

**Dijkstra vs BFS:**

| | BFS | Dijkstra |
|--|-----|---------|
| Graph | Unweighted | Weighted |
| Structure | A FIFO queue | A priority queue (min-heap) |
| Complexity | `O(V + E)` | `O((V + E) log V)` |
| Guarantee | The fewest hops | The lowest cost of the path |

---

## 8. SQL JOIN vs graph traversal: the problem of depth

```mermaid
graph TB
    subgraph SQL_Problem["🐌 SQL: friends of friends, 4 levels deep"]
        SQL1["SELECT * FROM users u1<br>JOIN friendships f1 ON u1.id = f1.user_id<br>JOIN users u2 ON f1.friend_id = u2.id<br>JOIN friendships f2 ON u2.id = f2.user_id<br>... (JOINs for 2 more levels)<br><br>⏱️ 1500 seconds with 1M users"]
        SQL_WARN["⚠️ The problem: each level of JOINs<br>multiplies the number of intermediate rows<br>With depth, this number grows<br>EXPONENTIALLY"]
    end

    subgraph Neo4j_Solution["⚡ Neo4j: the same task"]
        CYP["MATCH (p:Person {name: 'Alice'})<br>-[:FRIENDS_WITH*1..4]->(friend:Person)<br>RETURN friend.name<br><br>⏱️ 1.3 seconds on the same amount of data!"]
        NEO_WHY["✅ Why it is fast:<br>Index-Free Adjacency<br>Each node has a direct pointer<br>to its neighbours on disk<br>O(1) instead of O(log N) for JOINs"]
    end

    SQL_Problem -->|"The same task"| Neo4j_Solution
```

---

## 9. Index-free adjacency in Neo4j: how the data is stored

```mermaid
graph LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph NodeRecord["📦 A node record (fixed size)"]
        NR["Node Record<br>├─ in_use: bool<br>├─ first_rel_id: → R1 (pointer!)<br>├─ first_prop_id: → P1<br>└─ labels: Person"]
    end

    subgraph RelRecord["🔗 An edge record (relationship)"]
        R1["Rel Record R1<br>├─ type: FRIENDS_WITH<br>├─ start_node: → Alice<br>├─ end_node: → Bob<br>├─ next_rel_start: → R2<br>└─ next_rel_end: → R5"]
    end

    subgraph PropRecord["📝 A property record"]
        P1["Prop Record P1<br>├─ key: name<br>├─ value: 'Alice'<br>└─ next_prop: → P2"]
    end

    NR -->|"O(1) pointer"| R1
    NR -->|"O(1) pointer"| P1

    class NR decision
    class R1 warning
    class P1 step
```

> **The secret of Neo4j:** to walk along an edge is simply to **chase a pointer** (to follow it to the next record).
> There is no global index to scan. One step takes **O(1)**, whatever the size of the database.

The diagram shows the classic record format. Starting with Neo4j 2026.11, new databases use the `block` format by default. There the properties lie next to their node or relationship. The page [Neo4j: how the graph database works, with Cypher queries](../neo4j.md) says more about this.

---

## 10. The NYC Taxi zone graph: our scenario

```mermaid
graph LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    Z132["✈️ Zone 132<br>JFK, a hub: 33 routes"]
    Z216["Zone 216"]
    Z93["Zone 93"]
    Z10["Zone 10"]
    Z138["✈️ Zone 138<br>LaGuardia"]
    Z129["Zone 129<br>$78.5 in total"]

    Z132 -->|"$25.1"| Z216
    Z132 -->|"$34.4"| Z93
    Z132 -->|"$40.0"| Z10
    Z132 -->|"$57.8"| Z138
    Z138 --> Z129

    class Z132 warning
    class Z216,Z93,Z10,Z138 decision
    class Z129 success
```

These are no longer districts of Kyiv. This is real data: a sample of 5,000 trips by yellow taxis in New York in January 2023. The weight of an edge is the average price of a trip between two zones, in US dollars, as in the data itself. The cheapest routes from zone 132 come from one recorded run of Dijkstra's algorithm on this sample. The cheapest way to zone 129 goes through zone 138. The notebook of the lab starts with a small synthetic data set, so its zones and fares are different.

**The task of the lab:**

1. Load the taxi trips through DuckDB (the real NYC file has more than 3 million rows)
2. Build a graph of zones (an adjacency list) from the trips
3. BFS: find the nearest zone by the number of hops
4. Dijkstra: find the cheapest route between zones (by the average cost)
5. The dispatch optimizer: take a request and return a ranked list of the available taxis

---

## 11. A recommendation engine: a graph of recommendations

```mermaid
graph LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    UA["👤 User A<br>(the request)"]
    UB["👤 User B<br>(similar)"]
    UC["👤 User C<br>(similar)"]

    P1["📦 Product 1<br>(bought by A, B and C)"]
    P2["📦 Product 2<br>(bought by B)"]
    P3["📦 Product 3<br>(bought by C)"]

    UA -->|"BOUGHT"| P1
    UB -->|"BOUGHT"| P1
    UB -->|"BOUGHT"| P2
    UC -->|"BOUGHT"| P1
    UC -->|"BOUGHT"| P3

    REC["💡 Recommendations for A:<br>Product 2 (through B)<br>Product 3 (through C)"]

    P2 -.->|"RECOMMEND →"| REC
    P3 -.->|"RECOMMEND →"| REC

    class UA,UB,UC decision
    class P1,P2,P3 success
    class REC warning
```

**The Cypher query (Neo4j):**
```cypher
MATCH (me:User {id: "A"})-[:BOUGHT]->(p:Product)<-[:BOUGHT]-(similar:User)
MATCH (similar)-[:BOUGHT]->(rec:Product)
WHERE NOT (me)-[:BOUGHT]->(rec)
RETURN rec.name, count(similar) AS score
ORDER BY score DESC
LIMIT 10
```

---

## 12. Fraud detection: finding fraud rings

```mermaid
graph LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    ACC1["💳 Account A<br>(new)"]
    ACC2["💳 Account B<br>(new)"]
    ACC3["💳 Account C<br>(new)"]
    KNOWN["☠️ A known<br>fraudster"]

    PHONE["📱 Phone<br>+380XX-XXX"]
    IP["🌐 IP<br>192.168.1.1"]
    DEVICE["💻 Device<br>MAC:AA:BB"]

    ACC1 -->|"USES"| PHONE
    ACC2 -->|"USES"| PHONE
    ACC3 -->|"USES"| IP
    KNOWN -->|"USES"| IP
    ACC2 -->|"USES"| DEVICE
    KNOWN -->|"USES"| DEVICE

    WARNING["⚠️ Neo4j finds that<br>accounts A, B and C are linked to a known fraudster<br>through a shared phone, IP and device<br>In SQL this is a long chain of JOINs or a recursive query"]

    class ACC1,ACC2,ACC3 warning
    class KNOWN error
    class PHONE,IP,DEVICE step
    class WARNING error
```

[Run the notebook](https://nikoriak.dev/python-fundamentals/en/06_algorithms/14_graphs/) · [Graph lab](https://nikoriak.dev/python-fundamentals/en/06_algorithms/15_graphs_lab/) · [Українська](https://nikoriak.dev/python-fundamentals/06_algorithms/diagrams/graphs/)
