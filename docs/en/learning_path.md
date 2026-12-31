---
title: "Python learning path for beginners: nine steps with tasks"
description: "Learn Python in this order: run a program, types and loops, functions, modules and files, functional style, tests, classes, algorithms, concurrency."
---

# Python learning path for beginners: nine steps with tasks

**In short.** Learn Python in this order: run a program, types and loops, functions, modules and files, functional style, tests, classes, algorithms, concurrency. Every step has a task: if you can solve and explain it, go on.

[Українська](../learning_path.md) · **English** · [Book home](index.md)

This path shows the order in which to learn Python: every step builds on the ones before it. If you already write Python, start with the tasks. The first one that you can't solve shows your step.

[Install Python](01_start/install_python.md) · [Choose an editor or Colab](01_start/index.md)

## How to tell that you can go on

Anna is learning Python and has just read the chapter on loops. Maksym, an experienced developer, asks her to explain an example from it. The program has three receipts: 55, 70 and 40.

```python
total = 0
for bill in [55, 70, 40]:
    total = total + bill
print(total)  # 165
```

"Tell me what happens here," says Maksym. "But don't use the words 'loop' and 'variable'."

"There is a pile of receipts on the table and a clean sheet of paper," says Anna. "I write zero on the sheet. I take a receipt, add it to the number on the sheet and put it aside. I take the next one. When the receipts run out, the sheet shows the revenue."

"What changes here, and what doesn't?"

"The receipt in my hand changes, and so does the number on the sheet. But the action is the same every time."

![Three steps of the loop. The pile holds receipts 55, 70 and 40. Anna takes one receipt (bill) and adds it to the number on the sheet (total): 0, 55, 125, 165](../assets/img/loop-receipts-en.webp){ width="620" height="778" style="height:auto" }

"And if there are a thousand receipts?"

"The same action, I just repeat it a thousand times. Wait, so the program doesn't get any longer!"

"Good. Now I need the largest receipt, not the sum."

"The pile is the same. But on the sheet I keep the largest number I have seen so far. When a larger receipt comes up, I write that one instead."

"What is left of the first program?"

"Almost everything. Only one action is different. So a loop isn't about sums. It's about going through everything one by one and remembering something on the way."

"Then write the program for the largest receipt yourself."

Try to write this program before you open the answer.

<details markdown="1">
<summary>The largest receipt</summary>

```python
largest = 0
for bill in [55, 70, 40]:
    if bill > largest:
        largest = bill
print(largest)  # 70
```

</details>

Check yourself in the same way at every step:

1. Explain an example from the chapter in simple words, without technical terms.
2. Say what changes in the program if the request changes.
3. Solve the task of the step without a hint and compare your result with "Check yourself". If your result is different, that line names the most common mistake, and the chapters are linked below it.

## 1. Run a program

- **What to learn:** how Python runs a file, how a file differs from the interactive mode, the `print()` function, your first error message.
- **Task:** write one line, `55 + 70`, in a file called `sum.py` and run it in the terminal. Replace the line with `print(55 + 70)`, save the file and run it again. Then type `55 + 70` in the interactive mode.
- **Check yourself:** the first run prints nothing, the second prints 125, and the interactive mode shows 125 even without `print()`. If you still see the old output after the change, the file isn't saved or you ran another copy of it.
- **Chapters:** [Your first program](01_start/01_first_program.ipynb) · [How Python works](01_start/python_mental_model.md) · [Jupyter Notebook](01_start/jupyter.md)

## 2. Types, loops and files

- **What to learn:** variables and types, conditions, lists and dictionaries, loops, reading a text file.
- **Task:** create a file `checks.txt` with three lines: 55, cancelled, 70. Read it and calculate the number of paid receipts, the revenue and the average receipt.
- **Check yourself:** 2 receipts, 125 in total, 62.50 on average. If you got 41.67, the cancelled receipt was counted as zero. If Python raised a `TypeError`, the string `"55"` from the file wasn't converted to a number with `int()`.
- **Chapters:** [Variables and types](02_basics/01_variables_and_types.ipynb) · [Conditions](02_basics/04_bool_and_conditions.ipynb) · [Lists](02_basics/08_lists_tuples_sets.ipynb) · [Loops](02_basics/12_loops_for_while.ipynb) · [Dictionaries](02_basics/10_dicts_and_comprehensions.ipynb) · [Files](02_basics/10a_files_basics.ipynb) · [Practice](practice/02_basics/index.md)

## 3. Functions

- **What to learn:** parameters and arguments, the difference between `return` and `print()`, local and global variables.
- **Task:** write a function `average(bills)` that returns the average receipt, and returns `None` for an empty list. Call it for Saturday `[55, 70]`, Sunday `[40, 60, 95]` and an empty list `[]`.
- **Check yourself:** 62.5, 65.0 and `None`. Add 10 to the result for Saturday: you should get 72.5. If you get a `TypeError` instead, the function prints the result and doesn't return it.
- **Chapters:** [Functions](03_functions/01_functions.ipynb) · [`return` or `print`](03_functions/02_functions_abstraction.ipynb) · [Variable scope](03_functions/03_namespaces_legb.ipynb) · [Practice](practice/03_functions/index.md)

