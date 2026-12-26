---
title: "Stable vs unstable sorting: a diagram with equal keys"
description: "A stable sort keeps the order of items with equal keys. Here two rides cost 8: the first path keeps A before B, and the second one swaps them."
---

# Stable vs unstable sorting: a diagram with equal keys

**In short.** A stable sort keeps the order of items with equal keys. Here two rides cost 8: the first path keeps A before B, and the second one swaps them.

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
