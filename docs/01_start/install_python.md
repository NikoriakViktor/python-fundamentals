---
title: "Як встановити Python на Windows, macOS і Linux"
description: "Завантаж Python лише з офіційного сайту python.org: для Windows це Python install manager, для macOS — інсталятор, а в Linux Python зазвичай уже є."
---

# Як встановити Python на Windows, macOS і Linux

**Коротко.** Завантаж Python лише з офіційного сайту python.org: для Windows це Python install manager, для macOS — інсталятор, а в Linux Python зазвичай уже є. Перевір результат у терміналі командою `python --version` (на macOS і Linux — `python3 --version`).

[English](../en/01_start/install_python.md) · **Українська**

Анна вирішила вчитися програмувати, і перший вечір почався не з коду, а з питання: де цей Python узяти? Ноутбук у неї старенький, з Windows, і вона боїться щось зламати. Вона вводить у пошук «завантажити Python» і бачить десяток сайтів, кнопок і номерів версій: 3.15, 3.14, 3.16 «pre-release», «install manager», «full installer», Microsoft Store.

Вона пише Максиму: «Яку кнопку натиснути?» Максим, як завжди, відповідає питанням: «А як ти потім дізнаєшся, що встановилося саме те, що ти хотіла?»

> **Головне питання розділу:** що насправді з'являється на комп'ютері, коли «ставиш Python», — і як переконатися, що термінал запускає саме його?

Це перший крок книги, і в ньому три нові речі:

- **інтерпретатор** — програма `python` (на Windows `python.exe`), яка читає текст твого коду і виконує його. Саме її ти встановлюєш, коли «ставиш Python»;
- **термінал** — вікно, де команди вводять текстом: на Windows — **PowerShell** (або Terminal), на macOS — **Terminal**, на Linux — будь-який емулятор термінала;
- **`PATH`** — список папок, у яких термінал шукає програму, коли ти вводиш її назву.

Наприкінці розділу Анна вперше запустить Python і надрукує свій перший рядок. Усе інше — бібліотеки, venv, редактор, ноутбуки — наступні кроки.

## Звідки брати Python

