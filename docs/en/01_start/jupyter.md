---
description: "Install JupyterLab, register a Python kernel, run notebook cells in order and diagnose stale output after a kernel restart."
---

# Use JupyterLab with a Python virtual environment

[Українська](../../01_start/jupyter.md) · **English** · [Getting started](index.md)

Anna opens yesterday’s notebook. A total of 125 is still visible. She runs the last cell and sees `NameError`. “How can Python show me a number it says it doesn’t know?”

Maksym asks her to close the browser tab and think about where each part of the notebook lives.

## Three parts of a session

The **browser** displays the notebook. A **Jupyter server** manages documents and sessions. A **kernel** executes code and keeps variables in memory. A saved `.ipynb` file can contain both source and old output. Opening it does not automatically recreate the variables that produced that output.

JupyterLab offers a file browser, terminals and multiple tabs. Jupyter Notebook has a simpler document-oriented interface. Both work with the same notebook format.

## Start JupyterLab locally

Use a terminal in the café project, with its [virtual environment](environment_setup.md) active. Install once, then use the final command whenever you want to start the server.

```bash
python -m pip install jupyterlab ipykernel
python -m jupyter lab
```

Open a new Python notebook from the launcher. When you finish, save the notebook, shut down kernels you no longer need and stop the server from its terminal with **Ctrl+C**. Follow any confirmation prompt.

## Check the kernel

Run this diagnostic in a code cell with **Shift+Enter**.

```python
import sys
print(sys.executable)
```

If it points to another environment, run the following in the project terminal with the intended environment active. This registers a named kernel for your user account.

```bash
python -m ipykernel install --user --name smachno --display-name "Python (Smachno)"
```

Choose **Python (Smachno)** from the kernel selector and run the diagnostic again. To install a missing dependency in an IPython kernel, use a cell such as `%pip install pandas` when you need it. Restart the kernel if required.

## Reproduce Anna’s surprise

Create three separate code cells. Run them in order.

```python
coffee_price = 55
```

```python
total = coffee_price + 70
```

```python
print(total)
```

Change 55 to 60. Run only the first and third cells. Predict what will appear before pressing **Shift+Enter**.

The total stays at 125. The second cell stored the result when it ran. Run the second and third cells again and the output becomes 130. Now restart the kernel and run only the third cell. The name is gone. Run all cells from the top to recreate it.

## Keep a notebook reproducible

Use **Esc** for command mode and **Enter** for edit mode. In command mode, **B** inserts a cell below, **M** selects Markdown and **Y** selects code. In an IPython cell, `%pwd` shows the working directory and `%whos` lists existing variables.

Before sharing a copy, restart the kernel and run the lesson in order. If it works only when you run a later cell first, find the missing assignment or import. Check what any file-writing cell will overwrite before you rerun it.

[Try Colab](colab.md) · [IPython kernel installation](https://ipython.readthedocs.io/en/stable/install/kernel_install.html)
