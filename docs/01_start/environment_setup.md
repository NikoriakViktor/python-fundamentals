---
title: "Як створити віртуальне середовище Python: venv і pip"
description: "У папці проєкту виконай python -m venv .venv, потім активуй середовище: .venv\\Scripts\\activate у Windows або source .venv/bin/activate у macOS і Linux."
---

# Як створити віртуальне середовище Python: `venv` і `pip`

**Коротко.** У папці проєкту виконай `python -m venv .venv`, потім активуй середовище: `.venv\Scripts\activate` у Windows або `source .venv/bin/activate` у macOS і Linux. Після цього `pip install` ставить бібліотеки лише для цього проєкту.

[English](../en/01_start/environment_setup.md) · **Українська**

Python у Анни вже є — [Як встановити Python на Windows, macOS і Linux](install_python.md), — і `hello.py` друкує її перші рядки. Для проєкту кафе вона знайшла в інтернеті команду `pip install pandas` (бібліотека для таблиць), виконала її на своєму Windows — і все запрацювало. Максим не сварить, а питає: «Через місяць ти почнеш другий проєкт, і йому знадобиться інша версія `pandas`. Куди ти її поставиш, якщо перша вже стоїть на весь комп'ютер?» Анна не знає. А на Linux Максима, як вона бачила, `pip` узагалі відмовився ставити пакет у системний Python і сам порадив `python3 -m venv`. Відповідь на обидві ситуації — віртуальне середовище.

Що вже є: Python, термінал, `PATH` і `hello.py`. Що додає цей крок: **одну папку `.venv` на проєкт** і звичку ставити бібліотеки тільки туди. Редактор і ноутбуки підключатимуться до цієї папки в наступних розділах.

> **Головне питання розділу:** як зробити так, щоб кожен проєкт мав свій Python зі своїми бібліотеками і проєкти не заважали один одному?

