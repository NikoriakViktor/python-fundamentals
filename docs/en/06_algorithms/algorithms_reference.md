---
title: "Algorithms and data structures in Python: a short overview"
description: "An algorithm is a finite sequence of clear steps that turns input data into a result. How fast it works depends on the data structure: reading a list…"
---

# Algorithms and data structures in Python: a short overview

**In short.** An algorithm is a finite sequence of clear steps that turns input data into a result. How fast it works depends on the data structure: reading a list item by its index costs `O(1)`, and an insertion at the front of a `deque` is `O(1)` too.

Choose an operation before choosing a container. A dispatcher looking up one order has different needs from a manager ranking every trip.

| Question | Tool | Typical cost and assumption |
| --- | --- | --- |
| Read item i | Python list | O(1) by position |
| Insert at the front | deque | O(1) at either end |
| Find an exact ID | dict | Expected O(1) with ordinary fixed-size keys after an O(n) expected build |
| Report k rows in a time window | Sorted list and bisect | O(log n + k) including output |
| Remove the most urgent request | Binary heap | O(log n) removal, O(1) peek |
| Sort all fares | sorted | O(n log n) worst-case comparisons, stable |
| Find a tree key | Binary search tree | O(h) for height h, up to O(n) |
| Fewest hops | BFS | O(V + E) with adjacency lists |
| Minimum travel time | Dijkstra | Nonnegative weights, O((V + E) log V) with a binary heap on a simple graph with at least two vertices |
| Maximum revenue from compatible rides | Weighted interval scheduling | O(n log n) with binary search, O(n) extra space |

## What grows in the log for order 425?

Iryna adds one order. Anna expects one extra check. Yet in a log of distinct IDs the fifth arrival adds four pairs at once.

“I can tell how much the file grew. I still can’t tell how much work we added. What does the program do with the new ID?”

<details markdown="1">
<summary>Maksym returns to the four spoons</summary>

The fifth spoon touches each of the four. If you only check whether its ID is in a set, how many times will you ask `in`?

</details>

| Distinct IDs | Comparisons of all pairs | Set queries |
|---|---|---|
| 4 | 6 | 4 |
| 5 | 10 | 5 |
| 50 | 1,225 | 50 |

“Each new ID adds as many pairs as there are IDs already. With a set I add a query and insert the new ID.”

“The first growth pattern is quadratic. The second is linear on average for ordinary integer keys and takes extra space for the set.”

**Change the requirement.** For `425, 611, 611, 425` Iryna needs the ID that repeats first in time. What can you tell her after the third row? Check in the [taxi lab](02_big_o_taxi_lab.ipynb) and compare the counters in [Big O](01_big_o.ipynb).

## Read a growth rate

For 1,024 records, a full scan checks 1,024 entries. Comparing every unordered pair checks 523,776 pairs. Halving 1,024 candidates ten times leaves one. These counts describe different operations. Measure real workloads after checking correctness.

## Before changing the code

1. Specify what to return on an empty input, a miss and a tie.
2. State which data is sorted, unique or already indexed.
3. Count preprocessing, updates, queries and output separately.
4. Compare against a small example you can solve by hand.

[Start with Big O](01_big_o.ipynb) · [Practise the chapter](../practice/06_algorithms/index.md)
