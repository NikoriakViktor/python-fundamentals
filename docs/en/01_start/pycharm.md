---
title: "How to run Python code in PyCharm: Run, terminal, debugger"
description: "Run Python code in PyCharm with the Run button, Shift+F10 or the terminal. Choose the interpreter, fix ModuleNotFoundError and stop at a breakpoint."
---

# How to run Python code in PyCharm: Run, terminal, debugger

**In short.** Open the project folder in PyCharm, choose the interpreter from `.venv` and run the file with the ▶ button. The free features are enough for this book. If a package is not found, the wrong interpreter is usually selected.

[Українська](../../01_start/pycharm.md) · **English** · [Getting started](index.md)

Anna opens `hello.py` in PyCharm. The café name appears in the editor. “Did I just open the project or only a file?” she asks. “And is PyCharm another Python?”

Maksym answers with a question: “When you press the green triangle, who reads your file and executes it?”

**In short.** Right-click in the editor and choose **Run 'hello'**. PyCharm starts a separate program, the Python **interpreter**, hands it your file and shows the output in the **Run** window. PyCharm itself does not execute Python. So the setting that matters most is *which* interpreter it starts.

## Open the project folder

Install [PyCharm](https://www.jetbrains.com/pycharm/download/) for your operating system. Since version 2025.1 there is one PyCharm: the core features, including Jupyter notebooks, are free, and a Pro subscription adds web frameworks, databases and remote interpreters. The free part is enough for this book.

Choose **Open** and select the existing `cafe` folder containing `hello.py` and `.venv`. Open the folder, not the single file: PyCharm keeps the interpreter choice per project. Only trust a project if you know where its code came from.

PyCharm does not replace Python. If it is not installed yet, start with [installing Python](install_python.md).

## Choose the Python interpreter

The current interpreter is shown in the bottom right corner of the window, for example `Python 3.12 (cafe)`. Click it to switch to another one or to choose **Add New Interpreter**. The same setting lives in **Settings → Python → Interpreter**.

If `.venv` already exists, add it as an existing local environment and point to its executable:

| System | Interpreter inside the project |
|---|---|
| Windows | `.venv\Scripts\python.exe` |
| macOS, Linux | `.venv/bin/python` |

If there is no environment yet, let PyCharm create a **Virtualenv**, or follow [the venv chapter](environment_setup.md).

## Four ways to run a file

Save this as `receipt.py`:

```python
import sys

coffee_price = 55
quantity = 2
total = coffee_price * quantity
print(sys.executable)
print("Total:", total)
```

| Way | What to do | When it helps |
|---|---|---|
| Context menu | right-click in the editor → **Run 'receipt'** | the first run of a file |
| Gutter icon | click the Run icon beside the code | scripts with an `if __name__ == "__main__":` block |
| Run widget | choose **Current File** or a saved configuration at the top, press ▶ or **Shift+F10** (macOS **⌃R**) | running again after a change |
| Terminal | `python receipt.py` | arguments, or checking that the program works without PyCharm |

🤔 **Predict first.** You run `receipt.py`, then open `hello.py` and press **Shift+F10**. Which file runs?

<details markdown="1">
<summary>Check yourself</summary>

It depends on the Run widget. If it shows the configuration `receipt`, that one runs again, whatever file is open. If it shows **Current File**, `hello.py` runs. To run exactly the file in front of you, use the context menu or **Ctrl+Shift+F10** (macOS **⌃⇧R**).

</details>

## The PyCharm terminal

Press **Alt+F12** or choose **View → Tool Windows → Terminal**. A terminal opens in the project folder. This is an ordinary system shell, so everything you would type in PowerShell or bash works here: `python receipt.py`, `python -m pip install requests`, `git status`.

- **A new tab:** the **+** button on the terminal toolbar.
- **A terminal in another folder:** right-click a file in the project tree → **Open In → Terminal**.
- **Is the environment active?** Look for `(.venv)` at the start of the line. The option **Activate virtualenv** is in **Settings → Tools → Terminal**. After you change the interpreter, open a new tab.

If you see `>>>`, you are inside Python and not in the shell. Type `exit()` first, then the command.

## It runs in PyCharm but not in the terminal

Anna presses ▶ and gets her total. In the terminal the same file stops with `ModuleNotFoundError`. “The package is installed! I can see it!”

“Installed into which Python?” asks Maksym. Run `receipt.py` both ways and compare the first line of the output. The Run configuration and the terminal can use different interpreters, and each interpreter has its own packages.

| First line of the output | What it means |
|---|---|
| both paths lead into `.venv` | the interpreter is the same, look for another cause |
| only PyCharm shows `.venv` | the terminal has no active environment: [activate it](environment_setup.md#activate) |
| only the terminal shows `.venv` | choose the project interpreter in PyCharm |

Compare paths before you install anything again. To put a package into the project interpreter from PyCharm, use the **Python Packages** window. In the terminal, use `python -m pip install <name>`.

## The file is right there, but Python cannot find it

`menu.py` reads `data/menu.csv`:

```python
print(open("data/menu.csv").read())
```

Started from the `cafe` folder, it prints the menu. Started from another folder, the same file gives:

```text
FileNotFoundError: [Errno 2] No such file or directory: 'data/menu.csv'
```

A relative path is counted from the **working directory** of the program, not from the place where the script lies. To see it, add `import os` and `print(os.getcwd())`.

In PyCharm the folder is set in **Run → Edit Configurations… → Working directory**. A more reliable fix lives in the code and works everywhere:

```python
from pathlib import Path

here = Path(__file__).parent
print((here / "data" / "menu.csv").read_text())
```

The same dialog has **Parameters** for command-line arguments and **Environment variables** for settings you do not want in the code. A missing file and a missing package need different checks, so read the last line of the error first.

## Stop before a line runs: the debugger

Iryna wants to know why a guest paid 110 for coffee. Click the gutter beside `total = coffee_price * quantity` to set a **breakpoint**. Start Debug for this file: right-click → **Debug 'receipt'**, or **Shift+F9**.

The program stops *before* the marked line. Find `quantity` in the variables pane. Has the assignment to `total` happened yet?

Choose **Step Over** (**F8**). The debugger executes the current statement. Now inspect `total`. Change the quantity in the source file to three, save and start another debug session. Predict the value before stepping.

| Key | Command | What it does |
|---|---|---|
| **F8** | Step Over | runs the line and stops at the next one |
| **F7** | Step Into | goes inside the function called on this line |
| **F9** | Resume | continues to the next breakpoint |

## Shortcuts worth learning first

| Action | Windows, Linux | macOS |
|---|---|---|
| run the chosen configuration | **Shift+F10** | **⌃R** |
| run the current file | **Ctrl+Shift+F10** | **⌃⇧R** |
| reformat code | **Ctrl+Alt+L** | **⌘⌥L** |
| comment a line | **Ctrl+/** | **⌘/** |
| find any command by name | **Ctrl+Shift+A** | **⌘⇧A** |
| search everywhere | **Shift** twice | **Shift** twice |

If a shortcut does nothing, another keymap may be active. **Find Action** shows the current keys next to each command.

## Check your understanding

<details markdown="1">
<summary>Why does PyCharm need Python to be installed separately?</summary>

PyCharm is an editor with tools around it. The interpreter executes the code. PyCharm only starts it, passes the file and shows the result.

</details>

<details markdown="1">
<summary>The program works with ▶ and fails in the terminal. What do you compare first?</summary>

`sys.executable` in both places. If the paths differ, the packages differ too.

</details>

<details markdown="1">
<summary>Why is <code>Path(__file__).parent</code> safer than changing the working directory?</summary>

The setting lives in one PyCharm configuration on one computer. The path in the code travels with the program.

</details>

**Try it yourself.** Run the script once from the terminal and once from the debugger. Explain which one let you see the value before the final line printed.

## Next

[Continue with Jupyter](jupyter.md) or compare with [VS Code](vscode.md).

**Official documentation:** [Run code in PyCharm](https://www.jetbrains.com/help/pycharm/running-without-any-previous-configuring.html) · [Terminal](https://www.jetbrains.com/help/pycharm/terminal-emulator.html) · [Interpreter settings](https://www.jetbrains.com/help/pycharm/configuring-python-interpreter.html) · [Run/debug configurations](https://www.jetbrains.com/help/pycharm/run-debug-configuration.html)
