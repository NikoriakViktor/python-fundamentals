---
title: "Dynamic programming table diagram: a row or a matrix"
description: "The number of variables that describe one subproblem sets the shape of the table: one variable gives a row dp[i], two give a matrix dp[i][j]."
---

# Dynamic programming table diagram: a row or a matrix

**In short.** The shape of the table depends on how many variables describe one subproblem. One variable gives a row `dp[i]`, two give a matrix `dp[i][j]`. This page shows both cases with the stairs, the driver's schedule and the coins.

These diagrams go with the chapters [Greedy algorithm in Python: interval scheduling example](../16_greedy_dp_scheduling.ipynb), [Memoization in Python: `functools.cache` and a table](../16a_memoization_stairs.ipynb), [Weighted interval scheduling in Python: dynamic programming](../16b_schedule_dp.ipynb) and [Coin change problem in Python: greedy vs dynamic programming](../16d_coin_change.ipynb). When Anna built a schedule for the drivers of "Smachno + Taxi", the hardest part was to decide what to store in the table of dynamic programming (DP). This page shows exactly that step: how many variables describe one subproblem, and what shape of the table follows from that.


---

## 1. From variables to a table: how many variables are in the state

The first step in preparing a DP solution is to find out how many variables (dimensions) describe one subproblem. The shape of the table depends on it: one variable gives a row `dp[i]`, two give a matrix `dp[i][j]`. The second step is to make sure that the number of cells is polynomial and not `2ⁿ`.

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;

    Q["the problem"] --> V{"how many variables do we need<br>to name one subproblem?"}
    V -- "one" --> ONE
    V -- "two" --> TWO

    subgraph ONE["1 dimension → a row dp[i]"]
        direction TB
        S1["stairs: i = the number of steps<br>table[0..n] · n + 1 cells"]
        S2["driver: i = the first i orders<br>dp[0..n] · n + 1 cells"]
        S3["coins: a = the amount<br>best[0..A] · A + 1 cells"]
    end

    subgraph TWO["2 dimensions → a matrix dp[i][j]"]
        direction TB
        T1["coins: k = the first k denominations,<br>a = the amount · (m + 1)·(A + 1)"]
        T2["driver with fuel: i = the first i orders,<br>f = the fuel left · (n + 1)·(F + 1)"]
    end

    ONE --> P{"is the number of cells<br>polynomial?"}
    TWO --> P
    P -- "yes" --> OK["the table fits:<br>order → formula → choice"]
    P -- "no, ~2ⁿ" --> NO["the state has too much detail:<br>look for fewer variables"]

    class Q,S1,S2,S3,T1,T2 step
    class V,P decision
    class OK success
    class NO error
```

**An example with two dimensions: the coins `[1, 3, 4]`.** `best[k][a]` is the smallest number of coins for the amount `a` if only the first `k` denominations are allowed: `best[k][a] = min(best[k - 1][a], best[k][a - c] + 1)`, where `c = coins[k - 1]`.

| `k` \ `a` | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| 0: no coins | 0 | ∞ | ∞ | ∞ | ∞ | ∞ | ∞ |
| 1: `[1]` | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| 2: `[1, 3]` | 0 | 1 | 2 | 1 | 2 | 3 | 2 |
| 3: `[1, 3, 4]` | 0 | 1 | 2 | 1 | 1 | 2 | 2 |

The last row is the same as the one-dimensional table `best[a]`. A coin can be taken any number of times, so the second dimension is not needed here. It is needed when each coin can be taken only once (the knapsack problem).

**Where it is used:**

- 1 dimension: the stairs, the driver's earnings (`dp[i]`), the smallest number of coins for an amount (`best[a]`)
- 2 dimensions: coins with a limited set of denominations, the knapsack, a driver with a limited amount of fuel

[Run the notebook](https://nikoriak.dev/python-fundamentals/en/06_algorithms/16_greedy_dp_scheduling/) · [Українська](https://nikoriak.dev/python-fundamentals/06_algorithms/diagrams/greedy_dp/)
