---
title: "Binary tree diagrams: traversals, BST and balance"
description: "In a search tree smaller values lie to the left and larger ones to the right, so an in-order traversal gives a sorted list. A balanced tree is about log n high."
---

# Binary tree diagrams: traversals, BST and balance

**In short.** In a search tree smaller values lie to the left and larger ones to the right, so an in-order traversal gives a sorted list. A balanced tree has a height of about `log n`, and a degenerate one turns into a chain.

These diagrams go with the chapter [Binary search tree in Python: insert, search, traversal](../12_trees.ipynb) and with the lab [Binary trees in Python, from common ancestors to a reliable backup](../13_trees_lab.ipynb). Here you can see how a binary search tree (BST) answers Iryna's question about a range of order numbers, and why sorted numbers turn the tree into a long chain.

## The receipt that never existed

Anna showed Maksym the second till’s log. It contained 101, 102, 104, 105, 106 and 107. Iryna needed receipts **103 through 105 inclusive**.

“I’ll find 103 first and print the rest in order.”

The right position under 102 was empty. Anna reached for the printer switch.

“**I proved there’s no 103. Why did I decide the entire range was empty? Where should I have left myself a way back?**”

| Card | Left | Right |
| --- | --- | --- |
| 104 | 102 | 106 |
| 102 | 101 | empty |
| 106 | 105 | 107 |

<details markdown="1">
<summary>Maksym keeps a finger on 104</summary>

“You went left to check smaller numbers. When you come back to my finger, can you print this receipt? Which number in the right branch could still qualify?”

</details>

<details markdown="1">
<summary>Compare your route with Anna’s</summary>

“From 102 I go back to 104 and print it. At 106 I turn left to 105. I can skip 101 and 107. I need every existing number between the limits, even if the limits themselves are missing.”

“That’s a **range query** with branch pruning. The recursive call remembers where to resume.”

</details>

**Your shift.** Predict the results for 103–103, 104–104 and 106–109. Then add 103 to the tree. Where does it belong?

<details markdown="1">
<summary>Check the code</summary>

```python
links = {104: (102, 106), 102: (101, None), 106: (105, 107)}

def tickets(node, low, high):
    if node is None:
        return
    left, right = links.get(node, (None, None))
    if low < node:
        yield from tickets(left, low, high)
    if low <= node <= high:
        yield node
    if node < high:
        yield from tickets(right, low, high)

assert list(tickets(104, 103, 105)) == [104, 105]
assert list(tickets(104, 103, 103)) == []
assert list(tickets(104, 104, 104)) == [104]
assert list(tickets(104, 106, 109)) == [106, 107]
links[102] = (101, 103)
assert list(tickets(104, 103, 105)) == [103, 104, 105]
print(list(tickets(104, 103, 105)))
```

</details>

On the back of the envelope, beside “Coffee at seven?”, Maksym drew a little arrow from 102 back to 104.

“What’s that for?”

“So you remember where to come back to.”

Anna added a second arrow. It pointed to the table by the window.


---

## 1. A binary tree: terms and structure

```mermaid
graph TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    R["4<br>Root · Depth 0"]
    L["2<br>Internal node · Depth 1"]
    Ri["6<br>Internal node · Depth 1"]
    LL["1<br>Leaf · Depth 2"]
    LR["3<br>Leaf · Depth 2"]
    RL["5<br>Leaf · Depth 2"]
    RR["7<br>Leaf · Depth 2"]

    T1["Height = 2 · Height = max depth (we count the links)"]
    T2["A leaf: left=None, right=None"]
    T3["A node: value + left + right"]

    R --> L & Ri
    L --> LL & LR
    Ri --> RL & RR

    class R warning
    class L,Ri step
    class LL,LR,RL,RR success
    class T1,T2,T3 decision
```

**The BST rule (its invariant):** left subtree < node < right subtree, and this holds globally, for the whole tree!

---

## 2. The BST invariant: local vs global

```mermaid
graph TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph VALID["A valid BST"]
        V10["10"] --> V5["5"] & V15["15"]
        V5 --> V3["3"] & V7["7"]
    end

    subgraph INVALID["An invalid BST: locally OK, globally NOT"]
        I10["10"] --> I5["5"] & I15["15"]
        I5 --> I3["3"] & I12["12: a violation!<br>12 > 10, but it is in the left subtree"]
    end

    TRAP["A common trap:<br>node.left &lt; node &lt; node.right is not enough!<br>Pass min/max down in the recursion"]

    class V10,V5,V15,V3,V7 success
    class I10,I5,I15,I3 step
    class I12 error
    class TRAP warning
```

---

## 3. Three kinds of DFS: pre-order, in-order, post-order

