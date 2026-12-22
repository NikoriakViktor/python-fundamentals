---
description: "Install Python 3, check the interpreter path, try the REPL and run hello.py from a terminal on Windows, macOS or Linux."
---

# How to install Python on Windows, macOS and Linux

[Українська](../../01_start/install_python.md) · **English** · [Getting started](index.md)

Anna has already installed an editor. She types `print("Smachno")`, saves the file and waits. Nothing happens.

“What did the Save button promise to do?” Maksym asks.

“To put my text on disk. I still have to run it.”

## Find out what is already installed

Open a terminal. On Windows, use PowerShell. On macOS or Linux, open Terminal. Type the command for your system without copying any prompt characters.

| System | Check the version | Start an interactive session |
| --- | --- | --- |
| Windows | `py --version` | `py` |
| macOS or Linux | `python3 --version` | `python3` |

The examples in this book target Python 3.12. If you already have a compatible Python 3 installation, try the example below before installing another copy.

## Choose your operating system

**Windows.** Get the [Python install manager](https://www.python.org/downloads/windows/) and open a fresh PowerShell window. With the manager installed, `py install 3.12` installs the book’s target version. Use `py -3.12 --version` to select it explicitly. An older Windows launcher can also respond to `py`. If it does not recognize `install`, check the [Windows installation guide](https://docs.python.org/3/using/windows.html) before changing anything.

**macOS.** Use a Python 3 installer from [python.org](https://www.python.org/downloads/macos/). Follow the installer prompts, reopen Terminal and check `python3 --version`. Leave the interpreter supplied with developer tools in place.

**Linux.** Check your distribution’s Python packages first. On Ubuntu or Debian, if Python or the virtual environment module is missing, use the following commands in a terminal where you have permission to install software.

```bash
sudo apt update
sudo apt install python3 python3-venv
```

## Which executable did the terminal find?

Anna opens two terminals and gets different version numbers. “Are both answers possible?”

The shell uses its command lookup rules, including the folders in `PATH`. A launcher can then choose a particular runtime. On Windows, run `Get-Command py` to locate the launcher. On macOS or Linux, run `command -v python3`. Start the interactive session from the table and enter these lines at the `>>>` prompt.

```python
import sys
print(sys.executable)
print(sys.version)
print(55 + 70)
```

The first path identifies the interpreter that actually ran the code. Keep it for the next lesson. The last line should print `125`. Enter `exit()` to return to your shell.

## Save your first script

Create a folder called `cafe` and open it in your terminal with `cd cafe`. In a plain text editor save the following line as `hello.py` inside that folder. Check that the filename does not end in `.txt`.

```python
print("Smachno Café", 55 + 70, "UAH")
```

Run `py hello.py` on Windows or `python3 hello.py` on macOS or Linux. If you selected a specific version above, use that same command here.

**Maksym asks** “If the terminal reports that it cannot open the file, what has already worked?”

The shell found Python. Use `pwd` to check your current folder, then `Get-ChildItem` in PowerShell or `ls` on macOS and Linux to locate the script. Change the café name, save and run again. If you still see the old name, check which copy of the file you edited.

[Create a virtual environment](environment_setup.md) · [Troubleshooting](troubleshooting.md)
