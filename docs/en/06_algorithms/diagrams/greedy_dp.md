# Scheduling by count or by revenue

Two short rides fit back to back. A single long ride overlaps both. Decide what the dispatcher is maximizing.

```mermaid
flowchart TD
Start --> A["0 to 2 · 40"]
A --> B["2 to 4 · 40"]
B --> X["Two rides · 80"]
Start --> C["0 to 4 · 110"]
C --> Y["One ride · 110"]
```

The earliest finish leaves room for the second ride. For revenue, compare taking the long ride against the best earlier combination. At what fare do the plans tie?

[Run the notebook](https://nikoriak.dev/python-fundamentals/en/06_algorithms/16_greedy_dp_scheduling/)
