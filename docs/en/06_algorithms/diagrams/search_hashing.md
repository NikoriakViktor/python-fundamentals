---
title: "Binary search and hash table diagrams: steps and collisions"
description: "Binary search drops half of the sorted data at each step. A hash table computes the hash of a key, goes straight to its slot and resolves collisions."
---

# Binary search and hash table diagrams: steps and collisions

**In short.** Binary search drops half of the sorted data at each step. A hash table computes the hash of a key and goes straight to its slot. If another key has already taken that slot, the table resolves the collision.

These diagrams go with the chapters [Searching a dispatch log in Python](../03_search_dispatcher.ipynb), [Python dictionaries, composite keys and taxi receipts](../04_hashing_dispatcher.ipynb) and [Python search algorithms: linear, binary search, hash table](../08_search_hashing.ipynb). Here you can see the three ways in which Anna looked for a trip in the log: checking every record, dividing in half, and a hash that computes the place of the key at once.

## Two experiments before the diagrams

### Two bags at shift change

Anna split the log at 19:00. The courier brought five bags, yet the two reports added up to seven.

“**How did I count two extra bags without adding a single row to the log?**”

The minutes since midnight are `[1139, 1140, 1140, 1141, 1200]`. Prepare reports from 18:00 to 19:00 and from 19:00 to 21:00. On paper circle each entry just once.

<details markdown="1">
<summary>Maksym offers one ruler for both reports</summary>

“Put it before the first receipt at seven. Where does the first shift end and the second begin?”

“I need the same boundary for both reports. Both receipts go on the right, into the second shift.”

“That’s a **half-open interval**. It includes the start and excludes the end.”

</details>

**Check yourself.** Move the boundary to 19:01. What are the two counts now?

<details markdown="1">
<summary>Check your solution</summary>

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

### An empty log with a marker in every slot

Five slots hold five face-down cards. Key 9 starts its search in slot 4.

“I can see there are zero entries. **How will the search know the key is missing if no card tells it to stop?**”

<details markdown="1">
<summary>Maksym asks Anna to write down each slot she visits</summary>

“Which digit would you write twice?”

“Four. After 4, 0, 1, 2, 3 I’ve already checked everywhere.”

“That’s a **full probe cycle**. With a step of one, we need at most as many checks as there are slots.”

</details>

**Check yourself.** Now slot 1 holds key 9. Predict how many checks it takes to find it.

<details markdown="1">
<summary>Check your solution</summary>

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


## Can we stop yet?

On their walk after the shift Anna told Maksym how she found the scarf. At the bus stop he asked her to replay one step.

“Six names in the log. I’ve read five. Can we go?”

“I nearly did. I still needed one more card. Yet I skipped half the timetable. **What did I know the second time?**”

[Try five dispatch decisions](../../interactive/flow_06_dispatch_lookup.html). Decide what you can discard before checking your reasoning.

<details markdown="1">
<summary>Maksym points at the departure board</summary>

If departures are sorted by time and the middle says 15:30, could 18:40 appear above it? Try asking the same question about passenger names.

</details>

“One time tells me about the entries around it. Names in call order give me no such guarantee.”

“That’s how you choose between linear and binary search.”

Anna tested her idea on three more problems.

| Problem | What can go | What must stay |
|---|---|---|
| Voucher worth 500 | 410, since even 120 + 410 is too much | 120, which could work with 380 |
| Three hours from `[9, 1, 8, 7]` | Subtract 9 as you move | Keep 1 and 8, then add 7 |
| Looking for 1136 in eight buckets | The other seven buckets | Full IDs 1120 and 1128 to check in bucket 0 |

**Try it.** If the rows are shuffled, will a dictionary mapping IDs to trip objects still work? What must change if it stores row positions instead?

---

## 1. Two basic search strategies

