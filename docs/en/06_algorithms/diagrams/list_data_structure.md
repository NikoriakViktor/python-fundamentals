---
title: "Linked list diagrams: insertion, deletion and a queue"
description: "In an array items lie side by side. In a linked list each node points to the next one, so an insertion next to a known node costs O(1)."
---

# Linked list diagrams: insertion, deletion and a queue

### Where did the hospital go?

“I’ll point the café arrow at the bakery. Done.” Anna handed Maksym the route.

He followed it from the café to the bakery and stopped.

“Where next?”

“The hospital… I still know the address. **How will the courier find it now that I’ve erased the only arrow pointing there?**”

Try inserting the bakery one arrow at a time. Which arrow do you draw first?

<details markdown="1">
<summary>Maksym hands Anna a spare card</summary>

“While the café card still says ‘hospital’, what can you copy onto the bakery card?”

“The next stop! First the bakery points to the hospital. Now I can send the courier from the café to the bakery.”

“That’s **insertion after a known node**. Two links change, however long the route is.”

</details>

**Your route.** Add a pharmacy after the bakery. Check that the hospital is now exactly three hops from the café.

<details markdown="1">
<summary>Check your code</summary>

```python
head = ["cafe", ["hospital", None]]
head[1] = ["bakery", head[1]]
bakery = head[1]
bakery[1] = ["pharmacy", bakery[1]]
assert head[1][1][1] == ["hospital", None]
print(bakery[1][0], bakery[1][1][0])
```

</details>

**In short.** In an array items lie side by side. In a linked list each node points to the next one. So an insertion next to a known node changes only the links and costs `O(1)`.

These diagrams go with the chapter [Lists, linked nodes and the cost of changing a queue](../05_list_data_structure.ipynb) and with the lab [A taxi queue in Python with list, linked nodes and deque](../06_list_data_structure_lab.ipynb). Anna looks here when she needs to recall why `list.pop(0)` in the queue of calls shifts all the items, while the nodes of a linked list only switch their pointers. A pointer is a reference to the place in memory where the next item lies.


---

## 1. Memory layout: an array against a linked list

```mermaid
graph TD
    subgraph ARRAY["Python list (a dynamic array)"]
        direction LR
        B0["ptr[0]→42"] --- B1["ptr[1]→'hi'"] --- B2["ptr[2]→True"] --- B3["ptr[3]→[...]"]
    end

    subgraph LINKED["Linked list (nodes in RAM)"]
        direction LR
        N1["Node<br>data=10<br>next→"] --> N2["Node<br>data=20<br>next→"] --> N3["Node<br>data=30<br>next=None"]
    end

    ARRAY --- |"O(1) access<br>O(n) insert"| A_LABEL[" "]
    LINKED --- |"O(n) access<br>O(1) insert"| L_LABEL[" "]

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class ARRAY decision
    class LINKED warning
    class N1,N2,N3,B0,B1,B2,B3 step
```

**Where it is used:**

- An array: reading data, random access, iteration, binary search
- A linked list: frequent insertions and deletions at the front, queues, undo stacks

---

## 2. The algorithm: insertion into a linked list (O(1))

```mermaid
flowchart LR
    subgraph BEFORE["Before the insertion"]
        A1["Node A<br>next→"] --> B1["Node B<br>next=None"]
    end

    subgraph AFTER["After X is inserted between A and B"]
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

**Where it is used:**

- Task schedulers (insertion by priority)
- Text editors (insertion of characters in the middle)
- Operating systems (process management)

---

## 3. The algorithm: deletion from a linked list (O(1) if you have the pointer)

```mermaid
flowchart TD
    subgraph BEFORE["Before node B is deleted"]
        A1["Node A<br>next→"] --> B1["Node B ❌<br>next→"] --> C1["Node C<br>next=None"]
    end

    subgraph AFTER["After B is deleted"]
        A2["Node A<br>next→"] --> C2["Node C<br>next=None"]
        B2["Node B 🗑️<br>(isolated → GC)"]
    end

    BEFORE -->|"A.next = C<br>(a way around B)"| AFTER

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class B2 error
```

**Where it is used:**

- An LRU cache (deletion of the oldest item)
- A doubly linked list (O(1) without a search for the previous node)
- A printer queue (a cancelled job)

---

## 4. ADT: the contract against the implementation

```mermaid
graph TB
    CLIENT["👤 Client code"]

    subgraph CONTRACT["🔒 The public interface (the contract)"]
        I1["append(data)"]
        I2["remove(key)"]
        I3["__len__()"]
        I4["__iter__()"]
        I5["__contains__(item)"]
    end

    subgraph SECRET["🔐 The implementation (the secret)"]
        S1["_head: Node | None"]
        S2["_size: int"]
        S3["class _Node:<br>  data<br>  next"]
        S4["while current.next:<br>  current = current.next"]
    end

    CLIENT -->|"uses"| CONTRACT
    CONTRACT -->|"delegates to"| SECRET
    CLIENT -.->|"❌ DOES NOT KNOW"| SECRET

    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;
    class CONTRACT success
    class SECRET error
    class S1,S2,S3,S4,I1,I2,I3,I4,I5 step
```

**The principle:** an abstract data type (ADT) promises operations, not a way to store data. Change the implementation (array → tree → hash), and the client code does not break.

---

## 5. The Iterator pattern: how `yield` works

```mermaid
sequenceDiagram
    participant CLIENT as 👤 for x in my_list
    participant ITER as ⚙️ __iter__() generator
    participant NODE as 🔗 _Node (hidden)

    CLIENT->>ITER: iter(my_list) → a generator object
    loop Each iteration
        CLIENT->>ITER: next()
        ITER->>NODE: current = current.next
        NODE-->>ITER: current.data
        ITER-->>CLIENT: yield current.data
    end
    ITER-->>CLIENT: StopIteration (current = None)
