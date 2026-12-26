---
title: "Learn Python from scratch: how to use this book"
description: "Learn Python with Anna as she writes a checkout program for a café. Choose Colab or a local environment and run your first notebook."
---

# Learn Python from scratch: how to use this book

**In short.** Start with one thing: install Python or open a notebook in Google Colab and run your first program. Then go through the chapters in order: each one adds a tool that was missing in the previous one. Do not only read the code, run it and change it.

[Українська](../../01_start/index.md) · **English** · [Book home](../index.md)

Anna has promised to write a program that prints receipts for Iryna’s café in Lviv. She opens her laptop and finds a dozen unfamiliar names. “Do I need Python, PyCharm, Jupyter and Colab just to add two prices?”

Maksym asks her a question. “When you press Run, which program actually executes your code?”

If you want to try the experiment now, open [Your first Python program: `print()`, REPL and running a script](01_first_program.ipynb) and choose **Open in Colab**. You can run the lesson in your browser. Continue in English through [Language Fundamentals and its projects](../practice/02_basics/index.md).

## Meet the people in the book

**Anna** used to manage shifts at Smachno, a café in Lviv. She knows how a busy shift works, down to the last missing receipt. She is learning how to express those rules in Python. When an idea fails, try to explain the failure before reading on.

**Iryna** owns the café. She wants to know how much the team earned, which waiter gets the tips and why a guest waited forty minutes. Each request gives Anna a reason to change her program.

**Maksym** is Anna’s friend and an experienced developer. He asks what will happen if the input changes. When you meet one of his questions, pause and make a prediction of your own.

## Choose where to run the code

You write **source code** in a **code editor**. The **Python interpreter** executes it. An **integrated development environment (IDE)** such as PyCharm brings the editor, a debugger and other development tools together.

A **Jupyter notebook** combines explanations, code cells and output. Its **kernel** is the process that executes the code and keeps track of variables between runs. Restart the kernel and those variables disappear, even if the old output is still on screen.

For the quickest start, use [Google Colab](colab.md). To work on your own computer, follow Anna’s route below. Choose one editor. You can leave the others for later.

1. [Install Python](install_python.md). Try an expression in the **Python REPL** (read–eval–print loop). Then save a **script** called `hello.py`. Find out how your terminal locates Python through `PATH`.
2. [Create a virtual environment](environment_setup.md). Create a **virtual environment** in `.venv` so the café project can have its own package versions. Run the same file again using that environment.
3. [Build a mental model of Python](python_mental_model.md). Trace a command from the terminal to the interpreter. This helps when a package works in one place and seems to disappear in another.
4. [Explore the Zen of Python](zen_of_python.md). Try `import this`. Pick one idea you can explain with an example.
5. Open the project in [PyCharm](pycharm.md) or [VS Code](vscode.md). Select the interpreter in `.venv`.
6. [Run Jupyter locally](jupyter.md) if you want to work with notebooks on your own computer. Check which kernel is active.
7. [Write your first program](01_first_program.ipynb). Compare an interactive prompt with a script, repair a broken line and print the café’s first receipt.
8. Use [troubleshooting](troubleshooting.md) if the terminal cannot find Python, a package fails to install or Git cannot update the project.

## Where the story goes

| Folder | What Anna learns |
| --- | --- |
| `docs/01_start/` | Run a script and a notebook, then explain where the output came from. |
| `docs/02_basics/` | Read receipts, handle errors and save records as JSON, CSV or NDJSON. |
| `docs/03_functions/` | Turn repeated work into functions and compose a data processing pipeline for deliveries. |
| `docs/04_program/` | Split a report into modules, manage files and test the results. |
| `docs/05_oop/` | Use classes to model orders and encapsulate the rules for changing their state. |
| `docs/06_algorithms/` | Compare search algorithms and see how running time grows with input size. |
| `docs/07_concurrency/` | Distinguish I/O-bound tasks from CPU-bound tasks and choose between threads, processes and `asyncio`. |

The [learning map](../learning_path.md) follows all nine stages. You will also find short exercises in `docs/practice/`, reference material in `docs/reference/`, diagrams in `docs/interactive/`, working projects in `projects/` and sample datasets in `data/`.

## Keep a local copy

Git records the history of a project. Cloning makes a local copy with that history. If you have Git installed, run these commands in a terminal such as PowerShell on Windows.

```bash
git clone https://github.com/NikoriakViktor/python-fundamentals.git
cd python-fundamentals
```

Make a copy of a notebook before changing it so you can compare your experiment with the original.

## Read a notebook like an experiment

Run cells from top to bottom. Before each run, write down what you expect. Change one price or one word. If the result surprises you, find the earliest line where your prediction diverged from what happened. From the second part onward, practice notebooks include checks and worked solutions you can reveal.

Maksym restarts the kernel. Anna can still see yesterday’s total. She types `print(coffee_price + cheesecake_price)` in a new cell and gets a `NameError`. “What survived the restart?” he asks.

Find the cell that gives a price its name and run it again. The saved page can show old output even when the running process has forgotten the name. Once you can reproduce the receipt from a fresh start, move on to [variables and types](../02_basics/01_variables_and_types.ipynb).

[Start the first notebook in English](01_first_program.ipynb)
