---
title: "Python learning path for beginners: nine steps with tasks"
description: "Learn Python in this order: run a program, types and loops, functions, modules and files, functional style, tests, classes, algorithms, concurrency."
---

# Python learning path for beginners: nine steps with tasks

**In short.** Learn Python in this order: run a program, types and loops, functions, modules and files, functional style, tests, classes, algorithms, concurrency. Every step has a task: if you can solve and explain it, go on.

[Українська](../learning_path.md) · **English** · [Book home](index.md)

“I can run every cell,” Anna says. “What if Iryna asks for something different tomorrow?”

Maksym closes the notebook. “Let’s change one thing about yesterday’s order. What do you expect to happen?”

Try the question before reading the next paragraph. All nine sections are available in English. Use the exercises to check your predictions.

## 1. Run a program from a clean start

Iryna sees yesterday’s price. Anna has edited the file, but which copy did she run?

**Check your understanding.** Add a shift label, save the change and restart the kernel. Recreate the receipt from the first cell. Explain how an old output can survive the loss of every variable.

**What comes next?** The tablet sends the price as the text `"55"`. How can Anna add one hryvnia?

[Your first Python program: `print()`, REPL and running a script](01_start/01_first_program.ipynb) · [Jupyter kernels](01_start/jupyter.md)

## 2. Turn receipts into a report

The till sends three lines. The first says 55, the second says “cancelled” and the third says 70. Anna replaces the cancellation with zero. “How many customers paid?” asks Maksym.

**Check your understanding.** Explain why the revenue is 125 in both versions, but the average is either 62.50 or 41.67. What should an empty shift display?

**What comes next?** Iryna wants the same report for every weekend. Which part stays the same?

[Variables and types](02_basics/01_variables_and_types.ipynb) · [Read and process files](02_basics/10a_files_basics.ipynb) · [Practice and projects](practice/02_basics/index.md)

## 3. Turn repeated code into a function

Iryna wants a report for Saturday, then for Sunday. Anna copies the cell and forgets to change one name, so Sunday shows Saturday’s revenue. “What is the same in these two cells, and what is different?” asks Maksym.

**Check your understanding.** Write one function with a parameter and call it twice. Pass an empty list. What does the code that called the function receive from `print`, and what from `return`?

**What comes next?** Can Iryna run this calculation without Anna’s notebook?

[Functions](03_functions/01_functions.ipynb) · [Namespaces](03_functions/03_namespaces_legb.ipynb) · [Practice](practice/03_functions/index.md)

## 4. Build a program from modules

Importing a calculation unexpectedly prints yesterday’s report. “When did you ask it to open a file?”

**Check your understanding.** Separate the calculation from the entry point. Import it without touching a file. Distinguish a missing file from a valid shift with no payments.

**What comes next?** Every week Iryna brings a new promo code. Can you add a rule without one more `elif`?

[Modules](04_program/01_modules_stdlib.ipynb) · [Exceptions](04_program/03_exceptions.ipynb) · [Files and JSON](04_program/05_files_json.ipynb) · [Practice](practice/04_program/index.md)

## 5. Compose functions

Anna mixes permissions, file access and discounts in one report. “Can you verify a discount before the file arrives?”

**Check your understanding.** Apply a 10% discount to 200, then add a delivery fee of 30. Reverse the steps. Explain the difference between 210 and 207. Which rule must Iryna clarify? Try passing the steps as functions.

**What comes next?** A payment fails in the middle of an order. Who puts back everything that the function has already changed?

[Functions as objects](03_functions/04_function_objects.ipynb) · [A pipeline of functions](03_functions/13_function_pipeline.ipynb) · [Pricing project](03_functions/04_first_class_functions.ipynb) · [Practice](practice/03_functions/index.md)

## 6. Make the program reliable

On Friday Anna simplifies the taxi tariff and checks one long ride. On Monday short rides cost less than the minimum price. “Which ride did you not check?” asks Maksym.

**Check your understanding.** Write the minimum price as a test, then break the tariff on purpose and read what pytest says. Who closes the file if an exception happens in the middle of a `with` block?

**What comes next?** Two tills share the program. How can one close without shutting down the other?

[Context managers](04_program/07_context_managers.ipynb) · [Testing with pytest](04_program/09_pytest.ipynb) · [Type hints](04_program/10_type_hints.ipynb) · [mypy](04_program/10a_mypy.ipynb) · [Practice](practice/04_program/index.md)

## 7. Model state with objects

Three functions share a list of receipts and a flag that says whether a shift is open. One forgets to check the flag. “Who should enforce that rule?”

**Check your understanding.** Close one shift and try to add a receipt to both. Explain which state belongs to each instance and why a discount calculation can remain a standalone function.

**What comes next?** The dispatcher now has a hundred thousand orders. Why does finding an order take longer every week?

[Classes](05_oop/01_classes.ipynb) · [Encapsulation](05_oop/05_encapsulation.ipynb) · [Composition](05_oop/patterns/pattern_03_composition.md) · [Practice](practice/05_oop/index.md)

## 8. Choose a data structure

Anna indexes orders by number. Searches speed up, but an order disappears. “Can two restaurants both issue order 17?”

**Check your understanding.** Build a key from the restaurant and order number. Compare the cost of building an index with the cost of searching repeatedly.

**What comes next?** A lookup takes milliseconds. The report still takes thirty seconds. Where does the time go?

[Big O](06_algorithms/01_big_o.ipynb) · [Hash tables and keys](06_algorithms/04_hashing_dispatcher.ipynb) · [Algorithm reference](06_algorithms/algorithms_reference.md) · [Practice](practice/06_algorithms/index.md)

## 9. Coordinate concurrent work

Three restaurants take one, two and three seconds to reply. Occasionally the slowest one never answers. “Can Iryna use a partial report?”

**Check your understanding.** Explain why sequential waits take about six seconds and overlapping waits can take about three. Set a timeout and label incomplete results. Measure CPU work separately.

**What comes next?** Iryna wants the report in a browser. Which functions can you keep, and where should the application check the user’s permissions?

[Concurrency](07_concurrency/01_concurrency_intro.ipynb) · [Flood mapping lab](07_concurrency/05_flood_pipeline_lab.ipynb) · [Asyncio](07_concurrency/06_asyncio.ipynb) · [Concurrency exercises](practice/07_concurrency/index.md) · [Continue with Django in English](https://nikoriak.dev/notes_chat_app/en/)

## Before you build a web application

Restart the kernel after the first receipt. Which names disappear? Which files can you still open? Then follow [a request through two middleware layers](05_oop/patterns/pattern_03_decorator.md). Where would you check permissions if the log must include rejected requests?

| Terms | Explain the difference |
| --- | --- |
| Parameter and argument | In `def total(price)`, price names a parameter. In `total(45)`, 45 is the argument. |
| Class and instance | Two tills share a class. Each instance keeps its own receipts. |
| Callback | In `sorted(rows, key=price)`, the caller supplies a function and the sorting algorithm calls it. |
| Hash and key | Unequal keys can share a hash. Assigning to the same key again replaces its value. |
| Iterable and iterator | A list can supply a fresh iterator. The iterator remembers its position. |
| Thread and stream | A thread executes instructions. A stream supplies data. |
| Concurrency and parallelism | Waiting periods can overlap on a single core. Parallel operations execute at the same instant. |
