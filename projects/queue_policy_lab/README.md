# queue_policy_lab — структури даних як політики виконання

Застосунки до розділу книги [«Stack, Queue, Deque»](../../docs/06_algorithms/07_stack_queue_deque.ipynb) (`docs/06_algorithms/07_stack_queue_deque.ipynb`). Показують, як вибір структури даних (`deque` / `list` / `heapq`) визначає поведінку диспетчерської таксі: FIFO, LIFO, RANDOM, PRIORITY.

Дані — NYC TLC Yellow Taxi 2023-01 (віддалений parquet через DuckDB); якщо він недоступний, застосунки працюють на синтетичних даних.

## Запуск

```bash
cd projects/queue_policy_lab
python run_dispatcher.py     # Live Dispatch Room   → http://localhost:8551
python run_policy_lab.py     # Policy Analysis Lab  → http://localhost:8552
streamlit run app.py         # Queue Policy Lab
```
