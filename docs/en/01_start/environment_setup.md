---
title: "Create a Python virtual environment: python -m venv .venv"
description: "Find your cafe folder and hello.py, create a Python virtual environment and check where pip installs packages."
---

# Create a Python virtual environment: `python -m venv .venv`

**Our goal** is to run the familiar `hello.py` and see where Python keeps extra tools for the café.

[Українська](../../01_start/environment_setup.md) · **English** · [Getting started](index.md)

## 1. Find yesterday’s work { #find-cafe }

“Maksym, I closed every window. Do I have to start again?”

“When you close the folder of receipts, where do the receipts go?”

“They stay inside. I just need to remember where I put the folder.”

Anna opens her home folder. Inside is a folder called `cafe`. Inside that is `hello.py` with yesterday’s greeting. This is her **project**. For Anna, “open the project root” means “open the `cafe` folder itself”.

**Starting here?** If you don’t have Python yet, [check for Python first](install_python.md). If it’s installed, [create the folder and save your file](install_python.md#cafe). There are steps for Windows, macOS and Linux. Then come back here.

Open **PowerShell** from Start on Windows, or search for **Terminal** on macOS or Linux. If you see `>>>`, enter `exit()` first. Choose one block below and press Enter after each line.

**Windows PowerShell**

```powershell
Set-Location ~/cafe
Get-Location
Get-ChildItem -Name
```

**macOS or Linux**

```bash
cd ~/cafe
pwd
ls
```

The first line takes you into `cafe` inside your home folder (`~`). The second shows its address. The third lists its contents. **Continue when the address ends in `cafe` and the list includes `hello.py`.**

If your project is somewhere else, use the address of the folder containing your file. For example, a Windows path with a space might look like `Set-Location "C:\Users\Anna\My cafe"`. Use your own address. If the command failed, the terminal is still in the previous folder.

## 2. Why put another folder beside your file?

Iryna brings Anna a second recipe book.

“We now have two menus. The summer lemonade takes one spoonful of syrup. The winter one takes two. How do we change one recipe without accidentally changing the other?”

“Give each menu its own book.”

Programs sometimes need different versions of the same tool. For instance, `requests` is ready-made code for fetching data online. A collection of reusable code like this is a **library**. We’ll give the café a separate place inside `cafe` to install libraries. This is a **virtual environment**.

| What you’ll see | What it’s for |
|---|---|
| `cafe` | The folder holding the entire café project |
| `cafe/hello.py` | The file where you write and edit your code |
| `cafe/.venv` | A folder Python will create for the project’s tools |

`hello.py` and `.venv` sit **side by side**. Stay in `cafe`. Keep the leading dot in `.venv`.

## 3. Create the environment once

**Windows PowerShell**

```powershell
py -m venv .venv
```

If only `python` worked in the previous lesson, use `python -m venv .venv`.

**macOS or Linux**

```bash
python3 -m venv .venv
```

“Why am I typing almost the same word twice?”

“If you asked me to create a folder called Receipts, which part tells me what to do and which part gives it a name?”

`-m venv` asks Python to run its built-in tool for creating environments. The last word, `.venv`, names the folder.

Wait for the prompt to return. If nothing was printed, check for yourself. In PowerShell type `Get-ChildItem -Force -Name`. On macOS or Linux type `ls -a`. Look for both `hello.py` and `.venv`. On Mac and Linux a leading dot hides a folder from ordinary listings.

On Ubuntu or Debian, if you see `ensurepip is not available`, run `sudo apt install python3-venv` and repeat the creation step. For other errors, [check the message before continuing](troubleshooting.md).

## 4. Choose the environment for this window { #activate }

The folder exists. Now tell the terminal which Python to use. This is called **activation**.

**Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS or Linux with bash or zsh**

```bash
source .venv/bin/activate
```

You’ll usually see `(.venv)` at the start of the prompt. If PowerShell says running scripts is disabled, leave your settings alone. Replace the first word `python` in the commands below with `.\.venv\Scripts\python.exe`. For example, `.\.venv\Scripts\python.exe hello.py` runs your file directly. In that case you can skip deactivation too.

## 5. Run yesterday’s program

After activation these commands work on all three systems.

```text
python -c "import sys; print(sys.executable)"
python hello.py
```

The first line asks Python for its own address. Copy the whole line for now. We’ll explain the syntax later. **Look for `.venv` in that address.** If it’s missing, return to step 4 before installing anything.

The second line runs your greeting. If you put your name in the file yesterday, you should see it today.

“Python’s address changed. Why is the greeting the same?”

“Because we ran the same file.” Anna pointed at `hello.py`.

## 6. Where does a library go?

The greeting works with Python alone. For the [next lesson](python_mental_model.md) Anna needs `requests`. Connect to the internet. The first line calls `pip`, the tool that installs packages. Wait for it to finish before typing the second line.

```text
python -m pip install requests
python -c "import requests; print(requests.__file__)"
```

Find `cafe`, `.venv` and `requests` in the printed address. You can now point to your own program and the installed library.

## 7. Come back tomorrow

If you activated the environment, type `deactivate` or close the window. Your file and libraries stay on disk.

1. Open a new terminal and [return to `cafe`](#find-cafe).
2. [Activate the environment](#activate) in the new window.
3. Run `python hello.py`. You can reuse both the environment and the installed library.

**Check yourself.** What would you open to edit the greeting? Which folder would you choose if your editor asked you to open a project?

<details markdown="1">
<summary>Anna’s answer</summary>

I edit `hello.py`, open `cafe` as my project and choose the Python inside `.venv` to run the file.

</details>

Continue to [how Python runs a file](python_mental_model.md). The reference below can wait until you need to share the project or open it in another program.

---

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
| PowerShell: running scripts is disabled | Windows blocks `Activate.ps1` | run `.\.venv\Scripts\python.exe hello.py` without activation, no policy change needed |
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