## 4. Modules, exceptions and JSON

- **What to learn:** `import`, the `if __name__ == "__main__":` check, handling exceptions, reading and writing JSON.
- **Task:** move `average` from the previous step to a file `report.py`. When you run `report.py`, it should read a list from the file `bills.json` and print the average receipt, or report that the file is missing. In a file `main.py`, import `average` and print the average of `[40, 60, 95]`.
- **Check yourself:** if `bills.json` contains `[55, 70]`, the command `python report.py` prints 62.5, and `python main.py` prints only 65.0. Delete `bills.json`: `main.py` works as before. If it prints anything else or raises `FileNotFoundError`, the code that reads the file is outside the `if __name__ == "__main__":` block.
- **Chapters:** [Modules](04_program/01_modules_stdlib.ipynb) · [Exceptions](04_program/03_exceptions.ipynb) · [JSON](04_program/05_files_json.ipynb) · [Practice](practice/04_program/index.md)

## 5. Functional style

- **What to learn:** functions as objects, decorators, generators, closures, function composition.
- **Task:** write a function `discount` that takes 10% off a price, and a function `delivery` that adds 30. Write `run(price, steps)`, which applies every function from the list `steps` to the price in order. Calculate a price of 200 in two orders: the discount first and then delivery, and the other way round.
- **Check yourself:** 210 and 207. In the second case the discount applies to delivery too, so the order of the steps is also a rule. If Python raised a `TypeError`, the list contains calls such as `discount()`, but it needs the functions themselves: `[discount, delivery]`.
- **Chapters:** [Functions as objects](03_functions/04_function_objects.ipynb) · [Decorators](03_functions/05_decorators.ipynb) · [Generators](03_functions/07_iterators_generators.ipynb) · [Closures](03_functions/12_callbacks_closures.ipynb) · [Function composition](03_functions/13_function_pipeline.ipynb) · [The taxi project](03_functions/04_first_class_functions.ipynb) · [Practice](practice/03_functions/index.md)

## 6. Tests, types and context managers

- **What to learn:** tests in `pytest`, type hints and `mypy`, the `with` statement.
- **Task:** write a function `fare(km)`: a ride costs 20 per kilometre, but never less than 80. Add three tests: for 2, 4 and 10 km. Then remove the minimum price from the function and run the tests again.
- **Check yourself:** the correct prices are 80, 80 and 200. Without the minimum price one test fails, the one for 2 km: `assert 40 == 80`. The rides of 4 and 10 km don't reveal this mistake, so test values on both sides of a boundary.
- **Chapters:** [Context managers](04_program/07_context_managers.ipynb) · [`pytest`](04_program/09_pytest.ipynb) · [Type hints](04_program/10_type_hints.ipynb) · [`mypy`](04_program/10a_mypy.ipynb) · [Practice](practice/04_program/index.md)

## 7. Classes and objects

Iryna has closed the front till. The kitchen still takes payments. Maksym shows Anna two keys.

“If I lock the front door, does that lock the kitchen door too?”

“No. Now I see why each shift needs its own closed flag. I’ll check that the receipts are separate too.”

- **What to learn:** classes and instances, `__init__` and `self`, inheritance and composition, encapsulation.
- **Task:** create a class `Shift` (a working shift) with the methods `add(amount)`, `close()` and `total()`. A closed shift accepts no receipts: `add` raises a `ValueError`. Create two shifts. Add a receipt of 55 to the first one and close it. Then try to add a receipt of 70 to both.
- **Check yourself:** the first shift rejects the second receipt, and its total stays 55. The total of the second shift is 70. If both totals are 125, the list of receipts was created in the class body, so all shifts share it. Create it in `__init__`.
- **Chapters:** [Orders](05_oop/01_classes.ipynb) · [Receipts and drivers](05_oop/01_d_receipts.ipynb) · [Fees](05_oop/01_e_fees.ipynb) · [Carts](05_oop/01_f_carts.ipynb) · [Method lookup](05_oop/01_g_mro.ipynb) · [Inheritance](05_oop/03_inheritance_polymorphism.ipynb) · [Encapsulation](05_oop/05_encapsulation.ipynb) · [Practice](practice/05_oop/index.md)

**Methods and state** · [Till records](05_oop/01a_class_rules.ipynb) · [Meal times](05_oop/01a_meal.ipynb) · [Kiosk](05_oop/01a_subclasses.ipynb) · [Two cafés](05_oop/01b_delivery_service.ipynb) · [Deliveries](05_oop/01b_orders.ipynb) · [Promo code](05_oop/01b_promo.ipynb)

