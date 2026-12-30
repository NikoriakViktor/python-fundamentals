---
title: "How Python runs your code: interpreter, PATH, sys.path, pip"
description: "What happens when you run python hello.py: PATH finds the interpreter, code becomes bytecode, import searches sys.path. Fix ModuleNotFoundError for good."
---

# How Python runs your code: interpreter, PATH, `sys.path`, `pip`

**In short.** The command `python hello.py` starts the interpreter: it turns the text into bytecode, and the Python virtual machine runs it. `import` looks for libraries in the folders of the list `sys.path`, so it does not see a package installed for another Python.

[Українська](../../01_start/python_mental_model.md) · **English** · [Getting started](index.md)

“It’s installed. I can see it.” Anna points to the terminal. Her editor still reports `ModuleNotFoundError`.

“What would have to be the same in both windows for that to surprise you?” Maksym asks.

Anna writes down three things to compare. Which interpreter is running? Where does it look for imports? Where did pip put the package?

**In short.** The terminal finds a file called `python` through `PATH` and starts it as a process. That process compiles your file to bytecode and executes it. When it reaches `import`, it searches the folders in `sys.path`. Every interpreter has its own list, so the same file can work with one Python and fail with another.

## The experiment: one file, three interpreters

Anna saves this as `hello.py`:

```python
import sys

print("Python:", sys.executable)
import requests
print("requests", requests.__version__, "from", requests.__file__)
```

Next to it there are two [virtual environments](environment_setup.md). She installed `requests` into `.venv`. The other one, `other_env`, is empty.

🤔 **Predict first.** She runs the same file with the system Python, then with `.venv`, then with `other_env`. How many different results will she see?

<details markdown="1">
<summary>Check yourself</summary>

Three:

```text
$ python3 hello.py
Python: /usr/bin/python3
requests 2.31.0 from /usr/lib/python3/dist-packages/requests/__init__.py

$ .venv/bin/python hello.py
Python: …/cafe/.venv/bin/python
requests 2.34.2 from …/cafe/.venv/lib/python3.12/site-packages/requests/__init__.py

$ other_env/bin/python hello.py
Python: …/cafe/other_env/bin/python
Traceback (most recent call last):
  File "…/cafe/hello.py", line 4, in <module>
    import requests
ModuleNotFoundError: No module named 'requests'
```

This Ubuntu computer had an older `requests` for the system’s own use. Without it, the first run would fail like the third.

</details>

The file did not change. The interpreter did, and with it the place where imports are looked up. The rest of this chapter explains each step.

## Program, process, interpreter

`hello.py` is text. The processor cannot execute it. The **interpreter** can: it is an ordinary program, a file on your disk.

| Where | The interpreter’s file |
|---|---|
| system Python on Linux | `/usr/bin/python3` |
| environment on macOS, Linux | `.venv/bin/python` |
| environment on Windows | `.venv\Scripts\python.exe` |

When the file is started, the operating system creates a **process**, a running program with its own memory. When the process ends, its variables are gone.

## Step 1: the shell finds `python`

You type `python hello.py`. The shell goes through the folders in **`PATH`** from left to right and starts the first `python` it finds. Activating an environment puts its folder at the front:

```text
before activation:     python not found
after activation:      …/cafe/.venv/bin/python
first folder in PATH:  …/cafe/.venv/bin
```

That is all activation does. The language stays the same, and nothing is installed.

An editor does not search `PATH`. It starts the interpreter chosen in the project settings by its full path. So the terminal and the Run button can use different ones: see [PyCharm](pycharm.md) and [VS Code](vscode.md).

## Step 2: text becomes bytecode

Python does not read a line, run it and read the next. First it compiles the **whole file** into simple instructions called **bytecode**. Then it executes them one by one. You can look at them:

```python
import dis

dis.dis(compile('print("Hello!")', "hello.py", "exec"))
```

```text
  0           0 RESUME                   0

  1           2 PUSH_NULL
              4 LOAD_NAME                0 (print)
              6 LOAD_CONST               0 ('Hello!')
              8 CALL                     1
             16 POP_TOP
             18 RETURN_CONST             1 (None)
```

Find the name, take the text, call the function. This is the output of Python 3.12. Other versions use slightly different instructions.

### Python already calculates while it compiles

🤔 **Predict first.** In the [first program](01_first_program.ipynb) Anna added the price of a coffee and the price of a cheesecake. Will the bytecode of `55 + 70` contain two prices and an addition?

```python
import dis

dis.dis(compile("55 + 70", "<receipt>", "eval"))
```

```text
  0           0 RESUME                   0

  1           2 RETURN_CONST             0 (125)
```

<details markdown="1">
<summary>Check yourself</summary>

No. There is only the ready constant 125. Both numbers are known in advance, so CPython evaluates the expression while compiling it. This optimization is called **constant folding**.

</details>

### Interpreted or compiled?

Python is usually called an **interpreted language**. The reason is not that nothing is compiled: your file is compiled to bytecode. The reason is that you start a program straight from its source file, without a separate step such as “build an exe”.

### First compile, then run

In the first program one missing quote stopped the whole file. Now you can explain why.

🤔 **Predict first.** In `bad.py` the second line has no closing bracket. Will the first line print?

