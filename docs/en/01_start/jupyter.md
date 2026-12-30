---
title: "Jupyter notebook in a venv: install JupyterLab, add a kernel"
description: "Install JupyterLab in a Python virtual environment, add the venv as a kernel, run cells in order and fix ModuleNotFoundError or NameError in a notebook."
---

# Jupyter notebook in a `venv`: install JupyterLab, add a kernel

**In short.** Activate `.venv`, run `python -m pip install jupyterlab` and start `python -m jupyter lab`: Jupyter opens in the browser. The code is run by a kernel, that is a separate Python process, so all variables disappear after the kernel restarts.

[Українська](../../01_start/jupyter.md) · **English** · [Getting started](index.md)

Anna opens yesterday’s notebook. A total of 125 is still visible. She runs the last cell and sees `NameError`. “How can Python show me a number it says it doesn’t know?”

Maksym asks her to close the browser tab and think about where each part of the notebook lives.

**In short.** With the project environment active, run `python -m pip install jupyterlab ipykernel` and then `python -m jupyter lab`. A notebook runs on a **kernel**, a separate Python process. If an import fails, the kernel belongs to another environment.

## The first notebook { #first-notebook }

Let’s go through it once, from an empty terminal to a result under a cell. How it works inside is explained below.

### Step 1. Find the book’s folder

You need a copy of the book on your computer. If you do not have one yet, [download the archive or clone the repository](index.md#keep-a-local-copy) and put the folder `python-fundamentals` in your home folder, next to `cafe`.

Open a terminal and type one line at a time.

**Windows PowerShell**

```powershell
Set-Location ~/python-fundamentals
Get-ChildItem -Name
```

**macOS or Linux**

```bash
cd ~/python-fundamentals
ls
```

**How to know it worked.** The list includes `docs`, `data` and `README.md`. If the folder was not found, it is somewhere else, for example in Downloads. Move it to your home folder and repeat.

### Step 2. Open a second kitchen

“Maksym, wait. I already have the folder `cafe`. Why do I need another one?” asks Anna.

“Where do you keep your notes from university?”

“In their own folder.”

“And your photos?”

“In another one, or I’d never find anything. All right, the book goes in one place and my program in another. But I’ve already created a `.venv`. It’ll do here too.”

“Think of that `.venv` as a kitchen. Where does it stand?”

“In the folder `cafe`. And I had `requests` delivered there, for the till.”

“What happens to the till if everything for the book is delivered to its kitchen too?”

“One day somebody replaces a tool there, and the till breaks. So am I opening a second kitchen now?”

“Where do you start?”

“I go into the book’s folder and create a `.venv` of its own.”

![Two folders inside the home folder. The folder cafe holds hello.py, silent.py and a .venv with python and requests. The folder python-fundamentals holds docs, data and its own .venv with python and jupyterlab](../../assets/img/two-kitchens-en.webp){ width="620" height="660" style="height:auto" }

The terminal is already in the book’s folder. Create the environment and activate it.

**Windows PowerShell**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS or Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**How to know it worked.** The line now starts with `(.venv)`. If PowerShell says that running scripts is disabled, leave your settings alone. In the commands below type `.\.venv\Scripts\python.exe` instead of the word `python`.

### Step 3. Install JupyterLab

Connect to the internet. The installation can take a few minutes. Wait until you can type commands again.

```bash
python -m pip install jupyterlab
python -m jupyter lab --version
```

**How to know it worked.** The second line prints a version number such as `4.7.0`.

### Step 4. Start it

```bash
python -m jupyter lab
```

In a few seconds a browser tab opens. On the left it lists the same folders: `docs`, `data` and others. If no tab opened, copy the address that starts with `http://localhost` from the terminal and paste it into the browser.

The terminal is busy now: Jupyter is running in it, so there is no new prompt. That is how it should be. Do not close this window while you work.

### Step 5. Open a notebook and run a cell

1. In the list on the left double-click `docs`, then `en`, then `01_start`, then `01_first_program.ipynb`. The familiar chapter about the first program opens on the right.
2. Right-click the file name in the list and choose **Duplicate**. A copy appears next to it. Open the copy: you can change anything there, and the original stays for comparison.
3. Find the cell `print(55 + 70)`. There is already `125` under it: the author of the book saved that result.
4. Click in the cell, replace `55 + 70` with `60 + 70` and press **Shift + Enter**.

**How to know it worked.** Under the cell you see `130`, and to the left of it `[1]`. Python on your computer ran the code, and this was its first run. While the code is running you see an asterisk instead of the number: `[*]`.

### Step 6. Finish, and come back tomorrow

1. Save the notebook with **Ctrl + S** (**⌘S** on a Mac).
2. In the terminal press **Ctrl + C**. When it asks whether to shut down, type `y` and press Enter. The prompt comes back.

Next time there is nothing to install. Go to the book’s folder, activate the environment and start Jupyter:

**Windows PowerShell**

```powershell
Set-Location ~/python-fundamentals
.\.venv\Scripts\Activate.ps1
python -m jupyter lab
```

**macOS or Linux**

```bash
cd ~/python-fundamentals
source .venv/bin/activate
python -m jupyter lab
```

**This is enough to begin with.** The rest of the page explains what really runs your code and helps when something does not work. You can come back to it later.

## Three parts of a session

The **browser** displays the notebook. A **Jupyter server** manages documents and sessions. A **kernel** executes code and keeps variables in memory. A saved `.ipynb` file can contain both source and old output. Opening it does not automatically recreate the variables that produced that output.

JupyterLab offers a file browser, terminals and multiple tabs. Jupyter Notebook has a simpler document-oriented interface. Both work with the same notebook format.

## Use Jupyter in your own project

The steps are the same for any project, such as the café program. Use a terminal in the project’s folder, with its [virtual environment](environment_setup.md) active. Install once, then use the final command whenever you want to start the server.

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

[Try Colab](colab.md) · [Fix common errors](troubleshooting.md)

**Official documentation:** [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/) · [IPython kernel installation](https://ipython.readthedocs.io/en/stable/install/kernel_install.html)
