---
title: "Sorting algorithm diagrams: how each one works"
description: "Each diagram shows one algorithm step by step: bubble, selection, insertion, merge, heap and quick sort, and Timsort. Then steps and stability are compared."
---

# Sorting algorithm diagrams: how each one works

**In short.** Each diagram shows one algorithm step by step: bubble, selection, insertion, merge, heap and quick sort, and Timsort. At the end we compare the number of steps and stability.

These diagrams go with the chapter [Python sorting algorithms: bubble, merge, quick, Timsort](../10_sorting.ipynb) and with the lab [Sorting taxi trips in Python and SQL](../11_sorting_lab.ipynb). Each diagram shows how one algorithm puts a short list in order, step by step. They are the same seven sorts that Anna wrote and measured for Iryna's evening report.

## Three tickets on an envelope

At 18:47 Maksym held the envelope with his coffee invitation still while Anna wrote **M O L** on it. Marta ordered first, then Oleh, then Lesia. Only Lesia’s order was urgent.

“One swap will put Lesia first,” Anna said.

| Step | First | Second | Third |
| --- | --- | --- | --- |
| Before | Marta · 1 | Oleh · 1 | Lesia · 0 |
| Swap first and third | Lesia · 0 | Oleh · 1 | Marta · 1 |

“**Oleh didn’t move at all. How did he get ahead of Marta?**” Anna tried the swap again.

<details markdown="1">
<summary>Maksym’s hint</summary>

Cover Lesia’s name in both rows. Read the remaining names from left to right. Now lift Lesia’s ticket out and slide **both** regular tickets to the right instead of swapping.

</details>

<details markdown="1">
<summary>What order did Anna get?</summary>

“Lesia, Marta, Oleh. Oleh stayed put during the swap, but Marta jumped over him. I need to preserve **who comes before whom**, even when their positions change.”

“That’s **sort stability**,” Maksym said. “Records with equal keys keep the order they had when they entered the algorithm.”

</details>

### Your shift at the pizza oven

Two couriers can take one pizza each. The board is already sorted by house number. Each row holds the pizza name, priority and arrival number. Priority `0` means urgent. The screen shows `[("Funghi", 1, 8), ("Diavola", 0, 9), ("Margherita", 1, 7)]`.

Anna wrote her prediction on the back of the envelope. Write yours. Which pizza stays behind if you sort by priority alone? Which one should stay behind under Iryna’s rule? Find a key that picks the right pair in any display order.

<details markdown="1">
<summary>Check both predictions</summary>

Priority alone leaves Margherita behind. Iryna’s rule leaves Funghi because order 7 came before 8. The arrival number restores that order even after a change of view.

```python
from itertools import permutations

pizzas = [("Funghi", 1, 8), ("Diavola", 0, 9), ("Margherita", 1, 7)]
by_priority = sorted(pizzas, key=lambda row: row[1])
assert by_priority[-1][0] == "Margherita"
for view in permutations(pizzas):
    ranked = sorted(view, key=lambda row: (row[1], row[2]))
    assert [name for name, _, _ in ranked] == ["Diavola", "Margherita", "Funghi"]
print(ranked[-1][0])
```

</details>


---

## 1. Bubble Sort: the "bubbles" float up

```mermaid
graph LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph Pass1["Pass 1: 8 'floats up' to the end"]
        A1["5"] --> B1["2"] --> C1["1"] --> D1["8"] --> E1["4"]
        A2["2"] --> B2["1"] --> C2["5"] --> D2["4"] --> E2["8"]
    end

    subgraph Pass2["Pass 2: 5 takes its place"]
        A3["1"] --> B3["2"] --> C3["4"] --> D3["5"] --> E3["8"]
    end

    subgraph Pass3["Pass 3: the final list"]
        A4["1"] --> B4["2"] --> C4["4"] --> D4["5"] --> E4["8"]
    end

    class A1,B1,C1,D1,E1 step
    class A2,B2,C2,D2 step
    class E2 success
    class A3,B3,C3,D3 step
    class E3,D4,E4 success
    class A4,B4,C4 success
```

