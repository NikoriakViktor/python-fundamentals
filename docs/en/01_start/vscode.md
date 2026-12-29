---
title: "Run Python in VS Code: terminal, Interactive Window, debugger"
description: "Run Python in VS Code from the play button, the terminal or the Interactive Window with # %% cells. Select the .venv interpreter and debug with F5."
---

# Run Python in VS Code: terminal, Interactive Window, debugger

**In short.** Install the Python extension, open the project folder and choose the interpreter: command palette → `Python: Select Interpreter` → the path with `.venv`. The ▶ button runs the file, and the F5 key starts the debugger.

[Українська](../../01_start/vscode.md) · **English** · [Getting started](index.md)

A colleague opens Anna’s café project in VS Code. The file looks identical, yet the import warning has returned. “What did we share when we sent the project?” asks Maksym.

The source files travelled with the project. The interpreter selection belongs to the computer and workspace where the code runs.

**In short.** Install the Python extension, open the project folder, choose the interpreter with **Python: Select Interpreter**, then press the play button at the top right. To run a file piece by piece and keep the variables, split it with `# %%` and use the **Interactive Window**.

## Install VS Code and the extensions

1. Install [Visual Studio Code](https://code.visualstudio.com/). It is an editor: Python itself is [installed separately](install_python.md).
2. Open **Extensions** with **Ctrl+Shift+X** (macOS **⇧⌘X**) and install **Python** from Microsoft. Pylance and the Python Debugger come with it.
3. For notebooks and the Interactive Window add **Jupyter** from Microsoft.

Check the publisher before you install: names can look alike.

## Select the project environment

1. Choose **File → Open Folder** and select [the `cafe` folder from the first lesson](install_python.md#cafe). Click `hello.py` in the left sidebar. If you only see items such as `Scripts` or `bin` and `pyvenv.cfg`, you opened `.venv`. Go up one level and open `cafe`. If you have not done so yet, [create a local environment](environment_setup.md).
2. Open the Command Palette with **Ctrl+Shift+P** (macOS **⇧⌘P**) and run **Python: Select Interpreter**.
3. Choose the interpreter inside `.venv`. If the list misses it, enter its path: `.venv\Scripts\python.exe` on Windows, `.venv/bin/python` on macOS and Linux.
4. Open a new terminal after switching environments.

## Three ways to run a file

Create `receipt.py`:

```python
import sys

price = 55
cups = 2
total = price * cups
print(sys.executable)
print("Total:", total)
```

| Way | What to do | What stays afterwards |
|---|---|---|
| Whole file | the play button, **Run Python File in Terminal** | nothing: the program ends and its variables disappear |
| Terminal | `python receipt.py` | nothing |
| Selected lines | select them and press **Shift+Enter** | a Python prompt that remembers the variables |

You should see the project interpreter and a total of 110. If the button and the terminal print different paths, check whether the terminal activated the project environment. You can call the interpreter by its full path to confirm the diagnosis.

## Interactive Python in VS Code { #interactive-window }

Anna is working out a discount. Each attempt reruns the whole file, including the slow part that loads the orders. “Can I keep the orders and rerun only the last three lines?”

She can. A comment that starts with `# %%` divides an ordinary `.py` file into **cells**:

```python
# %%
orders = [120, 55, 240, 90]

# %%
discounted = [bill * 0.9 if bill > 100 else bill for bill in orders]
print(sum(discounted))
```

**Run Cell** appears above each part. Press it, or use **Shift+Enter** inside a cell to run it and move to the next one. The result opens beside the code in the **Interactive Window**.

🤔 **Predict first.** Run both cells. Change `0.9` to `0.8` and run only the second. Will Python remember `orders`?

<details markdown="1">
<summary>Check yourself</summary>

Yes. The Interactive Window keeps one running Python process, a **kernel**, and `orders` lives in its memory. The first run prints `469.0`, the second `433.0`. After a restart the memory is empty, and the second cell alone stops with `NameError`.

</details>

- **Requirement:** the selected environment needs `ipykernel`. Install it with `python -m pip install ipykernel` if VS Code asks.
- **Variables:** the **Variables** button on the toolbar lists the current names and values.
- **From a file to a notebook:** run **Jupyter: Export Current Python File as Jupyter Notebook** from the Command Palette.

| | `.py` file with `# %%` | `.ipynb` notebook |
|---|---|---|
| runs as an ordinary program | yes, `python file.py` | no |
| keeps output inside the file | no | yes |
| changes in Git | easy to read | mixed with output |

Experiment in cells, and before sharing run the whole file once from the top. It shows whether a cell depends on something you have since deleted.

## Inspect a value before printing

Click in the gutter next to the multiplication. Start debugging with **F5** and select the Python file option if prompted. Find `price` and `cups` in Variables. Why might `total` still be missing?

Use **Step Over** (**F10**) to execute the assignment. Change the number of cups and repeat. When the program is paused, the highlighted line normally shows what will execute next.

## When something goes wrong

| Symptom | First check |
|---|---|
| an import is underlined, but the program works | the editor uses another interpreter: **Python: Select Interpreter** |
| `ModuleNotFoundError` in the terminal | compare `sys.executable`, then `python -m pip install <name>` |
| no play button | the file is saved with the `.py` extension and the Python extension is enabled |
| the Interactive Window asks for a kernel | choose the project’s `.venv` and install `ipykernel` there |
| `FileNotFoundError` for a file you can see | print `os.getcwd()`: relative paths start from the folder where the program was launched |

## Keep formatting separate from behavior

If you use the Ruff extension, choose it as the Python formatter and enable **Format On Save** in workspace settings. Try removing spaces around the multiplication sign. Save, inspect the change and run again. Which part affected the guest’s bill?

## Check your understanding

<details markdown="1">
<summary>Why did the import warning return on the colleague’s computer?</summary>

The project folder does not carry the interpreter or its packages. The colleague has to create an environment and select it.

</details>

<details markdown="1">
<summary>A cell works, but the whole file fails. How is that possible?</summary>

The kernel still remembers a name from a cell you changed or deleted. A run from the top starts with empty memory.

</details>

## Next

Choose either editor for the book: both start the same Python. A notebook also needs a selected kernel, even when you open it inside VS Code: [set up Jupyter](jupyter.md). To compare, see [PyCharm](pycharm.md).

**Official documentation:** [Python in VS Code](https://code.visualstudio.com/docs/python/python-tutorial) · [Python Interactive window](https://code.visualstudio.com/docs/python/jupyter-support-py) · [Environments](https://code.visualstudio.com/docs/python/environments) · [Debugging](https://code.visualstudio.com/docs/python/debugging)
