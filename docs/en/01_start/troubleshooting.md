---
title: "Common Python errors: NoneType, NameError, ModuleNotFoundError"
description: "Fix common Python errors: python not found, SyntaxError in the editor, NameError, 'NoneType' object errors, ModuleNotFoundError, notebook and Git issues."
---

# Common Python errors: NoneType, NameError, ModuleNotFoundError

**In short.** First find out which Python is running: `python --version` and `python -c "import sys; print(sys.executable)"`. If the path does not lead into `.venv` of your project, activate the environment. This removes most `ModuleNotFoundError` errors.

[Українська](../../01_start/troubleshooting.md) · **English** · [Getting started](index.md)

“The café report stopped working,” Anna says. Maksym asks, “Did the terminal fail to start Python, did Python fail to load a package, or did the program fail after it started?”

**In short.** Keep the exact message and read its **last line** first. It names the kind of error. The lines above it show where the error happened. Then decide which part of the chain broke:

| What you see | Which part broke | Where to look |
|---|---|---|
| `command not found`, “not recognized” | the terminal did not find Python | [Python will not start](#python-will-not-start) |
| `can't open file` | Python started, the file was not found | [Python will not start](#python-will-not-start) |
| `SyntaxError`, `IndentationError` | Python could not read the code | [Errors the editor underlines](#editor-errors) |
| `NameError`, `TypeError`, `AttributeError` | the program started and stopped on one line | [Errors while the program runs](#runtime-errors) |
| `ModuleNotFoundError` | this interpreter does not have the package | [A package works in one window only](#packages) |

## Python will not start

On Windows, try `py --version` and `Get-Command py` in PowerShell. On macOS or Linux, try `python3 --version` and `command -v python3`. If one of them prints a version, use that command. If none does, [install Python](install_python.md).

If you see a prompt marked `>>>`, you are already inside Python. Enter `exit()` before typing shell commands.

```text
$ python3 nofile.py
python3: can't open file '…/cafe/nofile.py': [Errno 2] No such file or directory
```

Here Python works. It looked for the file in the folder shown in the message. Go to the right folder with `cd`, or check the name: a script saved as `hello.py.txt` needs its real extension corrected.

## Errors the editor underlines { #editor-errors }

An editor marks a line in red before you run anything. It has found code that Python cannot read:

```python
price = 55
if price > 50
    print("expensive")
```

```text
  File "…/cafe/syn.py", line 2
    if price > 50
                 ^
SyntaxError: expected ':'
```

The arrow points to the place where Python gave up. If that line looks correct, check the one above it for a bracket or quotation mark that was never closed.

```text
  File "…/cafe/ind.py", line 2
    print("open")
    ^
IndentationError: expected an indented block after 'if' statement on line 1
```

After a line that ends with `:`, the next one needs an indent of four spaces.

What if an `import` is underlined, but the program runs? Then the code is fine and the editor uses another interpreter. Choose the project’s `.venv` in [PyCharm](pycharm.md) or [VS Code](vscode.md).

## Errors while the program runs { #runtime-errors }

### `NameError`: Python does not know the name

```text
    print(cofee_price)
          ^^^^^^^^^^^
NameError: name 'cofee_price' is not defined. Did you mean: 'coffee_price'?
```

Check the spelling, capital letters and whether the assignment ran before this line.

### `'NoneType' object …`: there is no value

Anna writes a function that adds up a bill and then adds 10 for delivery:

```python
def total(prices):
    print(sum(prices))

bill = total([55, 70])
print(bill + 10)
```

🤔 **Predict first.** The function shows 125. What does the last line print?

<details markdown="1">
<summary>Check yourself</summary>

```text
125
Traceback (most recent call last):
  File "…/cafe/none.py", line 5, in <module>
    print(bill + 10)
          ~~~~~^~~~
TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
```

The function *printed* the sum but did not *return* it. A function without `return` gives back `None`, and `NoneType` is the type of `None`. Replace `print(sum(prices))` with `return sum(prices)`.

</details>

The word `NoneType` always asks the same question: **where did this variable get `None`?**

| Code | Message | Why the value is `None` |
|---|---|---|
| `bill + 10` | `unsupported operand type(s) for +: 'NoneType' and 'int'` | the function has no `return` |
| `prices = prices.sort()`, then `prices[0]` | `'NoneType' object is not subscriptable` | `sort()` changes the list and returns `None`; write `prices.sort()` alone |
| `match = re.search("tea", "coffee 55")`, then `match.group()` | `'NoneType' object has no attribute 'group'` | nothing was found; check `if match is not None` first |

The error appears where the value is *used*. The cause is the earlier line where it was *assigned*.

### `TypeError`: text and number together

```text
    print("Total: " + 125)
          ~~~~~~~~~~^~~~~
TypeError: can only concatenate str (not "int") to str
```

Use an f-string: `print(f"Total: {125}")`.

### `AttributeError` in a standard module

Anna saves her experiment as `random.py`. In a neighbouring file she imports `random`, and gets this:

```text
AttributeError: module 'random' has no attribute 'randint'
```

Python found *her* file before the standard module. Do not name files `random.py`, `json.py` or `math.py`. Rename the file, and the error disappears.

## A package works in one window only { #packages }

`ModuleNotFoundError` after a successful installation usually means two interpreters. In the terminal with the project environment active, run the following commands. Compare the executable with the one printed by the editor or notebook.

```bash
python -c "import sys; print(sys.executable)"
python -m pip --version
python -m pip show pandas
```

The last line checks pandas as an example. Replace it with the package you need. A missing package in a new environment is expected until you install the project dependencies. If pip answers `externally-managed-environment`, [create a virtual environment](environment_setup.md).

## The notebook shows a value but cannot use it

| Symptom | First experiment |
| --- | --- |
| `NameError` after reopening | Run the cell that creates the missing name. |
| The total stays at 125 after a price change | Rerun the calculation as well as the assignment. |
| Imports fail in one kernel | Compare `sys.executable` with the expected environment. |
| A relative path fails | Print the working directory and check the filename there. |
| Colab cannot open the GitHub link | Open the source notebook on GitHub, download it and upload a copy to Colab. |

More about these: [Jupyter](jupyter.md), [Google Colab](colab.md).

## Git refuses to update the book

Run `git status` in the local repository. If you have edits, preserve them in a copy outside the repository or commit them on your own branch before updating. On a clean branch, `git pull --ff-only` accepts a straightforward update and stops if histories have diverged. Avoid discarding your notebook changes just to clear an error.

## Ask a question someone can reproduce

Include the operating system, interpreter version, how you launched the program, the smallest example that still fails and the exact error. Remove credentials, private file paths and real customer records.

## Check your understanding

<details markdown="1">
<summary>The traceback has ten lines. Where do you start?</summary>

With the last one: the kind of error and its message. Then find the lowest line that names your own file.

</details>

<details markdown="1">
<summary>The message says <code>'NoneType' object is not subscriptable</code> on line 30. Is line 30 wrong?</summary>

Probably not. Line 30 uses the value. Look for the line that assigned `None` to that variable.

</details>

**Maksym’s last question.** Which single observation would rule out your first explanation? Run that check before reinstalling anything.

[Return to the first notebook](01_first_program.ipynb) · [Exceptions in detail](../04_program/03_exceptions.ipynb) · [Review the learning path](../learning_path.md)

**Python documentation:** [Errors and exceptions](https://docs.python.org/3/tutorial/errors.html) · [Built-in exceptions](https://docs.python.org/3/builtins/exceptions.html)
