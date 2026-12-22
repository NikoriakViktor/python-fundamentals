---
description: "Open a project in PyCharm, choose its virtual environment, run a Python script and use a breakpoint to inspect a receipt total."
---

# Set up PyCharm for a Python project

[Українська](../../01_start/pycharm.md) · **English** · [Getting started](index.md)

Anna opens `hello.py` in PyCharm. The café name appears in the editor. “Did I just open the project or only a file?” she asks.

Maksym asks her to find the project’s Python interpreter. That question leads her to the difference between the editor, the project and the process that runs the code.

## Open the café project

Install [PyCharm](https://www.jetbrains.com/pycharm/download/) for your operating system. Open the existing `cafe` folder containing `hello.py` and `.venv`. If you created the file in another folder, open that folder instead. Only trust a project if you know where its code came from.

Use the interpreter selector or search Settings for **Python Interpreter**. Choose an existing local interpreter. On Windows the executable is `.venv/Scripts/python.exe`. On macOS or Linux it is `.venv/bin/python`. If there is no environment yet, follow [the venv lesson](environment_setup.md).

## Compare Run with the terminal

Save this as `receipt.py` and use the Run action beside the file or in its context menu.

```python
import sys

coffee_price = 55
quantity = 2
total = coffee_price * quantity
print(sys.executable)
print("Total:", total)
```

In the built-in terminal, activate the same environment and run `python receipt.py`. Compare paths and totals. The Run configuration and the terminal shell can select different interpreters. If the terminal gives a different answer, check the path before installing packages again.

## Stop before a line runs

Iryna wants to know why a guest paid 110 for coffee. Click the gutter beside `total = coffee_price * quantity` to set a **breakpoint**. Start Debug for this file. Before stepping, find `quantity` in the variables pane. Has the assignment to `total` happened yet?

Choose **Step Over**. The debugger executes the current statement. Now inspect `total`. Change the quantity in the source file to three, save and start another debug session. Predict the value before stepping.

## When the file runs but the data is missing

A run configuration also sets the working directory. Put `import os` and `print(os.getcwd())` in the script. Compare the result with the folder containing any relative file path you use. A missing receipt file and a missing Python package require different checks.

**Try it yourself.** Run the script once from the terminal and once from the debugger. Explain which component let you inspect the value before the final line printed.

[Continue with Jupyter](jupyter.md) · [PyCharm interpreter settings](https://www.jetbrains.com/help/pycharm/configuring-python-interpreter.html)