```mermaid
graph TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph TREE["The tree [4, 2, 6, 1, 3, 5, 7]"]
        R2["4"] --> L2["2"] & RI2["6"]
        L2 --> LL2["1"] & LR2["3"]
        RI2 --> RL2["5"] & RR2["7"]
    end

    PRE["Pre-order: Root → Left → Right<br>4 2 1 3 6 5 7<br>Used for: copying, serialization"]
    IN["In-order: Left → Root → Right<br>1 2 3 4 5 6 7, always sorted!<br>Used for: sorted keys from a BST"]
    POST["Post-order: Left → Right → Root<br>1 3 2 5 7 6 4<br>Used for: deleting, folder sizes"]

    TREE --> PRE & IN & POST

    class R2,L2,RI2,LL2,LR2,RL2,RR2 step
    class IN success
    class POST warning
    class PRE decision
```

---

## 4. BFS vs DFS: a queue against a stack

```mermaid
graph LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    CHOICE["Which strategy?"]

    subgraph DFS["DFS: a stack, LIFO"]
        DS1["Push the right child first,<br>then the left one"]
        DS2["LIFO → the left child is processed first"]
        DS3["Order: 4 2 1 3 6 5 7<br>Pre-order"]
        DS1 --> DS2 --> DS3
    end

    subgraph BFS["BFS: a queue, FIFO"]
        BQ1["Add the left child, then the right one"]
        BQ2["FIFO → process in the order of insertion"]
        BQ3["Order: 4 2 6 1 3 5 7<br>level by level"]
        BQ1 --> BQ2 --> BQ3
    end

    CHOICE -->|"depth / Stack"| DFS
    CHOICE -->|"breadth / Queue"| BFS

    class CHOICE warning
    class DS1,DS2,DS3 decision
    class BQ1,BQ2,BQ3 success
```

---

## 5. BFS step by step: a queue (FIFO)

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    S0["Queue = [4]"]
    S1["Take out 4 → add 2, 6<br>Queue = [2, 6]"]
    S2["Take out 2 → add 1, 3<br>Queue = [6, 1, 3]"]
    S3["Take out 6 → add 5, 7<br>Queue = [1, 3, 5, 7]"]
    S4["The nodes 1 3 5 7 are leaves<br>the queue becomes empty"]
    S5["Result: 4 2 6 1 3 5 7"]

    BAD["list.pop(0) → O(n), items shift in memory<br>The whole algorithm slows down to O(n²)!"]
    GOOD["deque.popleft() → O(1)<br>Always use a deque!"]

    S0 --> S1 --> S2 --> S3 --> S4 --> S5
    S5 --> BAD
    S5 --> GOOD

    class S0,S1,S2,S3,S4 step
    class S5,GOOD success
    class BAD error
```

---

## 6. Pre-order DFS step by step: a stack (LIFO)

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    D0["Stack = [4]"]
    D1["pop 4 → push right=6, left=2<br>Stack = [6, 2]: 2 is on top!"]
    D2["pop 2 → push right=3, left=1<br>Stack = [6, 3, 1]"]
    D3["pop 1: a leaf<br>Stack = [6, 3]"]
    D4["pop 3: a leaf<br>Stack = [6]"]
    D5["pop 6 → push right=7, left=5<br>Stack = [7, 5]"]
    D6["pop 5, pop 7: leaves<br>Stack = []"]
    D7["Result: 4 2 1 3 6 5 7"]
    KEY["Push the right child FIRST<br>→ the left one is on top (LIFO) → it is processed first"]

    D0 --> D1 --> D2 --> D3 --> D4 --> D5 --> D6 --> D7
    D7 --> KEY

    class D0,D1,D2,D3,D4,D5,D6 step
    class D7 success
    class KEY warning
```

---

## 7. Recursion vs iteration: where the state is kept

```mermaid
graph LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph RECURSIVE["Recursion"]
        RC1["State → the system call stack"]
        RC2["Limit: ~1000 frames"]
        RC3["A deep tree → RecursionError"]
        RC1 --> RC2 --> RC3
    end

    subgraph ITERATIVE["Iteration with an explicit stack"]
        IT1["State → an explicit list in the heap memory"]
        IT2["Heap memory: limited only by RAM"]
        IT3["Any depth is safe"]
        IT1 --> IT2 --> IT3
    end

    NOTE["BFS is written ONLY as a loop<br>the system has no ready-made queue like the call stack"]

    class RC1,RC2 step
    class RC3 error
    class IT1,IT2,IT3 success
    class NOTE warning
```

---

## 8. A balanced tree vs a degenerate one

```mermaid
graph TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph BALANCED["A balanced BST: insertion in random order"]
        B5["5"] --> B3["3"] & B7["7"]
        B3 --> B1["1"] & B4["4"]
        B7 --> B6["6"] & B8["8"]
        BH["Height = ⌊log₂ 7⌋ = 2<br>Search: O(log n)"]
    end

    subgraph SKEWED["A degenerate BST: insertion of 1 2 3 4 5"]
        S1["1"] --> S2["2"] --> S3["3"] --> S4["4"] --> S5["5"]
        SH["Height = n - 1 = 4<br>Search: O(n), slow!"]
    end

    FIX["The solution: AVL or red-black trees<br>automatic rotations → a guaranteed O(log n)"]

    class B5,B3,B7,B1,B4,B6,B8 success
    class BH success
    class S1,S2,S3,S4,S5 error
    class SH error
    class FIX warning
```

