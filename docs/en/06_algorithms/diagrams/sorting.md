# Stable sorting with tied fares

Two bookings share a fare of 8. Their labels record which booking arrived first.

```mermaid
flowchart TD
A["8A, 8B, 3C"] --> B["Swap adjacent inversions"]
B --> C["3C, 8A, 8B"]
A --> D["Swap minimum with first"]
D --> E["3C, 8B, 8A"]
```

The numeric order is identical. Only the first path keeps A before B. What secondary key would recover arrival order from a shuffled export?

[Run the notebook](https://nikoriak.dev/python-fundamentals/en/06_algorithms/10_sorting/)
