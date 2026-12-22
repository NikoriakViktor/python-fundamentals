# Which request leaves first?

Follow three requests arriving in order 17, 18, 19. Decide whether you are undoing an edit or serving a customer.

```mermaid
flowchart TD
A["17, 18, 19"] --> S["Stack"]
S --> X["Pop 19"]
A --> Q["FIFO queue"]
Q --> Y["Serve 17"]
```

A deque supports both choices. An urgent request inserted at the left changes the next FIFO removal. What happens to equal priorities after two urgent insertions?

[Run the notebook](https://nikoriak.dev/python-fundamentals/en/06_algorithms/07_stack_queue_deque/)
