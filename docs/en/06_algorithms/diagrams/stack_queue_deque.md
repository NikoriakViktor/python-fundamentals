---
title: "Stack vs queue diagram: LIFO and FIFO"
description: "A stack serves the last item that came (LIFO), a queue serves the first (FIFO), and a deque works at both ends. For a queue in Python use deque.popleft()."
---

# Stack vs queue diagram: LIFO and FIFO

### The third call

“Two rows on the tablet. I’ll use `maxlen=2`,” Anna decided.

Calls 41, 42 and 43 came in. The screen showed 42 and 43. No car had left yet.

“**Did I hide 41 or delete it? How do I tell when the screen looks the same either way?**”

<details markdown="1">
<summary>Maksym suggests a single test</summary>

“Suppose a car becomes available. Which number will `popleft()` return?”

“42. So I’ve already lost 41! I need to keep every request and select two rows separately for the screen.”

“When a **bounded deque** is full, appending on the right evicts an entry on the left.”

</details>

**Your shift.** Calls 51, 52 and 53 arrive. Show the two newest calls, then send a car to the person waiting longest. Predict all three numbers in output order.

<details markdown="1">
<summary>Check your code</summary>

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

**In short.** A stack serves the last item that came (LIFO), a queue serves the first one (FIFO), and a deque works at both ends. For a queue in Python use `deque.popleft()`, not `list.pop(0)`.

These diagrams go with the chapter [Python stack and queue: `list`, `deque` and `queue.Queue`](../07_stack_queue_deque.ipynb). Anna comes back to them when she has to decide which of the waiting orders to serve next: the last one (a stack), the first one (a queue) or one from either end (a deque).


The Mermaid diagrams below show how data moves through stacks, queues and double-ended queues.

---

## 1. Stack (LIFO): the "interruption" flow

```mermaid
flowchart TB
    subgraph stack["🗂 Stack (LIFO: Last-In, First-Out)"]
        direction TB
        T3["[TOP] Task C: URGENT 🔴"]
        T2["      Task B: fix a bug"]
        T1["[BOT] Task A: write tests"]
    end

    PUSH["append(item)"] -->|"O(1): add on top"| T3
    T3 -->|"O(1): take from the top"| POP["pop() → Task C"]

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

## 2. Queue (FIFO): the "fairness" flow

```mermaid
flowchart LR
    IN["append(item)<br>O(1)"]

    subgraph queue["🚶 Queue (FIFO: First-In, First-Out)"]
        direction LR
        R1["Request-001<br>(the oldest)"]
        R2["Request-002"]
        R3["Request-003"]
        R4["Request-004<br>(the newest)"]
        R1 --- R2 --- R3 --- R4
    end

    OUT["popleft()<br>O(1) → Request-001"]

    IN -->|"ENQUEUE<br>(at the end)"| R4
    R1 -->|"DEQUEUE<br>(from the front)"| OUT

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

## 3. How a list slows down when you use it as a queue

```mermaid
flowchart LR
    subgraph before["The list before pop(0): 1M items"]
        direction LR
        E0["[0]<br>First"]:::warning
        E1["[1]"]
        E2["[2]"]
        EN["...<br>[999999]"]
        E0 --- E1 --- E2 --- EN
    end

    subgraph after["After pop(0): 999999 items have to shift!"]
        direction LR
        A0["[0]<br>← shift"]
        A1["[1]<br>← shift"]
        AN["...<br>← shift"]
        A0 --- A1 --- AN
    end

    before -->|"❌ O(n): all the items shift"| after

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class before,after error
    class A0,A1,AN,E1,E2,EN step
```

### The solution: `deque.popleft()`, O(1)

```mermaid
flowchart LR
    subgraph deque_mem["deque: doubly-linked list"]
        direction LR
        HEAD["HEAD<br>pointer"]
        N1["Node<br>First<br>⟷"]:::warning
        N2["Node<br>..."]
        N3["Node<br>Last"]
        TAIL["TAIL<br>pointer"]
        HEAD -->|ptr| N1
        N1 -->|next| N2
        N2 -->|next| N3
        N3 -->|ptr| TAIL
    end

    OUT["popleft()<br>→ First"]

    N1 -->|"✅ only the HEAD ptr changes<br>O(1)"| OUT

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class OUT success
```

---

## 4. Deque: a flow in two directions