```mermaid
flowchart TD

    INPUT["Search key"]

    subgraph NAV["Strategy A: navigating through the data"]
        direction LR
        L1["Linear<br>O(n)"]
        L2["Binary<br>O(log n)"]
        L1 -->|"Improvement: sort the data"| L2
    end

    subgraph TELE["Strategy B: hashing"]
        H1["Hashing<br>O(1)"]
    end

    RESULT["Result ✓"]

    INPUT --> NAV
    INPUT --> TELE

    NAV -->|"Compare items"| RESULT
    TELE -->|"Compute the address"| RESULT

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

**Where it is used:**

- Linear: unsorted lists, small amounts of data
- Binary: sorted collections, the `bisect` module
- Hashing: `dict`, `set`. Any hashable key is found at once

---

## 2. Linear search: the O(n) algorithm

```mermaid
flowchart LR
    subgraph ARRAY["The array: [10, 42, 7, 99, 55]<br>target = 99"]
        E0["10"] --> E1["42"] --> E2["7"] --> E3["99 ✓"] --> E4["55"]
    end

    subgraph STEPS["The steps of the search"]
        S1["10 == 99? → no"]
        S2["42 == 99? → no"]
        S3["7 == 99? → no"]
        S4["99 == 99? → yes → index = 3"]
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

**Complexity:** O(n). In the worst case we check all the items

---

## 3. Binary search: "divide and conquer", O(log n)

```mermaid
flowchart TD
    START["The sorted array [2, 5, 8, 12, 16, 23, 38, 42, 56, 72, 91]<br> target = 23<br> low=0, high=10"]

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


**The mathematics of O(log n):**
```
n = 1,024 → at most 11 steps  (log₂(1024) + 1 = 11)
n = 1,000,000 → at most 20 steps
n = 1,000,000,000 → at most 30 steps
```

---

## 4. How a hash table is built

```mermaid
graph LR
    subgraph KEYS["Keys"]
        K1["'apple'"]
        K2["'banana'"]
        K3["'grape'"]
    end

    subgraph HASH["The hash function hash()"]
        HF["hash(key) % capacity<br>→ bucket index"]
    end

    subgraph TABLE["A sparse array of buckets"]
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

**Why O(1)?** We **compute** the index, we do not **search** for it. It is one jump in memory.

---

## 5. How a search works inside Python's `dict` (5 steps)

```mermaid
flowchart TD
    START["my_dict[key]"]
    
    S1["Step 1: hash_val = hash(key)"]
    S2["Step 2: idx = hash_val & mask"]
    S3{"Step 3: bucket[idx]?"}
    
    EMPTY["None (empty)"]
    MATCH["The key matches"]
    COLLISION["Another key (a collision)"]
    
    KEYERROR["KeyError or insertion"]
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

## 6. Collisions: chaining vs open addressing

```mermaid
flowchart TD

    COLLISION["A collision<br>hash('Alice') % 4 = 0<br>hash('Bob') % 4 = 0"]

    subgraph CHAIN["Chaining<br>Java, C++"]
        CB0["bucket[0]: Alice → Bob → None"]
        CB2["bucket[2]: None"]
        CB4["bucket[3]: Carol → None"]
    end

    subgraph OPEN["Open addressing<br>Python dict ✓"]
        OB0["bucket[0]: Alice"]
        OB1["bucket[1]: Bob (moved because of the collision)"]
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

**Why did Python choose open addressing?**

- There is no extra cost for the pointers of a linked list
- All the data is in one continuous array → CPU cache locality
- Pseudo-random probing spreads the items evenly

---

## 7. Hashable: the contract of `__hash__` + `__eq__`

```mermaid
graph TB
    subgraph CONTRACT["The contract of a hashable object"]
        R1["1. __hash__() → int<br>The value NEVER changes"]
        R2["2. __eq__() → bool<br>A correct comparison"]
        R3["3. The golden rule:<br>if a == b → hash(a) == hash(b), ALWAYS"]
    end

    subgraph LOOKUP["The two-step search in a dict"]
        L1["Step 1: hash(key) → find the bucket (O(1))"]
        L2["Step 2: key == found_key (through __eq__) → resolve collisions"]
        L1 --> L2
    end

    subgraph IMMUTABLE["Why immutability is critical: if a list were hashable"]
        M1["my_list = [1, 2]<br>d[my_list] = 'val'  → bucket #42"]
        M2["my_list.append(3)  → the hash has changed!"]
        M3["d[my_list]  → looks in bucket #99<br>'val' is lost forever in bucket #42 ❌"]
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

## 8. The trade-off: memory against speed

```mermaid
graph LR
    subgraph LIST["list (an array of pointers)"]
        LA["n=1000<br>~8 KB"]
        LB["Search: O(n)"]
        LC["Insertion at the end: O(1)"]
    end

    subgraph DICT["dict (a hash table)"]
        DA["n=1000<br>~36 KB (≈4.5x more)"]
        DB["Search: O(1)"]
        DC["≥1/3 of the buckets are ALWAYS empty"]
    end

    TRADEOFF["⚖️ The trade-off:<br>Memory ↑↑ → Time ↓↓"]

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

