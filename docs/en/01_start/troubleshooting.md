---
description: "Diagnose missing Python commands, failed imports, notebook state, Colab file paths and Git conflicts using small, repeatable checks."
---

# Troubleshoot Python, pip and notebook errors

[Українська](../../01_start/troubleshooting.md) · **English** · [Getting started](index.md)

“The café report stopped working,” Anna says. Maksym asks, “Did the terminal fail to start Python, did Python fail to load a package, or did the program fail after it started?”

Keep the exact error message. The first decision is where to look.

## Python will not start

On Windows, try `py --version` and `Get-Command py` in PowerShell. On macOS or Linux, try `python3 --version` and `command -v python3`. If you see a Python prompt marked `>>>`, enter `exit()` before typing shell commands.

If Python reports that it cannot open a file, check the current folder and filename. A script saved as `hello.py.txt` needs its real extension corrected.

## A package works in one window only

In the terminal with the project environment active, run the following commands. Compare the executable with the one printed by the editor or notebook.

```bash
python -c "import sys; print(sys.executable)"
python -m pip --version
python -m pip show pandas
```

The last line checks pandas as an example. Replace it with the package you need. A missing package in a new environment is expected until you install the project dependencies. If installation is blocked by an externally managed system Python, [create a virtual environment](environment_setup.md).

## The notebook shows a value but cannot use it

| Symptom | First experiment |
| --- | --- |
| `NameError` after reopening | Run the cell that creates the missing name. |
| The total stays at 125 after a price change | Rerun the calculation as well as the assignment. |
| Imports fail in one kernel | Compare `sys.executable` with the expected environment. |
| A relative path fails | Print the working directory and check the filename there. |
| Colab cannot open the GitHub link | Open the source notebook on GitHub, download it and upload a copy to Colab. |

## Git refuses to update the book

Run `git status` in the local repository. If you have edits, preserve them in a copy outside the repository or commit them on your own branch before updating. On a clean branch, `git pull --ff-only` accepts a straightforward update and stops if histories have diverged. Avoid discarding your notebook changes just to clear an error.

## Ask a question someone can reproduce

Include the operating system, interpreter version, how you launched the program, the smallest example that still fails and the exact error. Remove credentials, private file paths and real customer records.

**Maksym’s last question.** Which single observation would rule out your first explanation? Run that check before reinstalling anything.

[Return to the first notebook](01_first_program.ipynb) · [Review the learning path](../learning_path.md)
