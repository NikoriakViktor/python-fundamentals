---
title: "Python concurrency exercises: threads, processes, asyncio"
description: "Five notebooks with 20 exercises: waiting and computing, threads and Lock, a scraper without the network, processes and asyncio."
---

# Python concurrency exercises: threads, processes, asyncio

**[Try a story warm-up](https://nikoriak.dev/python-fundamentals/en/practice/07_concurrency/02_threads/)** Two tills read the same count. Both added one sale, yet the report gained one. Maksym suggested replaying both reads before either write.

**In short.** Five notebooks with 20 exercises: waiting and computing, threads and `Lock`, a scraper without the network, processes and `asyncio`. Every exercise checks itself and has a hidden solution.

Solve 20 exercises in five notebooks. Replace each placeholder, run the check and test one failure case before opening the solution. Use a notebook with top-level await for the final workbook.

- [I/O-bound vs CPU-bound in Python: exercises on elapsed time](https://nikoriak.dev/python-fundamentals/en/practice/07_concurrency/01_wait_or_compute/) — Estimate elapsed time and label incomplete results without treating a missing reply as zero.
- [Python threading exercises: `Thread`, `Lock`, thread pool](https://nikoriak.dev/python-fundamentals/en/practice/07_concurrency/02_threads/) — Join workers, protect a sale and distinguish input order from completion order.
- [Web scraping practice in Python without the network](https://nikoriak.dev/python-fundamentals/en/practice/07_concurrency/03_scraper/) — Separate parsing, retry policy, display order and summary statistics for simulated supplier responses.
- [Python multiprocessing exercises: chunks, `pickle` and a pool](https://nikoriak.dev/python-fundamentals/en/practice/07_concurrency/04_processes/) — Prepare small task descriptions, test serialization and merge flood tile summaries.
- [Python asyncio exercises: `gather`, timeout and `Semaphore`](https://nikoriak.dev/python-fundamentals/en/practice/07_concurrency/05_asyncio/) — Use top-level await, gather, timeout and a semaphore to coordinate independent tasks.

## Final challenge

Combine the [flood pipeline](https://nikoriak.dev/python-fundamentals/en/07_concurrency/05_flood_pipeline_lab/) with the [deadline example](https://nikoriak.dev/python-fundamentals/en/07_concurrency/06_asyncio/). Use simulated inputs. Report how many tiles arrived, how many passed validation and how much area is unknown. Explain which background operations could continue after cancellation.

[Return to the learning path](../../learning_path.md)