> 🧭 **Інтерактивна схема:** [Що саме запускає твій код](https://nikoriak.dev/python-fundamentals/interactive/python_mental_model.html#imp) — сценарій «② import requests ✅»: як `python -m pip` кладе пакет у `site-packages` саме твого `.venv` і як `import` його там знаходить.

Для кожного проєкту ми використовуємо **віртуальне середовище (venv)** — ізольований Python, який містить тільки бібліотеки цього проєкту. Це потрібно, щоб:

- ✅ бібліотеки не конфліктували між проєктами
- ✅ на різних комп'ютерах було однакове середовище
- ✅ ноутбуки працювали однаково

## Слова, без яких далі не обійтися

| Слово | Простими словами |
|---|---|
| **термінал** | вікно, де команди вводять текстом. На Windows — **PowerShell** (або Terminal), на macOS — **Terminal**, на Linux — будь-який емулятор термінала |
| **інтерпретатор** | програма `python` (на Windows `python.exe`), яка читає твій код і виконує його. Саме її ти встановлюєш, коли «ставиш Python» |
| **`PATH`** | список папок, у яких система шукає програму, коли ти вводиш команду. Вводиш `python` — система перебирає папки з `PATH` по черзі й запускає **перший** знайдений `python` |
| **бібліотека, пакет** | чужий готовий код, який підключають командою `import` (наприклад, `pandas`) |
| **`pip`** | менеджер пакетів: завантажує бібліотеки з інтернету й кладе їх у конкретний Python |
| **venv** | папка `.venv` у проєкті: свій `python` і своя папка для бібліотек. Те, що ставиш у venv, бачить лише він |
| **активація** | команда, яка в **цьому** терміналі ставить папку `.venv` першою в `PATH`. Після неї `python` і `pip` означають Python з `.venv` |

Перші три слова ти вже знаєш з [попереднього розділу](install_python.md). Як усе це з'єднується в одну картину — від команди в терміналі до виводу на екрані — Анна розбере одразу після цього розділу в [ментальній моделі Python](python_mental_model.md).

## 1. Створення віртуального середовища

Перейди у корінь проєкту (`cd` — change directory, змінити папку):

```bash
cd your_project_folder
```

Створи середовище:

```bash
python -m venv .venv
```

(якщо не працює → використай `python3`)

`-m venv` означає «запусти вбудований модуль `venv`», а `.venv` — ім'я папки, яку він створить. Буде створено папку `.venv/`. ⚠️ Цю папку **не потрібно** додавати в Git.

Анна робить так для проєкту кафе: створює папку `cafe`, кладе туди свій `hello.py` і в цій папці виконує `python3 -m venv .venv` (у неї на Windows — `python -m venv .venv`). Усередині `.venv` на Linux:

```text
$ ls .venv
bin  include  lib  lib64  pyvenv.cfg
$ ls .venv/bin
Activate.ps1  activate  activate.csh  activate.fish  pip  pip3  pip3.12  python  python3  python3.12
```

🤔 **Як думаєш:** у `.venv/bin` лежить свій `python`. Це копія Python на сотні мегабайт чи щось інше?

<details markdown="1">
<summary>Перевір себе</summary>

Не копія всього Python. Venv бере інтерпретатор і стандартну бібліотеку з базового Python, з якого його створили (на Linux `python` у `.venv/bin` — посилання на нього), а своє в нього — лише папка для бібліотек `lib/…/site-packages` і файл `pyvenv.cfg`, що вказує на базовий Python. Тому свіжий venv займає мало місця, а бібліотеки, які ти в нього поставиш, бачить тільки він. Докладно, з `sys.path`, — у [ментальній моделі Python](python_mental_model.md#venv-окрема-полиця-для-кожного-проєкту).

</details>

## 2. Активація середовища

**🪟 Windows (PowerShell)**

```bash
.venv\Scripts\activate
```

Якщо виникла помилка виконання скриптів — виконай **один раз**:

```bash
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

і повтори активацію.

**🍎 macOS / 🐧 Linux**

```bash
source .venv/bin/activate
```

Після успішної активації у терміналі з'явиться `(.venv)` — це означає, що середовище активне.

Максим просить Анну перевірити, що змінилося, тією самою командою `which`:

```text
(.venv) $ which python
…/.venv/bin/python
```

Тепер `python` — це Python з папки `.venv` проєкту (початок шляху тут скорочено до `…`). Анна запускає в папці `cafe` той самий `hello.py`, що й у попередньому розділі:

```text
(.venv) $ python hello.py
Привіт, я Анна
Вчу Python, щоб допомогти кафе «Смачно»
(.venv) $ python -c "import sys; print(sys.executable)"
…/cafe/.venv/bin/python
```

Вивід той самий, а виконав його **інший** файл `python`: учора `/usr/bin/python3`, сьогодні `…/cafe/.venv/bin/python`. Ба більше, на Linux Максима команди `python` без venv узагалі не було — вона з'явилася лише після активації. Чому так і що це змінює для бібліотек, Анна розбере в наступному розділі, [ментальній моделі Python](python_mental_model.md). Активація нічого не встановлює і не змінює саму мову: вона лише ставить `.venv` першою в `PATH` **цього** терміналу. Відкриєш новий термінал — активуй знову.

Перевірити з самого Python, який інтерпретатор виконує код, можна й так — це працює однаково в терміналі, PyCharm, VS Code і Jupyter:

```bash
python -c "import sys; print(sys.executable)"
```

## 3. Встановлення бібліотек

Якщо в проєкті є файл `requirements.txt` (список потрібних бібліотек):

```bash
pip install -r requirements.txt
```

Перевірка:

```bash
pip list
```

Анна ставить у venv бібліотеку `requests`, яку системний Python Ubuntu відмовився приймати. Тепер усе проходить:

```text
(.venv) $ python -m pip install requests
…
Successfully installed certifi-2026.11.20 charset_normalizer-3.5.3 idna-3.22 requests-2.34.2 urllib3-2.8.1
(.venv) $ python -c "import requests; print(requests.__file__)"
…/cafe/.venv/lib/python3.12/site-packages/requests/__init__.py
```

Пакет ліг у `site-packages` усередині `.venv` — і більше нікуди. Разом з `requests` pip сам поставив чотири бібліотеки, від яких вона залежить.

Якщо сумніваєшся, у який Python потрапить пакет, пиши `python -m pip install …` замість `pip install …`: так пакет гарантовано встановиться в той Python, який запускає команда `python`.

## 4. Деактивація середовища

Після завершення роботи:

```bash
deactivate
```

## 5. Чому venv не в Git

Віртуальне середовище **не додається** у Git (`.venv/` вже в `.gitignore` репозиторію), бо воно:

- містить локальні файли Python
- відрізняється на Windows / macOS / Linux
- може займати сотні мегабайт
- відтворюється автоматично через `requirements.txt`

👉 У репозиторій додається тільки код, а не середовище. Детальніше: [офіційна рекомендація GitHub](https://docs.github.com/en/get-started/getting-started-with-git/ignoring-files).

## Пізніше: venv у редакторі й ноутбуці

Ці два кроки знадобляться, коли Анна дійде до [PyCharm](pycharm.md) і [Jupyter](jupyter.md). Зараз їх можна пропустити: там вони пояснені докладно, а тут зібрані коротко, щоб усе про venv лежало в одному місці.

### venv у PyCharm

Коротко нижче; повний гайд — [PyCharm](pycharm.md) (а для VS Code — [VS Code](vscode.md)).

1. **File → Settings** (macOS: **PyCharm → Settings**)
2. **Python → Interpreter** (у старіших версіях PyCharm — **Project → Python Interpreter**)
3. **Add Interpreter → Add Local Interpreter → наявне середовище (Existing)**
4. Обери:
   - Windows: `project_folder/.venv/Scripts/python.exe`
   - macOS/Linux: `project_folder/.venv/bin/python`
5. **OK**

### venv у Jupyter Notebook

Коротко нижче; докладно про запуск Jupyter, кернели й `%pip` — [Jupyter локально](jupyter.md).

**Кернел** (kernel) — процес Python, який виконує клітинки ноутбука. Щоб ноутбук бачив бібліотеки з venv, кернел має запускати Python саме з цього venv.

Встанови Jupyter kernel:

```bash
pip install ipykernel
```

Додай середовище як kernel:

```bash
python -m ipykernel install --user --name python-course --display-name "Python Course (.venv)"
```

У Notebook: `Kernel → Change Kernel → Python Course (.venv)`

## 🧭 Перевір розуміння

**1. Максим питає: «Ти активувала venv в одному терміналі, а потім відкрила другий і написала `pip install pandas`. Куди потрапив пакет?»**

<details markdown="1">
<summary>Відповідь</summary>

Не у venv. Активація змінює `PATH` лише в тому терміналі, де її виконали. У новому терміналі `pip` — це перший `pip`, який знайшовся в системному `PATH`, тобто той, що належить системному Python. Перевір `(.venv)` на початку рядка або `which pip` (на Windows — `where pip`).

</details>

**2. Чому venv не кладуть у Git, а `requirements.txt` — кладуть?**

<details markdown="1">
<summary>Відповідь</summary>

Venv — це сотні мегабайт файлів, зібраних під конкретну ОС і конкретний шлях на твоєму комп'ютері. `requirements.txt` — короткий список назв і версій, з якого на будь-якому комп'ютері можна відтворити таке саме середовище командою `pip install -r requirements.txt`.

</details>

**3. Що змінює активація: саму мову Python, бібліотеки чи щось третє?**

<details markdown="1">
<summary>Відповідь</summary>

Третє — порядок пошуку команд. Активація ставить папку з `python` і `pip` середовища першою в `PATH`. Мова та сама, бібліотеки ставиш ти; активація лише вирішує, **який** Python відповість на команду `python`.

</details>

## Документація Python

- [Віртуальні середовища та пакети](https://docs.python.org/uk/3/tutorial/venv.html) — розділ туторіалу українською: навіщо venv, як створити, активувати й ставити пакети через `pip`.
- [`venv`](https://docs.python.org/3/library/venv.html) — довідник модуля: що лежить у папці середовища, команди активації для різних оболонок і що активація робить з `PATH`.
- [Using Python on Windows](https://docs.python.org/3/using/windows.html) — Python install manager, команди `python` і `py`, розділ Troubleshooting, коли `python` не знаходиться.
- [Using Python on macOS](https://docs.python.org/3/using/mac.html) і [Using Python on Unix platforms](https://docs.python.org/3/using/unix.html) — встановлення на macOS і Linux.

## Далі

Venv є, `hello.py` запускається з нього, `requests` стоїть у `.venv`. Анна двічі запустила той самий файл і двічі отримала той самий вивід — але виконували його два різні `python`. Максим питає: «То яка програма насправді надрукувала твоє "Привіт" — і що вона робила з текстом файлу?» — [Ментальна модель Python](python_mental_model.md).
