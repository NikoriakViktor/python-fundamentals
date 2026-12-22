---
description: "Create a project-specific Python environment, activate it in PowerShell or a Unix shell and verify where pip installs packages."
---

# Create a Python virtual environment with venv

[Українська](../../01_start/environment_setup.md) · **English** · [Getting started](index.md)

The café needs a report. Anna has found a package that can read a spreadsheet. Her finger is on Enter when Maksym asks, “If another project needs a different version next month, which report will break?”

A **virtual environment** gives a project its own Python executable or link and a separate location for installed packages. The folder name `.venv` is a convention. Keep the source file `hello.py` outside that folder.

## Create it once

Open the `cafe` folder from [the installation lesson](install_python.md). Choose the command for your system. The Python you use to create the environment determines its base version.

```powershell
# Windows PowerShell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux, bash or zsh
python3 -m venv .venv
source .venv/bin/activate
```

The first command creates the environment. The second changes how this shell finds executables. Activate again when you open a new terminal, or call the environment’s Python directly.

## Prove which Python you are using

Anna spots `(.venv)` in the prompt. “Is that enough evidence?” Compare the following output with the path from the last lesson.

```bash
python -c "import sys; print(sys.executable); print(sys.prefix != sys.base_prefix)"
python -m pip --version
python hello.py
```

Look for the project’s `.venv` in the executable and pip paths. The comparison should print `True`. The café total should still be 125. The environment changed while the arithmetic stayed the same.

If PowerShell blocks activation, run `.\.venv\Scripts\python.exe hello.py` directly. On macOS or Linux the equivalent is `.venv/bin/python hello.py`. No change to your system’s execution policy is needed.

## Add a dependency when the project needs one

The first receipt uses only Python’s built-in tools. For a later spreadsheet exercise, you could install pandas in the active environment.

```bash
python -m pip install pandas
python -c "import pandas; print(pandas.__version__)"
```

Using `python -m pip` ties the installer to the interpreter selected by `python`. If the import fails in your editor, compare its executable with the one above.

## Leave and recreate the environment

Run `deactivate`. Your installed packages remain in the environment. Open a fresh terminal and run the version check from the previous lesson. Which interpreter do you see now?

Keep `.venv/` in the project’s `.gitignore`. Share the source code and dependency information. For a small exercise in a clean environment, `python -m pip freeze > requirements.txt` records installed versions. Use a new filename if a requirements file already exists. In a fresh compatible environment, `python -m pip install -r requirements.txt` installs that list.

**Try it yourself.** Open two terminals. Activate the environment in one. Predict which path each terminal will report. This explains why two windows can disagree about an installed package.

[How Python runs your code](python_mental_model.md) · [Python venv documentation](https://docs.python.org/3/library/venv.html)
