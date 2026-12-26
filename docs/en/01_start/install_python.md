---
title: "How to install Python on Windows, macOS and Linux"
description: "Install Python 3 on Windows, macOS or Linux, check the version and path, fix 'python not found', try the REPL and run your first hello.py."
---

# How to install Python on Windows, macOS and Linux

**In short.** Download Python only from the official site python.org: on Windows it is the Python install manager, on macOS it is an installer, and on Linux Python is usually there already. Check the result in the terminal with `python --version` (on macOS and Linux `python3 --version`).

[Українська](../../01_start/install_python.md) · **English** · [Getting started](index.md)

Anna has already installed an editor. She types `print("Smachno")`, saves the file and waits. Nothing happens.

“What did the Save button promise to do?” Maksym asks.

“To put my text on disk. I still have to run it.”

“With which program?”

That program is Python, the **interpreter**. It reads the text of your code and executes it. This chapter puts it on your computer and shows how to check that the terminal starts the one you wanted.

**In short.**

| System | Install | Check in a new terminal |
|---|---|---|
| Windows | Python install manager from [python.org](https://www.python.org/downloads/), then `py install 3.15` | `py --version` |
| macOS | the `.pkg` installer from [python.org](https://www.python.org/downloads/macos/) | `python3 --version` |
| Linux | usually already there | `python3 --version` |

## Is Python already installed?

Open a terminal. On Windows, use PowerShell. On macOS or Linux, open Terminal. Type the command from the last column of the table.

If you see `Python 3.10` or newer, you can use it for this book. Go straight to [the check](#which-python).

## Which version to choose

The downloads page lists several versions. This was the state on 21 December 2026:

| Version | Status | Supported until |
|---|---|---|
| 3.16 | pre-release | 2032-10 |
| 3.15 | bugfix | 2031-10 |
| 3.14 | bugfix | 2030-10 |
| 3.13, 3.12, 3.11 | security | 2029-10, 2028-10, 2027-10 |
| 3.10 | end of life | 2026-10 |

🤔 **Predict first.** 3.16 has the highest number. Should Anna take it?

<details markdown="1">
<summary>Check yourself</summary>

No. `pre-release` means that the version is still being developed, and some libraries will not install on it. Choose the newest version with the status `bugfix`. On this date it was 3.15.

</details>

In `3.15.3`, the first two numbers name the version of the language. The last one counts its bug-fix releases. The outputs in this book come from Python 3.12, and the examples work on newer versions too.

## Install Python on Windows

Download the **Python install manager** from [python.org/downloads](https://www.python.org/downloads/) or get it from the Microsoft Store. Both are the same program. Then open a new PowerShell window:

```text
py install 3.15
py list
```

| Command | What it does |
|---|---|
| `py` | starts the default version |
| `py -V:3.15` | starts a particular version |
| `py list` | shows what is installed |
| `py uninstall 3.15` | removes a version |

Older instructions use the full installer and ask you to tick **Add python.exe to PATH**. The Python documentation has marked that installer as deprecated since 3.14. For a new computer, take the install manager.

If `py` works but does not recognize `install`, you have the older launcher. The [Windows guide](https://docs.python.org/3/using/windows.html) explains how the two live together.

## Install Python on macOS

1. Download the installer from [python.org](https://www.python.org/downloads/macos/) and follow its steps.
2. Open the new **Python 3.15** folder in **Applications** and double-click **Install Certificates.command**. Python needs these certificates to download data over HTTPS.
3. Open a new Terminal window and run `python3 --version`.

The command is `python3`, not `python`. You may also find `/usr/bin/python3`, which comes with Apple’s developer tools. Do not delete or change it: Apple’s own programs use it.

## Install Python on Linux

Most distributions already have Python 3, because the system itself uses it. On Ubuntu 24.04:

```text
$ python --version
Command 'python' not found, did you mean:
  command 'python3' from deb python3
  command 'python' from deb python-is-python3
$ python3 --version
Python 3.12.3
```

The command is `python3`. If Python or the module for virtual environments is missing on Ubuntu or Debian, install them:

```bash
sudo apt update
sudo apt install python3 python3-venv
```

Do not remove the system Python or replace it by hand.

## What appears on your disk

| Part | What it is for |
|---|---|
| the interpreter | the file `python` or `python.exe` that runs your code |
| the standard library | hundreds of ready modules such as `json` and `pathlib` |
| `pip` | installs other people’s libraries from the internet |
| `venv` | creates a [separate environment for each project](environment_setup.md) |
| `py` (Windows) | chooses one of the installed versions |

An editor is not on this list. [PyCharm](pycharm.md) and [VS Code](vscode.md) are separate programs that *call* the interpreter.

## Which Python did the terminal find? { #which-python }

Anna opens two terminals and gets different version numbers. “Are both answers possible?”

They are. When you type `python3`, the terminal does not search the whole disk. It goes through **`PATH`**, a list of folders, from left to right and starts the first match. Ask it which file it found:

| System | Command |
|---|---|
| macOS, Linux | `which python3` |
| Windows PowerShell | `Get-Command py` or `where.exe python` |

```text
$ which python3
/usr/bin/python3
```

Python can answer the same question from the inside:

```bash
python3 -c "import sys; print(sys.executable)"
```

On Windows, start the line with `py` instead of `python3`. The answer is the full path of the interpreter that ran the code. Keep it for the next chapter.

Three rules follow from this:

- Python that is installed but missing from `PATH` will not be found.
- If several folders contain `python3`, the one earlier in the list wins.
- A terminal reads `PATH` when it opens. After an installation, open a **new** one.

Several versions can live side by side. That is normal, as long as you know which one you are starting.

## The first line: the REPL

Type `py` on Windows or `python3` on macOS and Linux, without a filename. The prompt `>>>` means that Python is waiting for a line of code:

```text
>>> print("Hello, I am Anna")
Hello, I am Anna
>>> 55 + 70
125
>>> exit()
```

This mode is called the **REPL**. It runs each line at once and forgets everything when you leave with `exit()`.

## The first file: `hello.py`

To keep the code, put it in a file. Create a folder called `cafe` and open it in your terminal with `cd cafe`. In a plain text editor save the following line as `hello.py` inside that folder. Check that the filename does not end in `.txt`.

```python
print("Smachno Café", 55 + 70, "UAH")
```

Run `py hello.py` on Windows or `python3 hello.py` on macOS or Linux:

```text
Smachno Café 125 UAH
```

**Maksym asks** “If the terminal reports that it cannot open the file, what has already worked?”

The shell found Python. Use `pwd` to check your current folder, then `Get-ChildItem` in PowerShell or `ls` on macOS and Linux to locate the script. Change the café name, save and run again. If you still see the old name, check which copy of the file you edited.

## Common problems

| Symptom | What to do |
|---|---|
| `python: command not found` | use `python3` on macOS and Linux, `py` on Windows; open a new terminal |
| `python` on Windows opens the Microsoft Store | install the install manager, then check **Manage app execution aliases** in the Start menu |
| the version is not the one you installed | `which -a python3` or `where.exe python` lists every match; on Windows use `py -V:3.15` |
| `can't open file 'hello.py'` | go to the folder that contains the file with `cd` |
| pip answers `externally-managed-environment` | do not install into the system Python, [create a virtual environment](environment_setup.md) |

More: [common Python errors](troubleshooting.md).

## Check your understanding

<details markdown="1">
<summary>Python is on the disk, but the terminal says there is no such command. How is that possible?</summary>

The terminal looks only in the folders from `PATH`. Either the Python folder is not there, or the terminal was opened before the installation.

</details>

<details markdown="1">
<summary>What answers “which Python am I running?” better: the version or the path?</summary>

The path. Two different interpreters can print the same version number, but they cannot be the same file.

</details>

<details markdown="1">
<summary>You have 3.15 and install 3.16. What happens to the first one?</summary>

Nothing. They stay side by side, each in its own place, with its own libraries.

</details>

## Next

`hello.py` works. The next question is where to put the libraries for the café project: [create a virtual environment](environment_setup.md).

**Python documentation:** [Windows](https://docs.python.org/3/using/windows.html) · [macOS](https://docs.python.org/3/using/mac.html) · [Linux and Unix](https://docs.python.org/3/using/unix.html) · [Using the interpreter](https://docs.python.org/3/tutorial/interpreter.html)