```

**Where it is used:**

- Going through any custom data structure
- Lazy evaluation (items are produced one by one)
- The Observer pattern, pipeline data processing

---

## 6. A node-based stack: the push/pop algorithm (LIFO)

```mermaid
flowchart TD
    subgraph PUSH["push(X) — O(1)"]
        direction LR
        P1["1. new = Node(X)"]
        P2["2. new.next = top"]
        P3["3. top = new"]
        P1 --> P2 --> P3
    end

    subgraph STACK_STATE["The stack after push(A), push(B), push(C)"]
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

**Where it is used:** recursion, DFS, undo/redo, checking brackets, the call stack

---

## 7. A node-based queue: the enqueue/dequeue algorithm (FIFO)

```mermaid
flowchart LR
    subgraph QUEUE_STATE["The queue: head → [A] → [B] → [C] ← tail"]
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

**Where it is used:** an HTTP request queue, BFS, a printer, the OS scheduler, Celery tasks

---

## 8. A doubly linked list: the layout with sentinel nodes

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

**A sentinel (dummy) node removes the edge cases:**

- An empty list: `SH.next = ST`, `ST.prev = SH`
- Insertion and deletion: always the same code, without `if head is None`

---

## 9. The complexity of operations: the full table

```mermaid
graph TD
    subgraph COMPLEXITY["The complexity of operations compared"]
        direction TB

        subgraph ARRAY_COL["Python list (array)"]
            A_READ["Reading list[i]: O(1) ✅"]
            A_APPEND["append(): amortized O(1) ✅"]
            A_INSERT0["insert(0, x): O(n) ❌"]
            A_DELETE0["pop(0): O(n) ❌"]
            A_SEARCH["the in operator: O(n)"]
        end

        subgraph LL_COL["Linked List (nodes)"]
            L_READ["Reading [i]: O(n) ❌"]
            L_PREPEND["prepend(): O(1) ✅"]
            L_INSERT["insert (with a pointer): O(1) ✅"]
            L_DELETE["delete (with a pointer): O(1) ✅"]
            L_SEARCH["search(): O(n)"]
        end

        subgraph DEQUE_COL["collections.deque"]
            D_LEFT["appendleft/popleft: O(1) ✅"]
            D_RIGHT["append/pop: O(1) ✅"]
            D_MIDDLE["deque[i] in the middle: O(n) ❌"]
        end
    end
```

---

## 10. OOP patterns in data structures

```mermaid
graph TB
    subgraph ADAPTER["The Adapter pattern (Stack)"]
        CLI1["Client: push(x), pop()"] --> ADAPT["Stack wrapper"] --> LST["list._data.append/pop"]
        CLI1 -.->|"❌ blocked"| HIDDEN["insert(0,x), del[i]"]
    end

    subgraph VISITOR["The Visitor pattern (Tree)"]
        TREE["TreeNode<br>(only data + links)"] -->|"accept"| VIS["NodeVisitor<br>(business logic)"]
        VIS --> SV["SizeVisitor"]
        VIS --> PV["PrintVisitor"]
        VIS --> XV["XMLVisitor"]
    end

    subgraph ITERATOR["The Iterator pattern"]
        STRUCT["Data structure<br>__iter__()"] -->|"yield data"| GEN["Generator<br>(hides Node)"] -->|"next()"| CL["for x in obj"]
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

## 11. Where linked lists are used: real examples

```mermaid
flowchart TD
    ROOT(("Linked List<br>in the real world"))

    subgraph OS["OS / Systems"]
        OS1["OS process management"] ~~~ OS2["The FAT file system"] ~~~ OS3["Heap memory management"]
    end
    subgraph STD["Python stdlib"]
        STD1["collections.deque"] ~~~ STD2["queue.Queue"] ~~~ STD3["asyncio event loop"]
    end
    subgraph ALG["Algorithms"]
        ALG1["LRU Cache"] ~~~ ALG2["DFS via explicit stack"] ~~~ ALG3["BFS via queue"] ~~~ ALG4["Graph adjacency list"]
    end
    subgraph WEB["Web / Backend"]
        WEB1["A queue of HTTP requests"] ~~~ WEB2["Celery task queue"] ~~~ WEB3["Redis list"]
    end
    subgraph HW["Hardware"]
        HW1["Keyboard buffer"] ~~~ HW2["DMA scatter-gather"] ~~~ HW3["Network packet queue"]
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

## 12. How structures evolve: from linear to hierarchical

```mermaid
flowchart TD
    NODE["🔷 Node<br>(data + pointer)"]

    NODE -->|"+next"| SLL["Singly Linked List<br>→→→"]
    NODE -->|"+next +prev"| DLL["Doubly Linked List<br>←→←→"]
    NODE -->|"+left +right"| BST["Binary Search Tree<br>(the chapter on trees)"]
    NODE -->|"+children[]"| TREE["N-ary tree"]
    NODE -->|"+neighbors{}"| GRAPH["Graph"]

    SLL -->|"maxlen="| CIRC["Circular buffer<br>collections.deque(maxlen=N)"]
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

**The main insight:** if you understand Node, you understand any non-linear data structure.
Trees, graphs and hash tables with chaining are all built on the same principle of nodes and pointers.

[Run the notebook](https://nikoriak.dev/python-fundamentals/en/06_algorithms/05_list_data_structure/) · [Українська](https://nikoriak.dev/python-fundamentals/06_algorithms/diagrams/list_data_structure/)