```mermaid
flowchart LR
    AL["appendleft(x)<br>O(1)"] -->|"← left end"| LEFT

    subgraph deque["🃏 deque (Double-Ended Queue)"]
        direction LR
        LEFT["[LEFT]<br>elem_1"]
        E2["elem_2"]
        E3["elem_3"]
        RIGHT["[RIGHT]<br>elem_N"]
        LEFT --- E2 --- E3 --- RIGHT
    end

    RIGHT -->|"right end →"| AR["append(x)<br>O(1)"]
    LEFT  -->|"← left end"| PL["popleft()<br>O(1)"]
    RIGHT -->|"right end →"| PR["pop()<br>O(1)"]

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
    subgraph full["A full buffer (maxlen=5)"]
        direction LR
        B1["log_1<br>(the oldest)"]:::error
        B2["log_2"]
        B3["log_3"]
        B4["log_4"]
        B5["log_5<br>(the newest)"]
        B1 --- B2 --- B3 --- B4 --- B5
    end

    NEW["append(log_6)"]

    subgraph after["After append(log_6)"]
        direction LR
        C2["log_2"]
        C3["log_3"]
        C4["log_4"]
        C5["log_5"]
        C6["log_6<br>(new)"]:::success
        C2 --- C3 --- C4 --- C5 --- C6
    end

    full -->|"log_1 is removed<br>automatically ✅ O(1)"| after
    NEW --> after

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
```

---

## 6. The call stack: the recursion fact(3)

```mermaid
sequenceDiagram
    participant Main
    participant fact3 as fact(3)
    participant fact2 as fact(2)
    participant fact1 as fact(1)

    Main->>fact3: call fact(3)
    Note over fact3: PUSH frame: n=3
    fact3->>fact2: call fact(2)
    Note over fact2: PUSH frame: n=2
    fact2->>fact1: call fact(1)
    Note over fact1: PUSH frame: n=1 (BASE CASE)
    fact1-->>fact2: return 1
    Note over fact2: POP frame → n=2, result=2*1=2
    fact2-->>fact3: return 2
    Note over fact3: POP frame → n=3, result=3*2=6
    fact3-->>Main: return 6
```

---

## 7. DFS vs BFS: the order of the traversal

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

    subgraph DFS_order["DFS (Stack/LIFO): going deep"]
        direction LR
        D1(("1<br>A")):::warning --- D2(("2<br>B")):::warning --- D3(("3<br>D")):::warning --- D4(("4<br>E")):::warning --- D5(("5<br>C")):::warning --- D6(("6<br>F")):::warning --- D7(("7<br>G")):::warning
    end

    subgraph BFS_order["BFS (Queue/FIFO): level by level"]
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

## 8. A comparison chart: list vs deque vs queue.Queue

```mermaid
quadrantChart
    title Data structures: speed vs safety
    x-axis "Slow operations at the ends" --> "Fast operations at the ends, O(1)"
    y-axis "Single-threaded" --> "Multithreaded (Thread-Safe)"
    quadrant-1 "queues in concurrent systems"
    quadrant-2 "Safe but slow"
    quadrant-3 "Slow and unsafe"
    quadrant-4 "Fast, single-threaded"
    "list as a queue": [0.1, 0.15]
    deque: [0.85, 0.45]
    "queue.Queue": [0.65, 0.9]
    "list as a stack": [0.9, 0.3]
```

---

## 9. Producer-consumer with `queue.Queue`

```mermaid
sequenceDiagram
    participant P as Producer Thread
    participant Q as queue.Queue
    participant W1 as Worker-1 Thread
    participant W2 as Worker-2 Thread

    P->>Q: put("Task-01")
    P->>Q: put("Task-02")
    P->>Q: put("Task-03")

    Q-->>W1: get() → "Task-01" (blocks if the queue is empty)
    Q-->>W2: get() → "Task-02"

    Note over W1: Processing Task-01
    Note over W2: Processing Task-02

    W1->>Q: task_done()
    W2->>Q: task_done()

    Q-->>W1: get() → "Task-03"
    Note over W1: Processing Task-03
    W1->>Q: task_done()
```

---

## 10. A design decision: what to use and when

```mermaid
flowchart TD
    START([Choosing a data structure]) --> Q1{"Do you often need access by index, data[i]?"}

    Q1 -->|Yes| LIST["list: O(1) random access"]
    Q1 -->|No| Q2{"Operations at one end only?"}

    Q2 -->|"Stack"| LIST_STACK["list as a stack: append/pop O(1)"]
    Q2 -->|"Deque"| Q3{"A fixed buffer size?"}

    Q3 -->|Yes| DEQUE_MAX["deque(maxlen=N): circular buffer"]
    Q3 -->|No| Q4{"Do you need several threads?"}

    Q4 -->|No| DEQUE["deque: append + popleft O(1)"]
    Q4 -->|Yes| QUEUE_Q["queue.Queue: thread-safe"]

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class LIST,LIST_STACK,DEQUE,DEQUE_MAX,QUEUE_Q success
    class Q1,Q2,Q3,Q4 decision
```

[Run the notebook](https://nikoriak.dev/python-fundamentals/en/06_algorithms/07_stack_queue_deque/) · [Українська](https://nikoriak.dev/python-fundamentals/06_algorithms/diagrams/stack_queue_deque/)