## 8. Algorithms and data structures

- **What to learn:** estimating complexity (Big O), search, hash tables, sorting, trees and graphs.
- **Task:** two cafés number their orders separately: Podil, no. 17, 230; Obolon, no. 17, 180; Podil, no. 18, 95. Build a dictionary that gives the amount of an order directly, without going through the list.
- **Check yourself:** the dictionary has 3 entries, and order no. 17 from Podil costs 230. If it has 2 entries, the key is only the number, and the second order no. 17 replaced the first. The key must combine the café and the number. Building the dictionary takes one pass through the list, but the time of every later lookup no longer depends on the number of orders.
- **Chapters:** [Big O](06_algorithms/01_big_o.ipynb) · [Hash tables](06_algorithms/04_hashing_dispatcher.ipynb) · [Practice](practice/06_algorithms/index.md)

## 9. Concurrency

- **What to learn:** the difference between waiting (I/O) and computing (CPU), threads, processes, `asyncio`.
- **Task:** write a function `ask(seconds)` that imitates a request to a server with `time.sleep(seconds)`. Call it for 1, 2 and 3 seconds, first one after another and then in a `ThreadPoolExecutor` with three threads. Measure the time of both versions with `time.perf_counter()`.
- **Check yourself:** about 6 seconds one after another and 3 seconds in threads: the total time equals the longest wait. If the threads take 6 seconds too, `.result()` is called right after each `submit()`, so every request waits for the one before it. Threads usually don't speed up calculations in Python: those need processes.
- **Chapters:** [Introduction to concurrency](07_concurrency/01_concurrency_intro.ipynb) · [Processes](07_concurrency/04_multiprocessing.ipynb) · [`asyncio`](07_concurrency/06_asyncio.ipynb) · [Practice](practice/07_concurrency/index.md)

## Check yourself before web development

1. You created a variable in a notebook, wrote a file to disk and restarted the kernel. What is still there?
2. A 10% discount on a receipt of 201, in whole units, gives 181 or 180, depending on the formula: `201 - 201 // 10` or `201 * 90 // 100`. Why are the results different, and which one is correct?
3. An exception happened inside a `with open(...)` block. Will the file be closed, and will the exception disappear?
4. A program calculates the flooded area from four map tiles, but none of them was downloaded. Can the report say "0% flooded"?
5. A function has two decorators: one writes calls to a log, the other checks permissions. When does a rejected call get into the log?

<details markdown="1">
<summary>Answers</summary>

1. The file. Variables live in the memory of the process, so you have to create them again.
2. The `//` operator rounds down. The first formula rounds the discount (20.1 to 20), the second rounds the amount after the discount (180.9 to 180). The customer's rule decides which one is correct. Find it out and write it down as a test.
3. The file will be closed. The exception won't disappear: `with` closes the file and passes the exception on.
4. No. Zero means that there is data and no flooding. Here there is no data, so the share is unknown: the function should return `None`, and the report should say that 0 of 4 tiles arrived.
5. When the log is the outer decorator, that is, the one written above. If the permission check is the outer one, it stops the call before it reaches the log. Read more in [the Decorator pattern](05_oop/patterns/pattern_03_decorator.md).

</details>

After this book you can [continue with Django in English](https://nikoriak.dev/notes_chat_app/en/).

## Terms that are easy to confuse

| Terms | The difference |
| --- | --- |
| Parameter and argument | In `def total(price)` the name `price` is a parameter. In the call `total(45)` the value 45 is an argument. |
| Class and instance | A class describes data and methods. An instance is a separate object of that class with its own data. |
| Callback | In `sorted(rows, key=price)` we pass the function `price`, and the sorting algorithm calls it. |
| Hash and key | Different keys can have the same hash, and a dictionary still tells them apart. Assigning to the same key again replaces the value. |
| Iterable and iterator | You can go through a list many times. An iterator remembers its position, and it is exhausted at the end. |
| Thread and stream | A thread executes instructions. A stream supplies items to process. |
| Concurrency and parallelism | Concurrent tasks overlap in time even on one core. Parallel tasks run at the same moment on different cores. |

## After stage nine. Is Smachno delivering faster?

Yesterday’s trips took 10, 20 and 60 minutes. Today the log shows 10, 20 and a blank. Write one sentence you could defend to Iryna. What would you ask the dispatcher before comparing the two days?

<details><summary>Compare your conclusion with Anna’s note</summary>

“Yesterday’s average was 30 minutes. Today’s two recorded times average 15. What happened to the third trip?” If it took 90 minutes, today’s average is 40. If the order was cancelled before dispatch, only two trips were completed. Anna adds a count of completed trips to her report and separately counts those missing a delivery time.

</details>

On Monday Anna will have to make sense of two calls to the same village. If the log allowed just one entry per village per day, what would disappear? [Continue with Anna and Solomiia](https://nikoriak.dev/data-science-visualization/en/01_pandas_foundation/).
