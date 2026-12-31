---
title: "Python Fundamentals: a free online book for beginners"
description: "This is a free book for learning Python from scratch: from the first program to classes, algorithms and threads."
---

# Python Fundamentals: a free online book for beginners

**In short.** This is a free book for learning Python from scratch: from the first program to classes, algorithms and threads. Read every chapter here or run it in Google Colab, then try the exercises, which check themselves and have solutions.

![The Python logo and a line from the Zen of Python: Now is better than never](../assets/img/now-is-better-than-never.webp){ width="1400" height="764" style="height:auto;border-radius:12px" }

[Українська](../index.md) · **English**

A free, hands-on book by [Viktor Nikoriak](https://nikoriak.dev/about/).

Anna used to manage shifts at Smachno, a café in Lviv. Now she’s learning Python. Iryna, the owner, asks her to print a receipt, then to put together a report for each shift. Then the café starts delivering orders. Each request changes what Anna needs her program to do.

Maksym, a developer and friend, asks her to predict what will break before she changes the code. Try each prediction yourself, then run the notebook.

At Smachno, Anna learns to check every receipt. At a charity, Solomiia brings her two entries from a single morning. In [Chapter 1 of Data Science and Visualization](https://nikoriak.dev/data-science-visualization/en/01_pandas_foundation/), it’s Anna’s turn to decide when to offer a hint and when to give Solomiia time.

## Where would you like to start?

- **I want to run Python now.** Open [Your first Python program: `print()`, REPL and running a script](01_start/01_first_program.ipynb) in Google Colab. Change a price and watch the receipt update.
- **I want to work on my computer.** [Install Python](01_start/install_python.md), [create a virtual environment](01_start/environment_setup.md) and choose [PyCharm](01_start/pycharm.md) or [VS Code](01_start/vscode.md).
- **I already have Python, but something is wrong.** Compare [how Python finds packages](01_start/python_mental_model.md) with what happens in your terminal. Then try the [troubleshooting guide](01_start/troubleshooting.md).

## What changes as you learn?

Suppose a customer cancels an order. Anna enters zero instead of removing it from the day’s payments. The revenue still looks right. What happens to the average purchase?

“Three bills came to 60, 90 and 120 hryvnias. I replaced the cancelled 90 with zero. Revenue is 180. We’re done.”

“And the average paid bill?”

“Sixty… Hang on. One guest paid 60 and the other paid 120. How did I get the same average as if they’d both just had coffee for 60?”

Maksym set out three saucers. “Put a coin on each one that brought Iryna money.”

“Two coins. Divide by two! I counted every row. Iryna asked about paid bills. That’s 90.”

“That two on the bottom of the fraction is the denominator. Who goes in it if Iryna asks what fraction of orders were cancelled?”

Anna slid the third saucer back. “We need this one now. One out of three.”

Each step of the [learning path](learning_path.md) has one task with the expected result. You will find a reason to move from values to functions, from functions to objects, and from a working program to one that handles a busy shift.

## Choose a chapter

The examples target Python 3.12. Start with a prediction, then run the notebook and explain the result in your own words.

| Chapter | Question | Practice |
| --- | --- | --- |
| [Getting Started](01_start/index.md) | What runs my code? | [First receipt](01_start/01_first_program.ipynb) |
| [Language Fundamentals](02_basics/01_variables_and_types.ipynb) | Why did the total change? | [43 exercises and three projects](practice/02_basics/index.md) |
| [Functions](03_functions/01_functions.ipynb) | Which calculation can we reuse? | [36 exercises](practice/03_functions/index.md) |
| [Programs: modules, exceptions, files](04_program/01_modules_stdlib.ipynb) | What happens when a file is missing? | [32 exercises](practice/04_program/index.md) |
| [Functional Python](03_functions/04_function_objects.ipynb) | How do we add a rule without another `elif`? | [Exercises 3–7](practice/03_functions/index.md) |
| [Reliable programs](04_program/07_context_managers.ipynb) | Who cleans up when a payment fails? | [Exercises 4–7](practice/04_program/index.md) |
| [Object-Oriented Programming](05_oop/01_classes.ipynb) | Who can close a shift? | [36 exercises](practice/05_oop/index.md) |
| [Algorithms and Data Structures](06_algorithms/01_big_o.ipynb) | How much work does a lookup take? | [36 exercises](practice/06_algorithms/index.md) |
| [Concurrency](07_concurrency/01_concurrency_intro.ipynb) | Which waits can overlap? | [20 exercises](practice/07_concurrency/index.md) |

Explore [patterns by problem](05_oop/patterns/index.md), the [flood mapping lab](07_concurrency/05_flood_pipeline_lab.ipynb) or the [interactive diagrams](interactive/index.md).

[Source code and notebooks](https://github.com/NikoriakViktor/python-fundamentals) · [Text license](https://creativecommons.org/licenses/by/4.0/) · [Code license](https://github.com/NikoriakViktor/python-fundamentals/blob/main/LICENSE)