**The main problem:** each swap means 2 writes to memory (through Python tuple unpacking). For $n=10^4$ there can be up to $5 \cdot 10^7$ swaps → **not suitable for production**.

---

## 2. Selection Sort: at most n-1 swaps

```mermaid
graph LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph Step1["Step 1: min=3, swap(0,2)"]
        s1_12["12"] -.->|swap| s1_3["3"]
        s1_8["8"] 
        s1_20["20"]
        s1_11["11"]
    end

    subgraph Step2["Step 2: min=8, already in place"]
        s2_3["3 ✓"] 
        s2_8["8"] 
        s2_12["12"]
        s2_20["20"]
        s2_11["11"]
    end

    subgraph Step3["Step 3: min=11, swap(2,4)"]
        s3_3["3 ✓"]
        s3_8["8 ✓"]
        s3_12["12"] -.->|swap| s3_11["11"]
        s3_20["20"]
    end

    subgraph Result["Step 4: swap(3,4), the result: [3, 8, 11, 12, 20]"]
        r1["3 ✓"] --> r2["8 ✓"] --> r3["11 ✓"] --> r4["12 ✓"] --> r5["20 ✓"]
    end

    class s1_12,s1_8,s1_20,s1_11 step
    class s1_3 warning
    class s2_3,s2_8 success
    class s2_12,s2_20,s2_11 step
    class s3_3,s3_8 success
    class s3_12,s3_11 warning
    class s3_20 step
    class r1,r2,r3,r4,r5 success
```

**Advantages:** very few swaps, at most $n-1$ for any input. This is useful when a **swap is expensive** (for example, when large objects are written to a disk).

---

## 3. Insertion Sort: like cards in your hand

```mermaid
graph TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph Start["The start: [9, 1, 15, 28, 6]"]
        i0["9 | 1 · 15 · 28 · 6"]
    end

    subgraph Step1["i=1: current=1, 1 < 9 → shift 9 to the right"]
        i1["→ [1, 9, 15, 28, 6]"]
    end

    subgraph Step2["i=2: current=15, 15 > 9 → already in place"]
        i2["→ [1, 9, 15, 28, 6]"]
    end

    subgraph Step3["i=3: current=28, 28 > 15 → already in place"]
        i3["→ [1, 9, 15, 28, 6]"]
    end

    subgraph Step4["i=4: current=6, shift 28→15→9→stop"]
        i4["→ [1, 6, 9, 15, 28]"]
    end

    Start --> Step1 --> Step2 --> Step3 --> Step4
```

**The main advantage:** the `while` loop stops at once on sorted parts → $O(n)$ for almost sorted data. This is why Timsort uses it for short runs.

---

## 4. Merge Sort: the recursion tree

```mermaid
graph TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    A["[120, 45, 68, 250, 176]"]
    B["[120, 45]"]
    C["[68, 250, 176]"]
    D["[120]"]
    E["[45]"]
    F["[68]"]
    G["[250, 176]"]
    H["[250]"]
    I["[176]"]

    M1["MERGE → [45, 120]"]
    M2["MERGE → [176, 250]"]
    M3["MERGE → [68, 176, 250]"]
    M4["MERGE → [45, 68, 120, 176, 250]"]

    A -->|"DIVIDE mid=2"| B
    A -->|"DIVIDE mid=2"| C
    B --> D
    B --> E
    C --> F
    C --> G
    G --> H
    G --> I

    D --> M1
    E --> M1
    H --> M2
    I --> M2
    F --> M3
    M2 --> M3
    M1 --> M4
    M3 --> M4

    class A,B,C step
    class D,E,F,H,I warning
    class M1,M2,M3,M4 success
    class G step
```

**Complexity:** $\log_2 n$ levels × $O(n)$ to merge each level = $O(n \log n)$.  
**The problem:** each `MERGE` allocates a new array → $O(n)$ memory → cache pressure.

---

## 5. Heap Sort: a max-heap in a flat array

