---
title: "How to install Python on Windows, macOS and Linux"
description: "Install Python 3 on Windows, macOS or Linux, check the version and path, fix 'python not found', try the REPL and run your first hello.py."
---

# How to install Python on Windows, macOS and Linux

**By the end of this lesson** you’ll have a folder called `cafe`, a file with two instructions and a greeting on your screen. You’ll be able to close every window and find your program tomorrow.

[Українська](../../01_start/install_python.md) · **English** · [Getting started](index.md)

“I clicked Save. Why didn’t anything happen?” Anna asks.

“When you write a recipe down, is there coffee on the table yet?”

“No. Someone has to read it and make the coffee.”

You write instructions in an **editor**. Saving keeps those instructions on your computer. When you ask **Python** to run the file, it reads and follows them.

## 1. Where to type commands

A **terminal** is a window where you can ask your computer to do something by typing a command. Choose the row for your computer.

| System | Open the window | Type this |
|---|---|---|
| Windows | Press the Windows key, type `PowerShell` and press Enter | `py --version` |
| macOS | Press ⌘ + Space, type `Terminal` and press Return | `python3 --version` |
| Linux | Find Terminal in your applications menu | `python3 --version` |

Type the command in the last column and press Enter. Leave any text already there, such as `PS C:\Users\Anna>` or `$`, alone. It marks where you can start typing. If you see `>>>`, type `exit()` and press Enter to return from Python to the terminal.

**See `Python 3.12.3` or another Python 3 version?** Your computer found Python. Go to step 2 for this exercise. If Windows cannot find `py`, try `python --version`. If only `python` works, substitute it for `py` in the Windows steps below.

**If you still need Python**, follow just your system’s instructions.

- **Windows.** Get the **Python install manager** from [python.org](https://www.python.org/downloads/). Open the download, choose Install and follow the prompts. Open a new PowerShell window. If the manager hasn’t installed Python itself yet, enter `py install 3`.
- **macOS.** Get the [Python 3 installer for macOS](https://www.python.org/downloads/macos/). Open the `.pkg` file and follow the installer. In Applications, open the folder for your new Python version and run `Install Certificates.command`.
- **Ubuntu or Debian.** If Python is missing, run `sudo apt update` and then `sudo apt install python3 python3-venv`. On other Linux distributions use your system’s software manager.

Reopen the terminal and repeat the version check. If you still don’t see a version, see [common problems](#common-problems).

## 2. Why create a folder? { #cafe }

Iryna asks Anna to keep a coffee recipe and a price list.

“If I call both files ‘Café’, how will I find the prices?”

“How would you organise the papers on your desk?”

“I’d label each one and put both in a folder marked ‘Café’.”

On a computer **folder** and **directory** mean the same thing here. A folder holds files and other folders. A **project** is everything you need for one piece of work. Our project starts with one file in a folder called `cafe`.

### Create a folder using the mouse

If you already created `cafe` for this lesson, open it and skip to the terminal check. Otherwise choose your system below.

Open your **home folder**, your personal space on the computer. You’ll usually see Documents and Downloads. Stay at that level.

- **Windows.** Press **Win + R**, enter `%USERPROFILE%` and press Enter. In File Explorer, right-click an empty area and choose **New → Folder**.
- **macOS.** In Finder press **Shift + Command + H**, then **Shift + Command + N**.
- **Linux.** In Files, open Home, right-click an empty area and choose New Folder.

Type `cafe` and press Enter. Double-click `cafe`. A new folder will be empty. Leave the window open.

### Find the same folder in the terminal

Does the terminal know that Anna opened `cafe` in File Explorer? Each window remembers its own location. The **current folder** is where your terminal is working right now.

Type one line at a time, pressing Enter after each.

**Windows PowerShell**

```powershell
Set-Location ~
Set-Location cafe
Get-Location
```

**macOS or Linux**

```bash
cd ~
cd cafe
pwd
```

The first line takes you home (`~`), the second takes you into `cafe` and the third displays its address. `cd` stands for *change directory*. In PowerShell you can also use `cd` for `Set-Location`. Changing folders leaves your files where they are.

A **path** is an address on your computer. Anna sees `C:\Users\Anna\cafe`. On a Mac you might see `/Users/anna/cafe` and on Linux `/home/anna/cafe`. Expect your own account name. Check that the path ends in `cafe`. If the folder wasn’t found, check that you created it directly inside your home folder before continuing.

## 3. Save your first file { #the-first-file-hellopy }

Open **Notepad** from Start on Windows, **TextEdit** on Mac or a **Text Editor** on Linux. In a new TextEdit document choose **Format → Make Plain Text** if offered. Copy both lines into the editor, keeping the straight quotation marks.

```python
print("Hello, I’m Anna")
print("I’m learning Python to help Smachno Café")
```

1. Press **Ctrl + S** (Mac **⌘S**). In the save window find your home folder, then open `cafe`. On Windows you can enter `%USERPROFILE%\cafe` in the address bar and press Enter. On Mac use **Shift + Command + H** again.
2. Name the file `hello.py`. In Notepad choose **All files** and **UTF-8**. If TextEdit asks, keep the `.py` ending.
3. Click **Save**. If you already have work in a file with this name, open it to continue working on it.

We chose the name `hello`. The ending `.py` is the **extension**. It identifies a Python source file. Return to the terminal and check the full name.

| System | List the files | When you see `hello.py`, run it |
|---|---|---|
| Windows PowerShell | `Get-ChildItem -Name` | `py hello.py` |
| macOS or Linux | `ls` | `python3 hello.py` |

If the name is `hello.py.txt`, rename it to `hello.py`. In Windows File Explorer, turn on **View → Show → File name extensions**. If the list is empty, compare the location in the save window with the path in your terminal.

## 4. Check the result

You should see two lines in the terminal.

```text
Hello, I’m Anna
I’m learning Python to help Smachno Café
```

**Your turn.** Replace Anna’s name with yours in the editor. Save the file. In the terminal press the up arrow to recall the last run command, then Enter. The old greeting stays above the new one. Can you see your name now?

Close and reopen the editor. Use **File → Open** to find `cafe` and open `hello.py`. In Notepad you may need to select All files. If your name is still there, you know how to resume tomorrow.

**You can stop here.** Continue to the next lesson, [your first program](01_first_program.ipynb). The rest of this page covers versions, [which Python the terminal found](#which-python) and common problems.

---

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

On Windows, start the line with `py` instead of `python3`. The answer is the full path of the interpreter that ran the code. You will need it in the chapter on [how Python runs your code](python_mental_model.md).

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

See [Your first program](01_first_program.ipynb) for the difference between typing directly into Python and running a file.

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

`hello.py` works. Anna saves another file next to it, with one line, `55 + 70`. She runs it and sees nothing. Find out why in [Your first Python program](01_first_program.ipynb). After that comes the question of where to put libraries for the café project: [create a virtual environment](environment_setup.md).

**Python documentation:** [Windows](https://docs.python.org/3/using/windows.html) · [macOS](https://docs.python.org/3/using/mac.html) · [Linux and Unix](https://docs.python.org/3/using/unix.html) · [Using the interpreter](https://docs.python.org/3/tutorial/interpreter.html)
