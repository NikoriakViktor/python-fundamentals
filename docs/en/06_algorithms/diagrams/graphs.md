# A direct road or a faster detour?

Count the arrows first. Then add the minutes on each possible route from A to C.

```mermaid
flowchart TD
A -->|12 min| C
A -->|4 min| B
B -->|5 min| C
C -->|8 min| A
```

BFS reaches C in one hop. Dijkstra first records a tentative 12, then improves it to 9 through B. Why must the algorithm keep looking after first discovering C?

[Run the notebook](https://nikoriak.dev/python-fundamentals/en/06_algorithms/15_graphs_lab/)
