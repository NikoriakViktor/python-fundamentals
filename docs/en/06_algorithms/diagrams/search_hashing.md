---
title: "Hash table or binary search: a decision diagram"
description: "Many queries by an exact key need a dictionary, that is a hash table. Queries by a range of time need sorted data and binary search."
---

# Hash table or binary search: a decision diagram

**In short.** Many queries by an exact key need a dictionary, that is a hash table. Queries by a range of time need sorted data and binary search.

Start with the result the caller needs. The same log can support more than one index.

```mermaid
flowchart TD
Q{"Which query?"} -->|Exact ID| D{"Repeated?"}
D -->|Once| S["Scan the log"]
D -->|Often| H["Build a dictionary"]
Q -->|Time window| T["Sort by time"]
T --> L["Find both bounds"]
```

A sorted time index also needs a link to each original record. Count the cost of maintaining both indexes when a new order arrives. Can a key identify two shops at once?

[Run the notebook](https://nikoriak.dev/python-fundamentals/en/06_algorithms/04_hashing_dispatcher/)
