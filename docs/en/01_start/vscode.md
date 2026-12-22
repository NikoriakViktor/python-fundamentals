---
description: "Select a .venv interpreter in Visual Studio Code, run a café receipt from the terminal and inspect a calculation with the Python debugger."
---

# Set up VS Code for Python and debug a script

[Українська](../../01_start/vscode.md) · **English** · [Getting started](index.md)

A colleague opens Anna’s café project in VS Code. The file looks identical, yet the import warning has returned. “What did we share when we sent the project?” asks Maksym.

The source files travelled with the project. The interpreter selection belongs to the computer and workspace where the code runs.

## Select the project environment

1. Install [Visual Studio Code](https://code.visualstudio.com/) and the Microsoft Python extension. For debugging, make sure the Microsoft Python Debugger extension is available.
2. Choose **File → Open Folder** and open `cafe`. If this is a fresh checkout, [create a local environment](environment_setup.md).
3. Open the Command Palette with **Ctrl+Shift+P** on Windows or Linux, or **Cmd+Shift+P** on macOS. Run **Python: Select Interpreter**.
4. Choose the interpreter inside `.venv`. If the list misses it, enter its path. Open a new terminal after switching environments.

## Run the same calculation twice

Create `receipt.py`. Use **Run Python File in Terminal** and check the two lines of output.

```python
import sys

price = 55
cups = 2
total = price * cups
print(sys.executable)
print("Total:", total)
```

You should see the project interpreter and a total of 110. Type `python receipt.py` in the terminal. If the paths differ, check whether the terminal activated the project environment. You can call the interpreter by its full path to confirm the diagnosis.

## Inspect a value before printing

Click in the gutter next to the multiplication. Start debugging with **F5** and select the Python file option if prompted. Find `price` and `cups` in Variables. Why might `total` still be missing?

Use **Step Over** to execute the assignment. Change the number of cups and repeat. When the program is paused, the highlighted line normally shows what will execute next.

## Keep formatting separate from behavior

If you use the Ruff extension, choose it as the Python formatter and enable **Format On Save** in workspace settings. Try removing spaces around the multiplication sign. Save, inspect the change and run again. Which part affected the guest’s bill?

Choose either editor for the book. A notebook also needs a selected kernel, even when you open it inside VS Code.

[Set up Jupyter](jupyter.md) · [VS Code Python environments](https://code.visualstudio.com/docs/python/environments)
