---
description: "Open a GitHub notebook in Google Colab, save an editable copy and check which files and variables survive a runtime restart."
---

# Run Python notebooks in Google Colab

[Українська](../../01_start/colab.md) · **English** · [Getting started](index.md)

The café computer has a browser but Anna cannot install software on it. “Where does Python have to run?” Maksym asks. Anna opens the same notebook in Google Colab. The browser displays the cells while a hosted runtime executes them.

## Open and save a copy

1. Open [the first notebook in Colab](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/en/01_start/01_first_program.ipynb).
2. Sign in if prompted. Use **File → Save a copy in Drive** to keep your changes. Work in that copy.
3. Connect to a runtime and run a code cell with **Shift+Enter**. Read the code first. Only run notebooks you trust.

A copy in Drive keeps your edits separate from the book’s GitHub repository. Changes to your copy do not update the author’s notebook.

## Locate your files

Iryna asks Anna to open yesterday’s sales file. Anna can see it on her laptop. Will this cell see it too?

```python
from pathlib import Path
import sys

print(sys.executable)
print(Path.cwd())
print(Path("orders.csv").exists())
```

The last line checks a path in the runtime’s working directory. A file on your laptop does not appear there automatically. For this experiment, use a small sample CSV with invented orders. Upload it through the Files panel and run the cell again. Check spelling and capitalization if the result stays false.

## Separate the notebook from its runtime

Change the coffee price and save your notebook. Restart the session, then try to print the price without running its assignment. What disappeared?

A kernel restart clears variables. A new hosted virtual machine can also lose temporary files and packages. Download results you need or save them to persistent storage before the runtime goes away. A saved notebook alone does not contain every file in its working directory.

## When a notebook needs a helper module

The GitHub link opens one document. Later chapters may also read a CSV or import a nearby Python file. Check the chapter’s setup cell and the paths it expects. Upload the required sample files with the expected folder structure or run the book from a local checkout.

If Colab reports that it cannot find a notebook, check the branch and filename on [GitHub](https://github.com/NikoriakViktor/python-fundamentals/tree/main/docs/en/01_start). You can download the notebook there and open it with Colab’s upload option.

[Write your first program](01_first_program.ipynb) · [Colab FAQ](https://research.google.com/colaboratory/faq.html)