```mermaid
graph TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph MaxHeap["Max-Heap: [51, 35, 43, 8, 12]"]
        R["51<br/>idx=0 (the root)"]
        L["35<br/>idx=1"]
        Ri["43<br/>idx=2"]
        LL["8<br/>idx=3"]
        LR["12<br/>idx=4"]

        R --> L
        R --> Ri
        L --> LL
        L --> LR
    end

    subgraph Formulas["Index formulas"]
        F1["left = 2*i + 1"]
        F2["right = 2*i + 2"]
        F3["parent = (i-1) // 2"]
    end

    subgraph Phase2["Phase 2: take out the maximum"]
        P1["swap(0, last) → 51 goes to the end"]
        P2["heapify → 43 becomes the root"]
        P3["swap(0, last-1) → 43 goes to its place"]
        P4["... n times → sorted!"]
        P1 --> P2 --> P3 --> P4
    end

    class R error
    class L,Ri step
    class LL,LR success
    class F1,F2,F3 decision
```

**Why it is slower than Quicksort:** the indexes `2i+1` and `2i+2` are **jumps** around the array. For large $n$ these jumps leave the L1/L2 cache → a cache miss → an access to RAM → a delay of 100+ ns.

---

## 6. Quick Sort: partition and recursion

```mermaid
graph TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph Partition["Partition(pivot=18): [22, 5, 1, 18, 99]"]
        direction LR
        I["i→"] ~~~ J["←j"]
        A1["22"] ~~~ A2["5"] ~~~ A3["1"] ~~~ A4["18*"] ~~~ A5["99"]
        B1["After the partition:"] ~~~ B2["[5, 1, 18, 22, 99]"]
    end

    subgraph Recurse["Recursion"]
        L["[5, 1]<br/>pivot=1"] --> LL["[1, 5] ✓"]
        R["[22, 99]<br/>pivot=99"] --> RR["[22, 99] ✓"]
    end

    subgraph Final["The result"]
        F["[1, 5, 18, 22, 99] ✓"]
    end

    Partition --> Recurse --> Final

    class A4 error
    class B2 decision
```

**Why it is the fastest:** the partition step goes through the array **in a straight line** with two pointers → one CPU cache line of 64 bytes = 16 int32 numbers is loaded in 1 request to RAM, and the next 15 operations are free, straight from the cache!

---

## 7. Timsort: a hybrid architecture

```mermaid
graph LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    INPUT["Real data<br/>[3,5,8,2,4,9,1,7,6]"]

    subgraph Scan["Step 1: Find the runs"]
        R1["run1: [3,5,8]<br/>already sorted!"]
        R2["run2: [2,4,9]<br/>already sorted!"]
        R3["run3: [1,7,6]<br/>≥ MIN_RUN?"]
    end

    subgraph InsSort["Step 2: Insertion Sort for short runs"]
        IS["[1,6,7] ← O(n) without recursion!"]
    end

    subgraph MergePhase["Step 3: Merge the runs in pairs"]
        M1["Merge([3,5,8],[2,4,9])<br/>→ [2,3,4,5,8,9]"]
        M2["Merge([2,3,4,5,8,9],[1,6,7])<br/>→ [1,2,3,4,5,6,7,8,9]"]
    end

    INPUT --> Scan
    R1 --> M1
    R2 --> M1
    R3 --> InsSort --> M2
    M1 --> M2

    class INPUT decision
    class R1,R2,R3 step
    class IS warning
    class M1,M2 success
```

**Stable + O(n) for almost sorted data** = an ideal choice for a general-purpose language.

---

## 8. The memory hierarchy and cache locality

```mermaid
graph TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    REG["CPU Registers<br/>~0.25 ns · 1x<br/>≈ 64 bits"]
    L1["L1 Cache<br/>~1 ns · 4x<br/>32 KB"]
    L2["L2 Cache<br/>~5 ns · 20x<br/>256 KB"]
    L3["L3 Cache<br/>~20 ns · 80x<br/>8 MB"]
    RAM["RAM (DRAM)<br/>~100 ns · 400x<br/>16+ GB"]
    SSD["NVMe SSD<br/>~100 µs · 400,000x<br/>TB"]

    REG --> L1 --> L2 --> L3 --> RAM --> SSD

    class REG,L1 success
    class L2,L3 step
    class RAM warning
    class SSD error
```

