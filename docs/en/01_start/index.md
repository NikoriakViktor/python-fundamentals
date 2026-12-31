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

“Maksym, yesterday I wrote my first line. Today I want to add a second one. What do I open?”

“Where did you save the first one?”

At closing time Iryna puts the receipts in a labelled folder. Tomorrow she can find a particular receipt and check the total. A **file** keeps what you wrote. A **folder** helps you find that file tomorrow.

For a quick experiment, [work in your browser](colab.md). On your own computer, start with the first two steps. The rest can wait.

1. [Install Python](install_python.md), create a folder called `cafe` and save `hello.py` inside it. Run it, change the greeting and run it again.
2. [Write your first program](01_first_program.ipynb). Find out why a file sometimes says nothing, repair a broken line and print the café’s first receipt.
3. [Return to the café folder](environment_setup.md). Give the program a separate place for its extra tools.

4. [Build a mental model of Python](python_mental_model.md). Trace a command from the terminal to the interpreter. This helps when a package works in one place and seems to disappear in another.
5. [Explore the Zen of Python](zen_of_python.md). Try `import this`. Pick one idea you can explain with an example.
6. Open the project in [PyCharm](pycharm.md) or [VS Code](vscode.md). Select the interpreter in `.venv`.
7. [Run Jupyter locally](jupyter.md) if you want to work with notebooks on your own computer. Check which kernel is active.
8. [Open a notebook in Google Colab](colab.md) when the computer in front of you has no Python.
9. Use [troubleshooting](troubleshooting.md) if the terminal cannot find Python, a package fails to install or Git cannot update the project.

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

You can read the book on this site without downloading anything. A copy is useful when you want to open the notebooks on your own computer, in [Jupyter](jupyter.md) or in an editor. The whole book is one folder on GitHub. There are two ways to get it. If you are just starting, take the first one.

### Option 1. Without Git: download an archive

1. Open [the book’s page on GitHub](https://github.com/NikoriakViktor/python-fundamentals). You do not need an account.
2. Above the list of files press the green button **Code**, and in the menu press **Download ZIP**. The file `python-fundamentals-main.zip` appears in your Downloads folder. A **ZIP archive** is one packed folder. You have to unpack it before you can use it.
3. Unpack the archive.
    - **Windows.** Right-click the file, choose **Extract all** and press **Extract**. A folder opens, and inside it there is another one with the same name. You need the inner one.
    - **macOS.** Double-click the file. Safari often unpacks the archive by itself, and then the folder is already in Downloads.
    - **Linux.** Right-click the file and choose the item that extracts it.
4. Rename the folder `python-fundamentals-main` to `python-fundamentals` and move it to your home folder, next to `cafe`. The [step about the `cafe` folder](install_python.md#cafe) shows how to open the home folder.

**How to know it worked.** Open `python-fundamentals`. Inside you should see the folders `docs` and `data` and the file `README.md`. If there is only one more folder called `python-fundamentals-main`, move that one instead.

The archive is a snapshot of the book as it is today. When new chapters appear, download it again.

### Option 2. With Git

**Git** records the history of a project. **Cloning** makes a local copy with that history. You can update a clone with one command, so choose this if you already use Git or want to get used to it.

First check whether you have Git. Open a **terminal** (PowerShell on Windows) and type:

```bash
git --version
```

If the answer is `git version` and a number, you are ready. If the command was not found, install Git:

- **Windows.** Download the installer from [git-scm.com](https://git-scm.com/install/windows), run it and accept what it suggests. Then open a **new** PowerShell window.
- **macOS.** The command `git --version` offers to install Apple’s developer tools, which include Git. Agree and wait until it finishes. If no window appears, type `xcode-select --install`.
- **Ubuntu or Debian.** Run `sudo apt install git`.

Now go to your home folder and clone the book:

```bash
cd ~
git clone https://github.com/NikoriakViktor/python-fundamentals.git
cd python-fundamentals
```

**How to know it worked.** Type `ls`. The list should include `docs`, `data` and `README.md`. If the folder from the archive already has this name, `git clone` refuses to write into it: rename the old one first.

### What next

The book is now in the folder `python-fundamentals`, and your programs are in `cafe`. We open the first notebook of the book in the chapter on [Jupyter](jupyter.md#first-notebook).

Make a copy of a notebook before changing it so you can compare your experiment with the original.

## Read a notebook like an experiment

Run cells from top to bottom. Before each run, write down what you expect. Change one price or one word. If the result surprises you, find the earliest line where your prediction diverged from what happened. From the second part onward, practice notebooks include checks and worked solutions you can reveal.

Maksym restarts the kernel. Anna can still see yesterday’s total. She types `print(coffee_price + cheesecake_price)` in a new cell and gets a `NameError`. “What survived the restart?” he asks.

“I thought if I could see the total, the notebook still knew the prices. Now I can’t even tell yesterday’s receipt from a fresh one.”

“Raise the coffee price by one hryvnia. Don’t run anything yet. Did the total change?”

“No. It’s like a printed receipt. Changing the price tag won’t change the paper. I have to run the line that sets the price and then the calculation.”

“The number under the cell is its output. The values available right now are part of the kernel’s current state.”

Anna changed the price of the dessert and wrote the total she expected on her palm. She restarted the kernel, ran the cells from the top and opened her hand.

Find the cell that gives a price its name and run it again. The saved page can show old output even when the running process has forgotten the name. Once you can reproduce the receipt from a fresh start, move on to [variables and types](../02_basics/01_variables_and_types.ipynb).

[Start the first notebook in English](01_first_program.ipynb)
