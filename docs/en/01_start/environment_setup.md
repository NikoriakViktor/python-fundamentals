---
title: "Create a Python virtual environment: python -m venv .venv"
description: "Create a venv in Python on Windows, macOS and Linux: python -m venv .venv, activate it, install packages with pip, check the path and fix common errors."
---

# Create a Python virtual environment: `python -m venv .venv`

**In short.** In the project folder run `python -m venv .venv`, then activate the environment: `.venv\Scripts\activate` on Windows or `source .venv/bin/activate` on macOS and Linux. After that `pip install` puts libraries only into this project.

[Українська](../../01_start/environment_setup.md) · **English** · [Getting started](index.md)

The café needs a report. Anna has found a package that can read a spreadsheet. Her finger is on Enter when Maksym asks, “If another project needs a different version next month, which report will break?”

A **virtual environment** gives a project its own Python executable or link and a separate location for installed packages. The folder name `.venv` is a convention. Keep the source file `hello.py` outside that folder.

**In short.** Run these in the project folder:

| | Windows PowerShell | macOS, Linux |
|---|---|---|
| create | `py -m venv .venv` | `python3 -m venv .venv` |
| activate | `.\.venv\Scripts\Activate.ps1` | `source .venv/bin/activate` |
| install | `python -m pip install pandas` | `python -m pip install pandas` |
| leave | `deactivate` | `deactivate` |

## Create the environment once

Open the `cafe` folder from [the installation chapter](install_python.md). Choose the command for your system. The Python you use to create the environment determines its base version.

```powershell
# Windows PowerShell
py -m venv .venv
```

```bash
# macOS or Linux
python3 -m venv .venv
```

`-m venv` means “run the standard module `venv`”. The second `.venv` is the name of the folder it creates. On Linux the folder looks like this:

```text
$ ls .venv
bin  include  lib  lib64  pyvenv.cfg
```

🤔 **Predict first.** There is a `python` inside. Is it a full copy of Python?

<details markdown="1">
<summary>Check yourself</summary>

No. The file `pyvenv.cfg` names the base Python, and the standard library comes from there:

```text
home = /usr/bin
include-system-site-packages = false
version = 3.12.3
```

What belongs to the environment is the folder for packages. A fresh one took 16 MB on our computer, almost all of it `pip`.

</details>

## Activate the environment { #activate }

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bat
:: Windows Command Prompt (cmd)
.venv\Scripts\activate.bat
```

```bash
# macOS or Linux, bash or zsh
source .venv/bin/activate
```

The prompt now starts with `(.venv)`. Activation installs nothing. It puts the environment’s folder first in `PATH`, the list of places where the shell looks for commands, and only in this terminal. Activate again when you open a new one, or call the environment’s Python directly.

## Prove which Python you are using

Anna spots `(.venv)` in the prompt. “Is that enough evidence?” Compare the following output with the path from the last chapter.

```bash
python -c "import sys; print(sys.executable); print(sys.prefix != sys.base_prefix)"
python -m pip --version
python hello.py
```

```text
…/cafe/.venv/bin/python
True
pip 24.0 from …/cafe/.venv/lib/python3.12/site-packages/pip (python 3.12)
Smachno Café 125 UAH
```

Look for the project’s `.venv` in the executable and pip paths. `True` means that Python runs inside an environment. The café total is still 125: the environment changed while the arithmetic stayed the same.

## Install packages into the environment

Before the installation the import fails, even if another project on this computer has the package:

```text
(.venv) $ python -c "import requests"
ModuleNotFoundError: No module named 'requests'
(.venv) $ python -m pip install requests
(.venv) $ python -c "import requests; print(requests.__file__)"
…/cafe/.venv/lib/python3.12/site-packages/requests/__init__.py
```

The package went into the project’s `.venv` and nowhere else. That is the answer to Maksym’s question: the other project keeps its own version.

Using `python -m pip` ties the installer to the interpreter selected by `python`. If the import fails in your editor, compare its executable with the one above.

## Save the list and recreate the environment

`requirements.txt` records what the project needs:

```bash
python -m pip freeze > requirements.txt
```

```text
certifi==2026.11.20
charset-normalizer==3.5.3
idna==3.22
requests==2.34.2
urllib3==2.8.1
```

You asked for one package and got five lines: `requests` depends on the other four. Use a new filename if a requirements file already exists.

On another computer, create and activate a fresh environment, then install the list:

```bash
python -m pip install -r requirements.txt
```

Keep `.venv/` in the project’s `.gitignore`. It is built for one system and one path, and the list restores it. For the same reason, do not move or rename the folder: delete it and create it again.

## Leave or delete the environment

Run `deactivate`. Your installed packages remain in the environment. To remove it completely, delete the `.venv` folder. Your code is outside, so nothing of yours disappears.

## Common errors

| Message or symptom | Cause | What to do |
|---|---|---|
| PowerShell: running scripts is disabled | Windows blocks `Activate.ps1` | run `.\.venv\Scripts\python.exe hello.py` without activation, no policy change needed; or allow local scripts for your account: `Set-ExecutionPolicy RemoteSigned -Scope CurrentUser` |
| `ensurepip is not available` on Debian or Ubuntu | the system Python comes without the module | install the system package `python3-venv` and create the environment again |
| `externally-managed-environment` from pip | you are installing into the system Python | create and activate a virtual environment first |
| `python: command not found` before activation | many systems have only `python3` | use `python3` to create it; after activation `python` works |
| the package is installed, the import fails | pip and the program use different interpreters | compare `sys.executable`, install with `python -m pip` |

## Use the environment in an editor

PyCharm and VS Code do not read the activated terminal. Choose the interpreter once per project: [PyCharm](pycharm.md), [VS Code](vscode.md). A notebook needs a [kernel from the same environment](jupyter.md).

## Check your understanding

<details markdown="1">
<summary>You activated the environment, opened a second terminal and ran <code>pip install pandas</code>. Where did the package go?</summary>

Not into `.venv`. Activation belongs to the first terminal. In the second one, `pip` is the first one found in the system `PATH`.

</details>

<details markdown="1">
<summary>Why does Git keep <code>requirements.txt</code> but not <code>.venv</code>?</summary>

The list is a few lines and works on any computer. The folder holds thousands of files made for one system and one path.

</details>

<details markdown="1">
<summary>Can you use an environment without activating it?</summary>

Yes. `.venv/bin/python hello.py` (on Windows `.\.venv\Scripts\python.exe hello.py`) does the same. Activation only saves typing.

</details>

**Try it yourself.** Open two terminals. Activate the environment in one. Predict which path each terminal will report. This explains why two windows can disagree about an installed package.

## Next

[How Python runs your code](python_mental_model.md)

**Python documentation:** [`venv`](https://docs.python.org/3/library/venv.html) · [Virtual environments and packages](https://docs.python.org/3/tutorial/venv.html)