**Conclusion:** an algorithm that reads **in sequence** (the partition step of Quicksort, Insertion Sort) almost always stays in the L1/L2 cache. An algorithm that "jumps" (Heap Sort, some merge operations) has constant cache misses → accesses to RAM → 400x slower than a register!

---

## 9. Big-O compared: the number of steps for different n

```mermaid
xychart-beta
    title "Steps of the algorithms by n"
    x-axis ["n=10", "n=100", "n=1000", "n=10000"]
    y-axis "Steps (relative)" 0 --> 100000000
    bar [100, 10000, 1000000, 100000000]
    bar [33, 664, 9966, 132877]
    bar [10, 100, 1000, 10000]
```

| n | $O(n^2)$ | $O(n \log n)$ | $O(n)$ |
|---|---------|--------------|--------|
| 100 | 10,000 | 664 | 100 |
| 1,000 | 1,000,000 | 9,966 | 1,000 |
| 10,000 | 100,000,000 | 132,877 | 10,000 |
| 1,000,000 | 10¹² | 19,931,568 | 1,000,000 |

For $n=10^6$: $O(n^2)$ = **10¹² operations** ≈ **several days**. $O(n \log n)$ ≈ **a fraction of a second**.

---

## 10. How to choose a sorting algorithm

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    START["You need to sort data"] --> Q1{"Language / level?"}

    Q1 -->|"Python"| PYTHON["list.sort() or sorted()<br/>Timsort, always!"]
    Q1 -->|"C / system level"| Q2{"A guarantee of O(n log n)?"}

    Q2 -->|"Needed"| Q3{"Is memory limited?"}
    Q2 -->|"Not needed"| QS["Quick Sort<br/>The fastest in practice"]

    Q3 -->|"O(1)"| HS["Heap Sort<br/>sort() in the Linux kernel, embedded"]
    Q3 -->|"O(n)"| MS["Merge Sort<br/>External sorting"]

    Q1 -->|"A special case"| Q4{"What kind of data?"}
    Q4 -->|"Linked List"| MS2["Merge Sort<br/>O(1) memory: only the pointers change"]
    Q4 -->|"A small array < 20"| IS["Insertion Sort<br/>No overhead"]
    Q4 -->|"Almost sorted"| TS["Timsort / Insertion Sort<br/>O(n) best case"]

    class START decision
    class Q1,Q2,Q3,Q4 decision
    class PYTHON,QS,HS,MS,MS2,IS,TS success
```

---

## 11. Stable vs unstable sorting: what it changes in practice

```mermaid
graph LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph Input["Input: logs sorted by time"]
        D1["500 | 10:00 | 'first 500'"]
        D2["200 | 10:05 | 'ok'"]
        D3["500 | 10:10 | 'second 500'"]
        D4["404 | 10:15 | 'not found'"]
    end

    subgraph StableSort["Stable (Timsort): sorted by code"]
        S1["200 | 10:05"]
        S2["404 | 10:15"]
        S3["500 | 10:00 ← first!"]
        S4["500 | 10:10 ← second!"]
        S5["The time order is kept ✓"]
    end

    subgraph UnstableSort["Unstable (Quick Sort): a possible result"]
        U1["200 | 10:05"]
        U2["404 | 10:15"]
        U3["500 | 10:10 ← may be first!"]
        U4["500 | 10:00 ← may be second!"]
        U5["The time order is NOT guaranteed ✗"]
    end

    Input --> StableSort
    Input --> UnstableSort

    class S1,S2,S3,S4 success
    class S5 success
    class U1,U2,U3,U4 error
    class U5 error
    class D1,D2,D3,D4 step
```

**The rule:** if you sort objects by **several keys, one after another**, always use a stable algorithm or a `key=` that returns a tuple.

[Run the notebook](https://nikoriak.dev/python-fundamentals/en/06_algorithms/10_sorting/) · [Українська](https://nikoriak.dev/python-fundamentals/06_algorithms/diagrams/sorting/)
