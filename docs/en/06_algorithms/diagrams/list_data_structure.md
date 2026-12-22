# Insert a stop without losing the route

Keep a reference to the successor before changing a link. Only one existing link needs to change after the predecessor is known.

```mermaid
flowchart TD
A["17 before insertion"] --> B["18"]
C["17 after insertion"] --> D["99"]
D --> B
```

The two drawings represent different moments. Set the successor of 99 to 18, then update 17. What happens if the only reference to 18 is overwritten first?

[Run the notebook](https://nikoriak.dev/python-fundamentals/en/06_algorithms/05_list_data_structure/)
