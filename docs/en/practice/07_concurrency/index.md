# Practice — Concurrency

Solve 20 exercises in five notebooks. Replace each placeholder, run the check and test one failure case before opening the solution. Use a notebook with top-level await for the final workbook.

- [Waiting or computing?](https://nikoriak.dev/python-fundamentals/en/practice/07_concurrency/01_wait_or_compute/) — Estimate elapsed time and label incomplete results without treating a missing reply as zero.
- [Threads and shared state](https://nikoriak.dev/python-fundamentals/en/practice/07_concurrency/02_threads/) — Join workers, protect a sale and distinguish input order from completion order.
- [Offline scraping](https://nikoriak.dev/python-fundamentals/en/practice/07_concurrency/03_scraper/) — Separate parsing, retry policy, display order and summary statistics for simulated supplier responses.
- [Process boundaries](https://nikoriak.dev/python-fundamentals/en/practice/07_concurrency/04_processes/) — Prepare small task descriptions, test serialization and merge flood tile summaries.
- [Asyncio](https://nikoriak.dev/python-fundamentals/en/practice/07_concurrency/05_asyncio/) — Use top-level await, gather, timeout and a semaphore to coordinate independent tasks.

## Final challenge

Combine the [flood pipeline](https://nikoriak.dev/python-fundamentals/en/07_concurrency/05_flood_pipeline_lab/) with the [deadline example](https://nikoriak.dev/python-fundamentals/en/07_concurrency/06_asyncio/). Use simulated inputs. Report how many tiles arrived, how many passed validation and how much area is unknown. Explain which background operations could continue after cancellation.

[Return to Anna’s learning path](../../learning_path.md)