**Rehashing (rebuilding the table):**
```mermaid
flowchart LR
    A["load_factor > 0.67"] --> B["Allocate a new array<br>(capacity × 2)"]
    B --> C["Rehash ALL the items<br>(new indexes for the new size)"]
    C --> D["Iterators over the old array<br>become INVALID → RuntimeError"]

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class D warning
```

---

## 9. How to choose a search strategy

```mermaid
flowchart TD

    Q1{"Is the data sorted?"}

    Q2{"Do you need O(1) speed?"}
    Q3{"Many repeated searches?"}
    Q4{"Are the keys hashable?"}

    R1["Linear search<br>list / in<br>O(n)"]
    R2["Binary search<br>bisect<br>O(log n)"]
    R3["dict / set<br>O(1) on average"]

    Q1 -->|no| Q2
    Q1 -->|yes| Q3

    Q2 -->|no| R1
    Q2 -->|yes| Q4

    Q3 -->|no| R1
    Q3 -->|yes| R2

    Q4 -->|yes| R3
    Q4 -->|no| R2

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

## 10. Complexity compared: the full picture

```mermaid
graph TD
    subgraph COMPLEXITY["The complexity of operations"]
        direction TB

        subgraph LINEAR["🟠 Linear search (list)"]
            LS1["Search: O(n)"]
            LS2["Search in 1M items: 1,000,000 steps"]
        end

        subgraph BINARY["🟡 Binary search (bisect)"]
            BS1["Search: O(log n)"]
            BS2["Search in 1M items: ~20 steps"]
            BS3["⚠️ The condition: the data is SORTED"]
        end

        subgraph HASH["🟢 Hashing (dict/set)"]
            HS1["Search: O(1) on average"]
            HS2["Search in 1M items: ~1 step"]
            HS3["⚠️ The price: memory (sparse array)"]
            HS4["⚠️ The worst case: O(n) (mass collisions)"]
        end
    end
```

---

## 11. Python `dict`: insertion order (CPython 3.7+)

```mermaid
graph LR

    subgraph OLD["Before Python 3.6"]
        O1["Inserted:<br>'banana', 'apple', 'cherry'"]
        O2["Iteration:<br>'apple', 'cherry', 'banana'<br>(a chaotic order)"]
        O1 --> O2
    end

    subgraph NEW["Python 3.7+"]
        N1["Inserted:<br>'banana', 'apple', 'cherry'"]
        N2["Iteration:<br>'banana', 'apple', 'cherry'<br>(the order is kept ✓)"]
        N1 --> N2
    end

    subgraph HOW["How it works (Compact Dict)"]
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

## 12. Real uses

```mermaid
graph TD
    ROOT["Search and hashing<br>in the real world"]

    ROOT --> BINARY["Binary search"]
    ROOT --> HASH["Hash tables"]
    ROOT --> LINEAR["Linear search"]
    ROOT --> COMBO["Combinations"]

    BINARY --> B1["bisect"]
    BINARY --> B2["Sorted databases"]
    BINARY --> B3["git bisect"]
    BINARY --> B4["BST"]

    HASH --> H1["dict / set"]
    HASH --> H2["Cache"]
    HASH --> H3["Search index"]
    HASH --> H4["LRU"]
    HASH --> H5["DNS"]
    HASH --> H6["NLP frequencies"]

    LINEAR --> L1["grep"]
    LINEAR --> L2["filter / find"]
    LINEAR --> L3["substring"]
    LINEAR --> L4["small data"]

    COMBO --> C1["hash + binary"]
    COMBO --> C2["LRU = dict + list"]
    COMBO --> C3["autocomplete"]
      
```

[Run the notebook](https://nikoriak.dev/python-fundamentals/en/06_algorithms/08_search_hashing/) · [Українська](https://nikoriak.dev/python-fundamentals/06_algorithms/diagrams/search_hashing/)
