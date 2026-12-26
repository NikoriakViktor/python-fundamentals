---
title: "Jupyter notebook in a venv: install JupyterLab, add a kernel"
description: "Install JupyterLab in a Python virtual environment, add the venv as a kernel, run cells in order and fix ModuleNotFoundError or NameError in a notebook."
---

# Jupyter notebook in a `venv`: install JupyterLab, add a kernel

**In short.** Activate `.venv`, run `pip install jupyterlab` and start `jupyter lab`: the notebook opens in the browser. The code is run by a kernel, that is a separate Python process, so all variables disappear after the kernel restarts.

[Українська](../../01_start/jupyter.md) · **English** · [Getting started](index.md)

Anna opens yesterday’s notebook. A total of 125 is still visible. She runs the last cell and sees `NameError`. “How can Python show me a number it says it doesn’t know?”

Maksym asks her to close the browser tab and think about where each part of the notebook lives.

**In short.** With the project environment active, run `python -m pip install jupyterlab ipykernel` and then `python -m jupyter lab`. A notebook runs on a **kernel**, a separate Python process. If an import fails, the kernel belongs to another environment.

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

To see which kernels are registered on your computer:

```bash
python -m jupyter kernelspec list
```

A kernel points to a Python by its full path. If you delete or move the environment, the kernel stays in the list but no longer starts: register it again.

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

Before sharing a copy, restart the kernel and run the notebook in order. If it works only when you run a later cell first, find the missing assignment or import. Check what any file-writing cell will overwrite before you rerun it.

| Mode | Key | Action |
|---|---|---|
| any | **Shift+Enter** | run the cell and go to the next one |
| any | **Ctrl+Enter** | run and stay |
| command | **A** / **B** | new cell above / below |
| command | **D**, **D** | delete the cell |
| command | **M** / **Y** | text cell / code cell |
| command | **I**, **I** | interrupt the kernel |
| command | **0**, **0** | restart the kernel |

## Common problems

| Symptom | Cause | What to do |
|---|---|---|
| `ModuleNotFoundError`, but pip says the package is installed | the package is in another environment | print `sys.executable`, choose the right kernel or run `%pip install <name>` in a cell |
| `NameError` for a name you can see | the cell has not run since the kernel started | run all cells from the top |
| `[*]` stays beside a cell | it is still running or waiting for input | interrupt the kernel |
| an old version of your own `.py` file is used | the module is already in memory | restart the kernel |
| `FileNotFoundError` | the path is counted from the kernel’s working directory | check `%pwd` |
| the browser did not open | the server runs, the window did not appear | copy the address from the terminal, including its token |

## Check your understanding

<details markdown="1">
<summary>You closed the browser tab. Are the variables lost?</summary>

Not yet. They live in the kernel, and the kernel keeps running until you shut it down or stop the server.

</details>

<details markdown="1">
<summary>Why is <code>%pip install</code> safer in a cell than <code>pip install</code> in some terminal?</summary>

`%pip` installs into the environment of the current kernel. A terminal may have another environment active.

</details>

## Next

[Try Colab](colab.md) · [Write your first program](01_first_program.ipynb)

**Official documentation:** [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/) · [IPython kernel installation](https://ipython.readthedocs.io/en/stable/install/kernel_install.html)