---

## 9. A BST vs a hash table

```mermaid
graph TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph HASH["dict / set: a hash table"]
        H1["Exact search: O(1)"]
        H2["Insertion: O(1)"]
        H3["Range query: O(n)<br>a scan of all the keys"]
        H4["Sorted iteration: O(n log n)"]
        H5["Min / Max: O(n)"]
    end

    subgraph BST_BOX["BST: balanced"]
        B1["Exact search: O(log n)"]
        B2["Insertion: O(log n)"]
        B3["Range query: O(log n + k)"]
        B4["Sorted iteration: O(n)<br>In-order traversal"]
        B5["Min / Max: O(log n)<br>the leftmost / rightmost node"]
    end

    RULE["Exact search, caching → dict/set<br>Ranges, order, min/max → BST"]

    class H1,H2 success
    class H3,H4,H5 error
    class B1,B2 decision
    class B3,B4,B5 success
    class RULE warning
```

---

## 10. How to choose a traversal

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    Q1{"What is the task?"}

    Q1 -->|"the shortest path<br>or a level-by-level traversal"| BFS_ANS["BFS<br>collections.deque<br>O(n) time · O(w) memory"]

    Q1 -->|"a depth-first traversal"| Q2{"In what order are nodes processed?"}

    Q2 -->|"the parent before its children<br>copying, serialization"| PRE_ANS["Pre-order DFS<br>Root → Left → Right"]

    Q2 -->|"sorted data from a BST"| IN_ANS["In-order DFS<br>Left → Root → Right"]

    Q2 -->|"the parent after its children<br>deleting, sizes"| POST_ANS["Post-order DFS<br>Left → Right → Root"]

    PRE_ANS & IN_ANS & POST_ANS --> Q3{"Depth > 1000<br>or unknown?"}

    Q3 -->|"yes"| ITER["An iterative version<br>an explicit list as a stack"]
    Q3 -->|"no"| RECUR["A recursive version<br>shorter code"]

    class Q1,Q2,Q3 decision
    class BFS_ANS,IN_ANS success
    class PRE_ANS,POST_ANS,RECUR step
    class ITER warning
```

---

## 11. Serializing a tree with pre-order

```mermaid
flowchart LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph ORIG["The original tree"]
        T4["4"] --> T2["2"] & T6["6"]
        T2 --> T1["1"] & T3["3"]
        T6 --> T5["5"] & T7["7"]
    end

    SER["Pre-order serialization<br>None → '#'"]

    STR["'4,2,1,#,#,3,#,#,6,5,#,#,7,#,#'<br># = an empty node"]

    DES["Deserialization<br>iter() + recursion"]

    subgraph REST["The restored tree"]
        R4["4"] --> R2["2"] & R6["6"]
        R2 --> R1["1"] & R3["3"]
        R6 --> R5["5"] & R7["7"]
    end

    ORIG --> SER --> STR --> DES --> REST

    class T4,T2,T6,T1,T3,T5,T7 step
    class SER,DES warning
    class STR decision
    class R4,R2,R6,R1,R3,R5,R7 success
```

---

## 12. Real uses of trees

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    ROOT["Trees in the real world"]

    ROOT --> FS["File system"]
    ROOT --> DOM["HTML DOM"]
    ROOT --> DB["Databases"]
    ROOT --> COMP["Compilers"]
    ROOT --> SEARCH["Search engines"]

    FS --> FS1["A directory = an internal node"]
    FS --> FS2["A file = a leaf"]
    FS --> FS3["du, find -depth = Post-order DFS"]

    DOM --> DOM1["html = the root"]
    DOM --> DOM2["commonAncestorContainer = LCA"]
    DOM --> DOM3["querySelector = DFS"]

    DB --> DB1["B-tree indexes in PostgreSQL / MySQL"]
    DB --> DB2["O(log n) among billions of rows"]
    DB --> DB3["A node = hundreds of children"]

    COMP --> COMP1["AST: an abstract syntax tree"]
    COMP --> COMP2["2+3×4 → post-order evaluation"]

    SEARCH --> SR1["Trie: autocomplete"]
    SEARCH --> SR2["Prefix search O(L)"]

    class ROOT warning
    class FS,DOM,DB,COMP,SEARCH decision
    class FS1,FS2,DOM1,COMP1,SR1,DB1 step
    class FS3,DOM2,DOM3,DB2,DB3,COMP2,SR2 success
```

[Run the notebook](https://nikoriak.dev/python-fundamentals/en/06_algorithms/12_trees/) · [Українська](https://nikoriak.dev/python-fundamentals/06_algorithms/diagrams/trees/)