Анна відкриває **[python.org/downloads](https://www.python.org/downloads/)** — офіційний сайт мови. Інші сайти, «збірки» й архіви з файлообмінників не потрібні: Python безкоштовний, і його автори публікують інсталятори самі.

На сторінці є таблиця «Active Python releases». Ось її стан на 21 грудня 2026 року:

| Версія | Статус | Перший випуск | Підтримка до |
|---|---|---|---|
| 3.16 | pre-release | 2027-10 (заплановано) | 2032-10 |
| 3.15 | bugfix | 2026-10-09 | 2031-10 |
| 3.14 | bugfix | 2025-10-07 | 2030-10 |
| 3.13 | security | 2024-10-07 | 2029-10 |
| 3.12 | security | 2023-10-02 | 2028-10 |
| 3.11 | security | 2022-10-24 | 2027-10 |
| 3.10 | end of life | 2021-10-04 | 2026-10-01 |

Найсвіжіший стабільний випуск — **Python 3.15.3** (8 грудня 2026).

🤔 **Як думаєш:** яку версію брати Анні?

- 3.16 — вона ж найновіша;
- 3.15 — найновіша стабільна;
- 3.10 — старші версії надійніші.

<details markdown="1">
<summary>Перевір себе</summary>

**3.15.** Статус `pre-release` означає, що версія ще в розробці: її викладають, щоб автори бібліотек встигли підготуватися, а не щоб на ній вчилися. Частина бібліотек на ній ще не встановиться. А 3.10 вже `end of life`: виправлень безпеки для неї більше не буде. Статус `bugfix` — версія, яку зараз активно лагодять. Беруть найновішу з таких.

</details>

Як читати номер `3.15.3`: `3` — мова Python 3, `15` — **версія мови** (нова виходить щоосені, з новими можливостями), `3` — **випуск виправлень** цієї версії. Для книги підходить будь-який Python **3.10+**, але ставити варто поточну стабільну версію.

## Що фізично з'являється на диску

Максим питає: «Ти думаєш, Python — це одна програма?» Насправді «встановити Python» означає покласти на диск кілька речей:

| Що | Навіщо | Де це видно |
|---|---|---|
| **інтерпретатор** | файл `python` / `python.exe`, який читає й виконує код | `sys.executable` |
| **стандартна бібліотека** | сотні модулів, що приходять разом з мовою: `json`, `pathlib`, `statistics`… | `import json` працює без встановлення |
| **`pip`** | менеджер пакетів: ставить сторонні бібліотеки з інтернету | `python -m pip --version` |
| **`venv`** | модуль, що створює віртуальні середовища ([наступний розділ](environment_setup.md)) | `python -m venv --help` |
| **лаунчер** (лише Windows) | команда `py`, яка вибирає одну з кількох встановлених версій | `py list` |
| **IDLE** | простий редактор, який іде разом з Python | меню програм / папка Python у Applications |

Максим показує це на своєму ноутбуці з Ubuntu 24.04, де Python уже є. `python3 -c "…"` означає «запусти Python і виконай код з лапок». Виводи:

```text
$ python3 -c "import sys; print(sys.executable, sys.version)"
/usr/bin/python3 3.12.3 (main, Dec 15 2026, 18:28:39) [GCC 13.3.0]
$ python3 -c "import json; print(json.__file__)"
/usr/lib/python3.12/json/__init__.py
$ python3 -m pip --version
pip 24.0 from /usr/lib/python3/dist-packages/pip (python 3.12)
```

Три різні місця: інтерпретатор лежить у `/usr/bin`, стандартна бібліотека — у `/usr/lib/python3.12` (там 201 файл і папка, серед них 167 модулів `.py`), а `pip` — ще в іншій папці. Те саме на будь-якій ОС, змінюються лише шляхи.

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    INST["інсталятор з python.org<br>або пакет системи"]
    subgraph DISK["що з'явилося на диску"]
        direction LR
        EXE["інтерпретатор<br>python / python.exe"]
        STD["стандартна бібліотека<br>json, pathlib, venv…"]
        PIP["pip<br>менеджер пакетів"]
        LAU["py<br>лаунчер, лише Windows"]
    end
    subgraph SYS["що змінилося в системі"]
        direction LR
        PATHV["PATH<br>папка з python додана"]
        MENU["меню програм<br>IDLE, Python"]
    end
    INST --> DISK
    DISK --> SYS

    class INST warning
    class EXE success
    class STD,PIP,LAU step
    class PATHV decision
    class MENU step
```

Зверни увагу на `PATH`: сам файл `python` на диску ще не означає, що термінал його знайде. Про це — розділ «Як термінал знаходить python» нижче.

## Windows: Python install manager

Анна на Windows, тож Максим радить офіційний спосіб, який описує документація Python для Windows.

**Python install manager** — невелика програма, що встановлює й оновлює версії Python. Взяти його можна:

- на [python.org/downloads](https://www.python.org/downloads/) — кнопка **Download Python install manager** (файл `python-manager-….msix`);
- у **Microsoft Store** — це той самий install manager;
- командою `winget` (для тих, хто ставить програми з термінала):

```text
winget install 9NQ7512CXL7T -e --accept-package-agreements --disable-interactivity
```

Після встановлення в терміналі з'являються команди `python`, `py` і `pymanager` (а також `python3`, яка поводиться як `python`). Документація радить:

- **`python`** — звичайна команда для запуску Python;
- **`py`** — коли версій кілька: `py` без аргументів запускає версію за замовчуванням, а `py -V:3.15` — конкретну;
- **`pymanager`** — те саме керування, але без аргументів показує довідку.

Керування версіями:

| Команда | Що робить |
|---|---|
| `py install 3.15` | встановити версію 3.15 |
| `py list` | показати встановлені версії |
| `py list --online 3.15` | показати версії, які можна встановити |
| `py uninstall 3.15` | видалити версію |
| `py help` | усі команди з параметрами |

Коли ти вперше встановлюєш якусь версію, менеджер може запропонувати **додати папку до `PATH`** — за замовчуванням це `%LocalAppData%\Python\bin`. Документація каже, що це необов'язково, якщо користуєшся `py`, але з цією папкою доступні й повні імена команд на кшталт `python3.15.exe`.

!!! note "Повний інсталятор (full installer) і галочка PATH"
    У старих інструкціях і відео Python ставлять **повним інсталятором** `python-3.x.x-amd64.exe`, і там просять поставити галочку **«Add python.exe to PATH»**. Без неї інсталятор не додає папку Python у `PATH`, і команда `python` у терміналі «не знаходиться». Документація позначає цей інсталятор **застарілим з версії 3.14**: для Python 3.16 і новіших його вже не випускатимуть. На python.org він ще лежить поруч (для 3.15.3), але для нового комп'ютера бери install manager.

Анна ставить install manager, а потім у PowerShell виконує `py install 3.15`. Виводів з її Windows тут немає: усі приклади цієї сторінки — з ноутбука Максима, а він працює на Linux. Що саме перевірити, — у розділі «Перевір, що встановилося».

## macOS: інсталятор з python.org

На macOS python.org пропонує інсталятор `.pkg` (для 3.15.3 — `python-3.15.3-macos11.pkg`). Він ставить:

- папку **Python 3.15** у **Applications** — у ній IDLE і **Install Certificates.command**;
- сам Python у `/Library/Frameworks/Python.framework`, а посилання на нього — у `/usr/local/bin/`.

Документація просить після встановлення двічі клацнути **Install Certificates.command**: так Python отримує сертифікати, потрібні для завантаження даних з HTTPS-сайтів.

Команда в терміналі — **`python3`** (або `python3.15`), а не `python`.

!!! warning "Python від Apple уже може бути"
    У нових macOS є `/usr/bin/python3` — зазвичай старіша й неповна версія, яку Apple ставить разом з інструментами Xcode (Command Line Tools). Документація Python каже: **не змінюй і не видаляй її**, нею користуються програми Apple. Після встановлення з python.org у тебе буде два Python поруч, і стандартні налаштування інсталятора роблять так, що `python3` запускає новий.

Ще один поширений спосіб на macOS — менеджер пакетів [Homebrew](https://brew.sh) (`brew install python`). Документація Python згадує його, але попереджає, що такі збірки готує не команда Python і вони можуть відставати від останньої версії.

## Linux: Python уже є

На більшості дистрибутивів Linux Python 3 уже встановлено, бо ним користується сама система. Команда — **`python3`**. Python, з яким прийшла система, не видаляй і не підміняй вручну: від нього залежать системні програми.

На Ubuntu 24.04:

```text
$ python --version
Command 'python' not found, did you mean:
  command 'python3' from deb python3
  command 'python' from deb python-is-python3
$ python3 --version
Python 3.12.3
```

Команди `python` тут немає взагалі, тільки `python3`. Тому в книзі часто пишемо «якщо `python` не працює — спробуй `python3`».

На Debian і Ubuntu модуль `venv` може йти окремим пакетом. Якщо в наступному розділі `python3 -m venv .venv` поскаржиться на `ensurepip`, встанови `python3-venv` системним менеджером пакетів (`sudo apt install python3-venv`).

### Чому на Linux не можна просто `pip install`

Максим показує ще одну спробу — поставити бібліотеку `requests` прямо в системний Python:

```text
$ python3 -m pip install requests
error: externally-managed-environment

× This environment is externally managed
╰─> To install Python packages system-wide, try apt install
    python3-xyz, where xyz is the package you are trying to
    install.

    If you wish to install a non-Debian-packaged Python package,
    create a virtual environment using python3 -m venv path/to/venv.
    Then use path/to/venv/bin/python and path/to/venv/bin/pip. Make
    sure you have python3-full installed.
…
hint: See PEP 668 for the detailed specification.
```

Ubuntu сама захищає системний Python: бібліотеки для своїх проєктів став **у віртуальне середовище**. Саме тому наступний крок книги — venv, ще до редактора й ноутбуків.

## Перевір, що встановилося

Тепер відповідь на питання Максима «як ти дізнаєшся, що встановилося саме те?». Встановлення змінює `PATH`, а вже відкритий термінал про це не знає, тому відкрий **новий** термінал.

| ОС | Команда | Що має бути |
|---|---|---|
| Windows | `python --version` або `py --version` | `Python 3.15.3` (або новіший) |
| Windows | `py list` | список встановлених версій |
| macOS, Linux | `python3 --version` | номер версії |
| будь-яка | `python3 -c "import sys; print(sys.executable)"` (на Windows — `python -c …`) | повний шлях до файлу інтерпретатора |

Якщо `python --version` не працює, спробуй `python3 --version`. Рекомендована версія для книги — **Python 3.10+**.

На Linux:

```text
$ python3 --version
Python 3.12.3
$ which python3
/usr/bin/python3
```

`which` (на Windows — `where`, у PowerShell — `where.exe`) показує, **який саме файл** запуститься за цією командою, тобто що знайшлося в `PATH` першим. Цю команду варто запам'ятати: вона відповідає на питання «який Python я зараз запускаю?».

## Як термінал знаходить python

Коли вводиш `python3`, термінал не шукає по всьому диску. Він бере змінну **`PATH`** — список папок — і перебирає їх зліва направо. Запускається **перший** знайдений файл з такою назвою. Ось як це відбувається на ноутбуці Максима:

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph P1["Максим вводить python3"]
        direction LR
        A1["команда<br>python3"] --> A2["взяти PATH<br>список папок"]
    end
    subgraph P2["перші папки PATH"]
        direction LR
        B1{"є файл python3?"} -->|ні| B2["наступна папка"]
    end
    subgraph P3["папка /usr/bin"]
        direction LR
        C1{"є файл python3?"} -->|так| C2["/usr/bin/python3<br>посилання на python3.12"]
    end
    subgraph P4["ОС запускає файл"]
        direction LR
        D1["процес python3.12"] --> D2["Python 3.12.3"]
    end
    subgraph P5["Максим вводить python"]
        direction LR
        E1{"файл python<br>у якійсь папці PATH?"} -->|ні| E2["command not found"]
    end
    P1 --> P2 --> P3 --> P4
    P4 ~~~ P5

    class A1,A2,B2 step
    class B1,C1,E1 warning
    class C2,D1,D2 success
    class E2 error
```

Тут `/usr/bin/python3` — не сам інтерпретатор, а посилання на файл `python3.12` у тій самій папці:

```text
$ readlink -f /usr/bin/python3
/usr/bin/python3.12
```

Звідси три правила:

- встановлений, але не доданий до `PATH` Python термінал **не знайде** — команда «не знаходиться»;
- якщо в `PATH` кілька папок з `python`, запуститься той, чия папка **раніше** в списку;
- `PATH` читається, коли відкривається термінал, тому після встановлення відкривай новий.

У наступному розділі це знадобиться: активація venv ставить папку `.venv` **першою** в `PATH`.

## Скільки Python тепер на комп'ютері

Друге питання Максима: «Скільки Python тепер на твоєму комп'ютері?» Анна каже: «Один, я ж ставила один раз». Максим показує свій ноутбук. `which -a` виводить **усі** збіги в `PATH`, а не лише перший:

```text
$ which -a python3
/usr/bin/python3
/bin/python3
```

Тут один і той самий файл: в Ubuntu `/bin` — посилання на `/usr/bin`. Але є й файли з номером версії:

```text
$ /usr/bin/python3.10 --version
Python 3.10.19
$ /usr/bin/python3.12 --version
Python 3.12.3
```

А ще один Python Максим колись поставив окремим менеджером версій (pyenv) у свою домашню папку:

```text
$ …/.pyenv/versions/3.12.7/bin/python --version
Python 3.12.7
```

Три інтерпретатори на одному ноутбуці, і в кожного своя стандартна бібліотека й своє місце для бібліотек. Команда `python3` запускає лише один з них — той, що першим знайшовся в `PATH`. Це нормально, якщо ти **знаєш, який саме** запускаєш.

На Windows список показує `py list`, а конкретну версію запускає `py -V:3.15`. На macOS після python.org зазвичай два Python: від Apple і твій.

🤔 **Як думаєш:** Анна встановила Python 3.15, а через рік — 3.16. Що станеться з першим?

<details markdown="1">
<summary>Перевір себе</summary>

Нічого: версії ставляться поруч, кожна у свою папку. На Windows обидві будуть у `py list`, і `py -V:3.15` запустить стару. Новий випуск виправлень (3.15.3 → 3.15.4) замінює попередній випуск тієї самої версії, а нова версія мови (3.16) — окрема програма.

</details>

## Перший рядок: REPL

Python стоїть. Максим пропонує: «Спитай його щось». Якщо ввести в терміналі просто `python` (на macOS і Linux — `python3`, на Windows можна `py`) без файлу, відкривається **REPL** — інтерактивний режим із запрошенням `>>>`. Кожен рядок виконується одразу:

```text
$ python3
Python 3.12.3 (main, Dec 15 2026, 18:28:39) [GCC 13.3.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> print("Привіт, я Анна")
Привіт, я Анна
>>> 2 + 2
4
>>> exit()
```

Перший рядок REPL ще раз відповідає, **який** Python запущено: номер версії й платформа. Вийти — `exit()`, або `Ctrl+D` (macOS, Linux) / `Ctrl+Z`, потім `Enter` (Windows).

## Перший файл: `hello.py`

REPL забуває все, щойно його закриєш. Щоб код лишився, його пишуть у файл. Анна створює в будь-якому текстовому редакторі (на Windows підійде навіть Блокнот) файл `hello.py`:

```python
print("Привіт, я Анна")
print("Вчу Python, щоб допомогти кафе «Смачно»")
```

У терміналі вона переходить у папку з файлом (`cd` — change directory, змінити папку) і запускає його:

```text
$ python3 hello.py
Привіт, я Анна
Вчу Python, щоб допомогти кафе «Смачно»
```

`python3 hello.py` означає: «знайди в `PATH` програму `python3` і передай їй файл `hello.py`». Файл — лише текст, виконує його інтерпретатор. Чому в REPL `2 + 2` надрукувало `4`, а у файлі довелося писати `print()`, — розбираємо в розділі [Перша програма](01_first_program.ipynb).

## Типові проблеми

| Симптом | Питання Максима | Що робити |
|---|---|---|
| Windows: на `python` відкривається **Microsoft Store** | «Ти встановлювала Python чи тільки ярлик?» | встанови Python install manager; у меню Пуск відкрий **Manage app execution aliases** і перевір, що псевдоніми **Python (default)** увімкнені. Якщо вже увімкнені — вимкни й увімкни знову (так радить розділ Troubleshooting документації) |
| `python: command not found` / «не є внутрішньою або зовнішньою командою» | «А `python3` чи `py` знаходиться?» | на macOS і Linux пиши `python3`; на Windows спробуй `py`; відкрий **новий** термінал; для повного інсталятора — перевстанови з галочкою «Add python.exe to PATH» |
| `python --version` показує не ту версію | «Скільки Python у твоєму `PATH`?» | `which -a python3` (macOS, Linux) або `where.exe python` (Windows) — побачиш усі; на Windows запускай потрібну через `py -V:3.15` |
| macOS: `python3 --version` показує стару версію | «Чий це python3 — твій чи Apple?» | `which python3`: від Apple — `/usr/bin/python3`, з python.org — `/usr/local/bin/python3`; відкрий новий термінал після встановлення |
| `python3 hello.py` → `can't open file` | «У якій папці зараз термінал?» | перейди в папку з файлом командою `cd` або вкажи повний шлях до файлу |
| Linux: `pip install` → `externally-managed-environment` | «Куди саме ти хочеш поставити бібліотеку?» | не в системний Python: створи venv — [наступний розділ](environment_setup.md) |
| Linux: `python3 -m venv` скаржиться на `ensurepip` | «Модуль `venv` точно встановлений?» | `sudo apt install python3-venv` |

## 🧭 Перевір розуміння

**1. Максим питає: «Python на диску є, а термінал пише, що команди `python` немає. Як таке може бути?»**

<details markdown="1">
<summary>Відповідь</summary>

Термінал шукає програми лише в папках зі списку `PATH`. Якщо папку Python туди не додали (наприклад, повний інсталятор без галочки «Add python.exe to PATH») або термінал відкрито ще до встановлення, файл є, але термінал про нього не знає. Відкрий новий термінал; на Windows спробуй `py`.

</details>

**2. Чому для навчання беруть найновішу стабільну версію, а не pre-release?**

<details markdown="1">
<summary>Відповідь</summary>

Pre-release ще змінюється, і частина бібліотек на ній не встановлюється. Стабільну версію (`bugfix`) активно виправляють, і популярні бібліотеки її підтримують. Стара версія в статусі `end of life` не отримує навіть виправлень безпеки.

</details>

**3. Що точніше відповідає на питання «який Python я зараз запускаю»: `python --version` чи `which python`?**

<details markdown="1">
<summary>Відповідь</summary>

`which python` (на Windows `where.exe python`) або `sys.executable`. `--version` показує лише номер, а схожих Python на комп'ютері може бути кілька (у Максима два різні 3.12: системний `3.12.3` і `3.12.7` з pyenv). Повний шлях до файлу однозначний.

</details>

**4. Чому Ubuntu відмовляється ставити `requests` у системний Python?**

<details markdown="1">
<summary>Відповідь</summary>

Системним Python користуються програми самої Ubuntu, а їхні бібліотеки ставить менеджер пакетів системи. Якщо `pip` замінить їх іншими версіями, система може зламатися. Тому бібліотеки для своїх проєктів ставлять у віртуальне середовище — окрему папку, яку можна будь-коли видалити й створити знову.

</details>

## Практика

Зошити із завданнями й автоматичною перевіркою починаються з частини «Основи мови»: [Змінні й типи даних Python: задачі з розв'язками](https://nikoriak.dev/python-fundamentals/practice/02_basics/01_variables_types/). Тут практика — встановити Python, отримати у своєму терміналі вивід `--version` і `which` / `where.exe` і запустити свій `hello.py`.

## Документація Python

- [Using Python on Windows](https://docs.python.org/3/using/windows.html) — Python install manager: команди `python`, `py`, `pymanager`, `py install`, `py list`, розділ Troubleshooting (Microsoft Store, псевдоніми) і застарілий повний інсталятор.
- [Using Python on macOS](https://docs.python.org/3/using/mac.html) — що ставить `.pkg`, Install Certificates і Python від Apple в `/usr/bin/python3`.
- [Using Python on Unix platforms](https://docs.python.org/3/using/unix.html) — Python у дистрибутивах Linux.
- [Використання інтерпретатора Python](https://docs.python.org/uk/3/tutorial/interpreter.html) — як запустити інтерпретатор, REPL і вийти з нього (українською).
- [`sys.executable`](https://docs.python.org/3/library/sys.html#sys.executable) — шлях до інтерпретатора, який виконує код.

## Далі

Python стоїть, термінал його знаходить, `hello.py` працює. Але Ubuntu щойно показала, що ставити бібліотеки «на весь комп'ютер» не варто. Максим питає: «Через тиждень тобі знадобиться бібліотека для проєкту кафе. Куди ти її поставиш?» — [Як створити віртуальне середовище Python: `venv` і `pip`](environment_setup.md).
