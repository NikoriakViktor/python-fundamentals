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

## Two lines for five kitchens

At the park gate Maksym handed Anna the envelope. On it he’d sketched their Saturday walk, complete with a stop for varenyky.

“Why did you cross out the dumpling place?”

“You said they didn’t pick up yesterday.”

“I did the same thing in my report.” Anna stopped walking. “I put `False` for kitchens that said ‘closed’ and for kitchens that said nothing. If I open yesterday’s file now, I can’t tell who said what.”

Maksym drew a line down the middle of the envelope.

“On the left, write their exact words. On the right, what happened to the call. Where would you put ‘ran out of time’?”

**Pause before running the code.** You have two phone lines. A stays silent, B says ‘open’, C says ‘closed’, D gets disconnected and E says ‘open’. Fill in both columns for each kitchen. Can C start while A is silent? If we limit the length of the call itself, when should C’s clock start?

[Open the local shift simulation](https://github.com/NikoriakViktor/python-fundamentals/tree/main/projects/restaurant_shift) and run it from the repository root with Python 3.11 or later.

```bash
python projects/restaurant_shift/shift.py
python -m unittest discover -s projects/restaurant_shift
```

<details markdown="1">
<summary>Compare your prediction with Anna’s notes</summary>

“Only C confirmed it was closed. B and E get `open, ok` and C gets `closed, ok`. A gets `None, timeout` and D gets `None, error`. While A stays silent, B frees up the second line for C. I start C’s clock when it gets the line.”

“You’ve separated **kitchen status** from **request outcome**. And `asyncio.Semaphore(2)` keeps the number of active calls down to two.”

Anna circled the dumpling place and slipped her arm through Maksym’s. On the way she thought of a check for the courier map. If a courier’s phone goes offline, can we mark them as available? Add a test where the connection drops and the last known assignment is preserved.

</details>

## Five tables, three amounts

Over dinner Maksym took two identical slips out of his pocket. Both said “0 guests”.

“Same error twice.” Anna pushed one aside.

Maksym turned them over. A two on one, a four on the other.

“Oh. I just left table four without a bill for the second time. If you hadn’t written down the numbers, how would I know those were two separate calls?”

“Keep the numbers with the jobs before the answers come in. Where will the first amount go if table five beats table one?”

**Try it yourself.** Each table owes 600 UAH. Tables 1 through 5 have `[5, 0, 2, 0, 10]` guests. Write down all five expected outcomes. Check what changes with a single worker. Run the [project example](https://github.com/NikoriakViktor/python-fundamentals/blob/main/projects/restaurant_shift/closing.py) from the repository root.

```bash
python projects/restaurant_shift/closing.py
python -m unittest discover -s projects/restaurant_shift
```

<details markdown="1">
<summary>How Anna tracked down both bills</summary>

“Each `Future` leads back to its own table. That’s 120 each at table one, 300 at three and 60 at five. We need a head count at two and four. One worker gives the same results.”

“And just one thread writes the report. That’s the **producer–consumer** pattern. One sends entries through a queue, the other picks them up.”

Anna added a check for deliveries. Two people had ordered dinner at the same address. She keyed the report by order number. Add a test for two different tables with identical successful amounts.

Maksym put the slips away. This time when Anna reached across the table, her hand was empty. He took it in his.

</details>

## Did the syrnyky go up in price?

“Six minutes till our date,” Anna said. “Just time to tell Iryna about the discount. A serving is back down to 45 hryvnias.”

“How big is it?” Maksym sent two photos of the menu. The old one said 150 g. The new one said 125 g.

“If I ordered two like last time, we’d get fifty grams less. What exactly got cheaper?”

“What would we pay for the same weight? Try a hundred grams.”

Work out both prices first. In the [menu simulation](https://github.com/NikoriakViktor/python-fundamentals/blob/main/projects/restaurant_shift/menu_watch.py) set restaurant A to 45 UAH for 125 g. Which two numbers will Iryna see? Run from the repository root.

```bash
python projects/restaurant_shift/menu_watch.py
python -m unittest discover -s projects/restaurant_shift
```

<details markdown="1">
<summary>Check your calculation</summary>

“It was 30 UAH per 100 g. Now it’s 36. The change per serving is zero, the change per 100 g is plus six. Both figures make sense once I say what we’re paying for.”

“That’s the **unit price**.”

At the dumpling place Anna compared two jugs of fruit compote by the litre. Then she pocketed her phone. Maksym was waiting by the door with two umbrellas.

“Leave one here,” she said. “I want to share yours.”

Try a missing weight. Check that the program won’t announce a discount on missing data.

</details>

## Nine o’clock. How many calls did the kitchen get?

After the promotion Anna showed Iryna two matching numbers. Coffee cost 30 hryvnias on the menu and 30 in the basket.

“See? We fetched the price once and displayed it twice.”

Maksym opened the kitchen log. Two requests for the same order.

“But I can see the same thirty hryvnias.” Anna traced a line from the menu to the basket. “Wait. We could have asked ten times and got ‘thirty’ ten times. How could I possibly count calls by looking at two prices?”

“Remember our date? You checked the booking on your phone, then showed it to me. How many times did you have to book a table?”

“Once. I’ll create one task, give it to both of them and count calls inside the function.”

“That’s how two consumers can await the result of a single `Task`.”

**Test the idea.** Find `test_shared_task` in the [promotion project](https://github.com/NikoriakViktor/python-fundamentals/tree/main/projects/promo_nine). Predict what `calls` would contain if you ran `await price()` twice instead of awaiting one task twice. Run from the repository root.

```bash
python projects/promo_nine/promo.py
python -m unittest discover -s projects/promo_nine
```

Anna applied the same rule to delivery addresses. The map and the courier need coordinates for the same address. Write a check that fails if the lookup runs twice, even if both answers match.

## Final challenge

Combine the [flood pipeline](https://nikoriak.dev/python-fundamentals/en/07_concurrency/05_flood_pipeline_lab/) with the [deadline example](https://nikoriak.dev/python-fundamentals/en/07_concurrency/06_asyncio/). Use simulated inputs. Report how many tiles arrived, how many passed validation and how much area is unknown. Explain which background operations could continue after cancellation.

[Return to the learning path](../../learning_path.md)