```python
print("first line")
print("second"
```

<details markdown="1">
<summary>Check yourself</summary>

No. Compilation stops before anything runs:

```text
  File "…/cafe/bad.py", line 2
    print("second"
         ^
SyntaxError: '(' was never closed
```

A `NameError` behaves differently. It appears only when execution reaches its line, so the lines above it have already printed.

</details>

The folder `__pycache__` holds the bytecode of *imported* modules, so that Python can skip compiling them next time. After running `use.py`, which imports `greet.py`, it contained one file: `greet.cpython-312.pyc`. You can delete the folder safely.

## Step 3: `import` searches `sys.path`

```python
import sys

for folder in sys.path:
    print(folder)
```

With the project’s `.venv` this prints:

```text
…/cafe
/usr/lib/python312.zip
/usr/lib/python3.12
/usr/lib/python3.12/lib-dynload
…/cafe/.venv/lib/python3.12/site-packages
```

1. **The folder of the script.** Your own files.
2. **The standard library.** `json`, `statistics` and others that came with Python.
3. **`site-packages`.** Libraries installed by pip. Each environment has its own.

The first match wins. If there is none, you get `ModuleNotFoundError`.

### A file with the wrong name

Your folder comes first. Anna called an experiment `statistics.py`, and the standard module became invisible:

```text
AttributeError: module 'statistics' has no attribute 'mean'
```

`print(statistics.__file__)` shows the path of the module Python really took. If it is your own file, rename it and start again.

## Step 4: pip puts packages on one shelf

`pip install` does not install “on the computer”. It installs into the `site-packages` of the interpreter that pip itself belongs to. The first line of the `pip` script says which one:

```text
#!…/cafe/.venv/bin/python3
```

If `pip` and `python` in your terminal come from different places, the package lands on the wrong shelf. This form removes the doubt:

```bash
python -m pip install requests
```

It means: run the pip that belongs to *this* `python`.

## `PATH` and `sys.path` are different lists

| Question | Where to look |
| --- | --- |
| What command starts when I type `python`? | `PATH`, read by the shell |
| Which interpreter started? | `sys.executable` |
| Where does Python look for modules? | `sys.path` |
| Where does a relative path such as `orders.csv` start? | the working directory, `os.getcwd()` |
| Which pip belongs to this interpreter? | `python -m pip --version` |

The script’s folder and the working directory can be different. That is why Python can import a helper beside your script and still fail to open a CSV in the same place.

## A diagnostic script

Save this as `where_am_i.py` and run it wherever something “does not see” a package:

```python
import os
import sys
from importlib.util import find_spec

print("Interpreter:", sys.executable)
print("Working directory:", os.getcwd())
print("Environment:", sys.prefix)
print("Base installation:", sys.base_prefix)
print("First import location:", sys.path[0])
print("requests:", "found" if find_spec("requests") else "not found")
```

```text
Interpreter: …/cafe/other_env/bin/python
Working directory: …/cafe
Environment: …/cafe/other_env
Base installation: /usr
First import location: …/cafe
requests: not found
```

The first line and the last one explain Anna’s editor: it had selected the wrong environment.

## Notebooks: the same model

In Jupyter the browser only displays cells. A **kernel**, a separate Python process, executes them. Run `import sys; print(sys.executable)` in a cell to see which one, and install packages with `%pip install`, which uses the kernel’s own Python. [Jupyter](jupyter.md) shows how to connect a project environment. In [Google Colab](colab.md) the kernel runs on a Google computer, so it cannot see your files or packages.

## How to fix `ModuleNotFoundError`

1. Print `sys.executable` in the place where the import fails. Is it the project’s `.venv`? If not, choose the right interpreter or kernel.
2. Run `python -m pip show <name>` with the same Python. If the package is missing, install it with `python -m pip install <name>`.
3. Compare the names. Some packages are imported under another name: you install `beautifulsoup4` and import `bs4`.
4. In a notebook, restart the kernel.

## Check your understanding

<details markdown="1">
<summary>pip reported success, and the import still fails. Why?</summary>

pip belongs to one interpreter and the program ran with another. Compare `sys.executable` with `python -m pip --version`.

</details>

<details markdown="1">
<summary>Why does a syntax error on the last line stop the first line from printing?</summary>

The whole file is compiled before any of it runs.

</details>

<details markdown="1">
<summary>Python compiles your code to bytecode. Why is it still called an interpreted language?</summary>

The compilation happens by itself at the moment you start the program. You run the source file directly, and the Python virtual machine executes the bytecode, not the processor.

</details>

<details markdown="1">
<summary>Do you have to activate an environment to use it?</summary>

No. `.venv/bin/python hello.py` works without activation. An editor does exactly that.

</details>

## Next

Anna knows what runs her code. How should she *write* it, so that someone else can read it? [The Zen of Python](zen_of_python.md)

**Python documentation:** [Module search path](https://docs.python.org/3/tutorial/modules.html#the-module-search-path) · [`sys.path`](https://docs.python.org/3/library/sys.html#sys.path) · [`venv`](https://docs.python.org/3/library/venv.html) · [`dis`](https://docs.python.org/3/library/dis.html)
