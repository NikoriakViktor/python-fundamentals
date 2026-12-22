---
description: "Trace a script from the shell to the interpreter, compare PATH and sys.path, and diagnose a package that imports in only one environment."
---

# How Python runs your code and finds imports

[Українська](../../01_start/python_mental_model.md) · **English** · [Getting started](index.md)

“It’s installed. I can see it.” Anna points to the terminal. Her editor still reports `ModuleNotFoundError`.

“What would have to be the same in both windows for that to surprise you?” Maksym asks.

Anna writes down three things to compare. Which interpreter is running? Where does it look for imports? Where did pip put the package?

## Follow a single command

When you enter `python hello.py` in an activated environment, the shell resolves the command and starts a **process**. The interpreter reads the script, compiles its source into bytecode and executes the instructions. An unhandled syntax error in the file stops that compilation before any statement in the file runs.

In CPython, imported modules can leave cached bytecode in `__pycache__`. The absence of that folder beside a directly executed script tells you very little about whether the script ran.

## Compare two runs of the same file

Save the next block as `where_am_i.py` beside `hello.py`. These are diagnostic tools. You can use the script now and return to the import syntax later.

```python
import os
import sys
from importlib.util import find_spec

print("Interpreter:", sys.executable)
print("Working directory:", os.getcwd())
print("Environment:", sys.prefix)
print("Base installation:", sys.base_prefix)
print("First import location:", sys.path[0])
print("pandas:", find_spec("pandas"))
```

First run the file with the interpreter you used before creating the virtual environment. Then run it with the project interpreter. In the project folder on Windows use `.\.venv\Scripts\python.exe where_am_i.py`. On macOS or Linux use `.venv/bin/python where_am_i.py`.

**Predict first.** If both runs read the same script, which lines could still differ?

The executable and environment paths can differ. A package available to one interpreter may be missing from the other. A result of `None` means this interpreter could not locate the module. A module specification tells you where Python found a candidate. Importing it can still fail while its code runs.

## Two searches with similar names

| Question | Where to look |
| --- | --- |
| What command starts when I type `python`? | Shell command resolution, including `PATH` |
| Which interpreter started? | `sys.executable` |
| Where does Python look for file-based modules? | `sys.path` |
| Where does a relative data path such as `orders.csv` start? | The process’s working directory |
| Which pip belongs to this interpreter? | `python -m pip --version` |

When a script is run normally, its directory is usually first on the module search path. The working directory can be different. This distinction explains how Python can import a helper beside your script yet fail to open a CSV you expected it to find there.

## A module with the wrong name

Anna saves a quick experiment as `random.py`. A nearby script tries to import the standard library module `random` and gets unexpected behavior. Maksym asks her to check the location before installing anything.

```python
import random
print(random.__file__)
```

If the path points to your own experiment, rename that file and restart the process. An interpreter can reuse a module already loaded in memory.

## One check across four environments

In an editor, run the diagnostic file with the project’s Run action. In Jupyter or Colab, run `import sys` and `print(sys.executable)` in a cell. Local Jupyter can use the project environment if its kernel is selected. A hosted Colab runtime has its own filesystem.

Anna compares the two paths and finds that her editor selected the system installation. She selects the project interpreter and runs the same file again. What would you check next if the paths matched but the import still failed?

[The Zen of Python](zen_of_python.md) · [Python module search path](https://docs.python.org/3/tutorial/modules.html#the-module-search-path)
