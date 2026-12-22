# Read a binary search tree

Find 6 by comparing one key per level. Then visit the entire tree in ascending order.

```mermaid
flowchart TD
A["8"] -->|left| B["4"]
A -->|right| C["12"]
B -->|right| D["6"]
```

The lookup visits 8, 4 and 6. In-order traversal gives 4, 6, 8, 12. Draw the shape produced by inserting these four keys in ascending order. What happens to height?

[Run the notebook](https://nikoriak.dev/python-fundamentals/en/06_algorithms/12_trees/)
