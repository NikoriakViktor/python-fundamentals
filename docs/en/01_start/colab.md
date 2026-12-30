---
title: "Google Colab notebook: run Python in the browser"
description: "Open a Google Colab notebook, run Python cells, install packages with %pip, upload files, mount Google Drive and see what disappears after a restart."
---

# Google Colab notebook: run Python in the browser

**In short.** Google Colab runs Python notebooks in the browser, and you do not have to install anything on your computer. Open a notebook, save a copy to your Google Drive and run the cells with Shift+Enter. After a disconnect the variables and the installed packages disappear.

[Українська](../../01_start/colab.md) · **English** · [Getting started](index.md)

The café computer has a browser but Anna cannot install software on it. “Where does Python have to run?” Maksym asks. Anna opens the same notebook in Google Colab. The browser displays the cells while a hosted runtime executes them.

**In short.** A Colab notebook is a Jupyter notebook that runs on a Google computer. You need a browser and a Google account. The basic version is free. The notebook is saved in Google Drive, while variables, installed packages and uploaded files live only as long as the runtime.

## Open a notebook in Colab

- **A new one:** go to [colab.research.google.com](https://colab.research.google.com/) and create a notebook.
- **From this book:** open [the first notebook in Colab](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/en/01_start/01_first_program.ipynb).
- **Any public notebook on GitHub:** replace `https://github.com/` in its address with `https://colab.research.google.com/github/`.
- **A file from your computer:** **File → Upload notebook**.

Sign in if prompted. Read the code before you run it, and only run notebooks you trust.

## Save your own copy

Anna adds a few lines to the book’s notebook, closes the tab and opens the link again. Her lines are gone.

A notebook opened from GitHub does not keep your changes. Use **File → Save a copy in Drive** and work in that copy. It is separate from the book’s repository: your edits do not change the author’s notebook, and updates of the book do not reach your copy.

## Run cells

Click a code cell and press **Shift+Enter**. All cells share one Python process, so a name from one cell is available in the next, provided that the first cell has been run.

| Keys | Action |
|---|---|
| **Shift+Enter** | run the cell and go to the next one |
| **Ctrl+Enter** (macOS **⌘+Enter**) | run and stay |
| **Ctrl+M**, then **B** or **A** | new cell below or above |
| **Ctrl+M**, then **I** | interrupt a cell that runs too long |
| **Ctrl+M**, then **.** | restart the session |
| **Ctrl+M**, then **H** | show all shortcuts |

Press **Ctrl+M**, release it and then press the letter. On a Mac this is also **Control**: **⌘M** would minimize the window.

## Locate your files

Iryna asks Anna to open yesterday’s sales file. Anna can see it on her laptop. Will this cell see it too?

```python
from pathlib import Path
import sys

print(sys.executable)
print(Path.cwd())
print(Path("orders.csv").exists())
```

The last line checks a path in the runtime’s working directory. A file on your laptop does not appear there automatically. For this experiment, use a small sample CSV with invented orders. Upload it through the **Files** panel and run the cell again. Check spelling and capitalization if the result stays `False`.

The same upload from code:

```python
from google.colab import files

uploaded = files.upload()
print(list(uploaded))
```

To keep files between sessions, connect Google Drive:

```python
from google.colab import drive

drive.mount("/content/drive")
```

Your files are then under `/content/drive/MyDrive/`. After this step any code in the notebook can read your whole Drive, so never mount it in a stranger’s notebook that you have not read.

## Install packages

Many data packages are already there. For the rest use `%pip` in a cell:

```python
%pip install sortedcontainers
```

The package lives until the runtime is deleted. Keep the installation cell at the top of the notebook, so that next time you run it first. If you upgraded a package that was already imported, restart the session.

## What disappears after a restart

Change the coffee price and save your notebook. Restart the session, then try to print the price without running its assignment. What disappeared?

| | Restart session | Runtime deleted |
|---|---|---|
| text and code of the notebook | stay | stay |
| variables and imports | disappear | disappear |
| packages from `%pip install` | stay | disappear |
| files in `/content` | stay | disappear |
| files in Google Drive | stay | stay |

Colab deletes an idle runtime after a while. A free notebook can run for at most 12 hours, depending on availability and your usage, and the exact limits are not published. Download results you need or save them to Drive before that.

The best test of a finished notebook is **Runtime → Restart session and run all**.

## When a notebook needs a helper file

The GitHub link opens one document. Later chapters may also read a CSV or import a nearby Python file, and the runtime knows nothing about them. Bring the whole repository into the session:

```python
!git clone --depth 1 https://github.com/NikoriakViktor/python-fundamentals.git
%cd python-fundamentals
```

Relative paths such as `data/titanic.csv` work after that.

## Keep keys out of the notebook

When you share a notebook, you share its code and its output. Never type a password or an API key into a cell. Put it into the **Secrets** panel, the key icon on the left, and read it by name:

```python
from google.colab import userdata

api_key = userdata.get("MY_API_KEY")
```

## Colab or Jupyter on your own computer

| | Google Colab | Local [JupyterLab](jupyter.md) |
|---|---|---|
| installation | none | Python, venv, `jupyterlab` |
| time | limited | as long as you like |
| files | temporary, or in Drive | your disk |
| packages | `%pip` in every new runtime | once per environment |

## Common problems

| Symptom | What to do |
|---|---|
| `NameError` for a name you can see in a cell | the session restarted: **Restart session and run all** |
| `ModuleNotFoundError` the next day | the runtime is new: run the `%pip install` cell again |
| `FileNotFoundError` | print `Path.cwd()` and look in the **Files** panel |
| Colab cannot find the notebook on GitHub | check the branch and filename on [GitHub](https://github.com/NikoriakViktor/python-fundamentals/tree/main/docs/en/01_start), or download the file and upload it |
| packages conflict and nothing helps | **Runtime → Disconnect and delete runtime**, then run from the top |

## Check your understanding

<details markdown="1">
<summary>The output of a cell is visible, but <code>print(price)</code> gives <code>NameError</code>. Why?</summary>

Output is saved in the document. The variable lived in the memory of a session that no longer exists.

</details>

<details markdown="1">
<summary>You share a notebook with a colleague. Do they get your uploaded <code>orders.csv</code>?</summary>

No. The document is shared, the virtual machine is not. Add a cell that loads the file.

</details>

## Next

Open [your first program](01_first_program.ipynb) in Colab and change the price of the coffee in the receipt.

If something does not run, look at [common errors](troubleshooting.md). If everything works, start the next part of the book with [variables and types](../02_basics/01_variables_and_types.ipynb).

**Official documentation:** [Colab FAQ](https://research.google.com/colaboratory/faq.html)
