# Налаштування середовища Python (venv)

Анна вирішила працювати на своєму комп'ютері. Вона знайшла в інтернеті команду `pip install pandas`, виконала її — і все запрацювало. Максим не сварить, а питає: «Через місяць ти почнеш другий проєкт, і йому знадобиться інша версія `pandas`. Куди ти її поставиш, якщо перша вже стоїть на весь комп'ютер?» Анна не знає. Відповідь на це питання — віртуальне середовище.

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

Як усе це з'єднується в одну картину — від команди в терміналі до виводу на екрані — показує [ментальна модель Python](python_mental_model.md).

## 0. Встанови Python

Якщо Python ще немає, встанови його з [python.org/downloads](https://www.python.org/downloads/).

- **Windows.** Офіційний спосіб — **Python install manager**: його можна завантажити з python.org/downloads або встановити з Microsoft Store (це той самий інсталятор). Після встановлення в терміналі з'являються команди `python` і `py`. Якщо під час першого встановлення Python менеджер запропонує додати папку до `PATH` — це необов'язково, якщо користуєшся `py`, але з нею доступно більше команд. Старіший «повний інсталятор» (full installer) документація Python позначає застарілим; у старих інструкціях там просять поставити галочку «Add python.exe to PATH».
- **macOS.** Інсталятор `.pkg` з python.org. Команда в терміналі — `python3`.
- **Linux.** Python 3 зазвичай уже встановлено, команда — `python3`. На Debian та Ubuntu модуль `venv` може йти окремим пакетом: якщо `python3 -m venv .venv` скаржиться на `ensurepip`, встанови `python3-venv` системним менеджером пакетів.

## 1. Перевір встановлений Python

Відкрий Terminal / PowerShell:

```bash
python --version
```

Якщо команда не працює:

```bash
python3 --version
```

Рекомендована версія: **Python 3.10+**

Чому дві команди? На macOS і багатьох Linux команда за замовчуванням зветься `python3`, а `python` може не існувати зовсім. Ось справжній запуск на Linux до створення venv:

```text
$ python3 --version
Python 3.12.3
$ which python3
/usr/bin/python3
```

`which` (на Windows — `where`) показує, **який саме файл** запуститься за цією командою, тобто що знайшлося в `PATH` першим. Цю команду варто пам'ятати: вона відповідає на питання «який Python я зараз запускаю?».

## 2. Створення віртуального середовища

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

## 3. Активація середовища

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

Тепер `python` — це Python з папки `.venv` проєкту (початок шляху тут скорочено до `…`). Активація нічого не встановлює і не змінює саму мову: вона лише ставить `.venv` першою в `PATH` **цього** терміналу. Відкриєш новий термінал — активуй знову.

Перевірити з самого Python, який інтерпретатор виконує код, можна й так — це працює однаково в терміналі, PyCharm, VS Code і Jupyter:

```bash
python -c "import sys; print(sys.executable)"
```

## 4. Встановлення бібліотек

Якщо в проєкті є файл `requirements.txt` (список потрібних бібліотек):

```bash
pip install -r requirements.txt
```

Перевірка:

```bash
pip list
```

Якщо сумніваєшся, у який Python потрапить пакет, пиши `python -m pip install …` замість `pip install …`: так пакет гарантовано встановиться в той Python, який запускає команда `python`.

## 5. Підключення venv у PyCharm

Коротко нижче; повний гайд — [PyCharm](pycharm.md) (а для VS Code — [VS Code](vscode.md)).

1. **File → Settings** (macOS: **PyCharm → Settings**)
2. **Python → Interpreter** (у старіших версіях PyCharm — **Project → Python Interpreter**)
3. **Add Interpreter → Add Local Interpreter → наявне середовище (Existing)**
4. Обери:
   - Windows: `project_folder/.venv/Scripts/python.exe`
   - macOS/Linux: `project_folder/.venv/bin/python`
5. **OK**

## 6. Використання venv у Jupyter Notebook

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

## 7. Деактивація середовища

Після завершення роботи:

```bash
deactivate
```

## 8. Чому venv не в Git

Віртуальне середовище **не додається** у Git (`.venv/` вже в `.gitignore` репозиторію), бо воно:

- містить локальні файли Python
- відрізняється на Windows / macOS / Linux
- може займати сотні мегабайт
- відтворюється автоматично через `requirements.txt`

👉 У репозиторій додається тільки код, а не середовище. Детальніше: [офіційна рекомендація GitHub](https://docs.github.com/en/get-started/getting-started-with-git/ignoring-files).

## 🧭 Перевір розуміння

**1. Максим питає: «Ти активувала venv в одному терміналі, а потім відкрила другий і написала `pip install pandas`. Куди потрапив пакет?»**

<details>
<summary>Відповідь</summary>

Не у venv. Активація змінює `PATH` лише в тому терміналі, де її виконали. У новому терміналі `pip` — це перший `pip`, який знайшовся в системному `PATH`, тобто той, що належить системному Python. Перевір `(.venv)` на початку рядка або `which pip` (на Windows — `where pip`).

</details>

**2. Чому venv не кладуть у Git, а `requirements.txt` — кладуть?**

<details>
<summary>Відповідь</summary>

Venv — це сотні мегабайт файлів, зібраних під конкретну ОС і конкретний шлях на твоєму комп'ютері. `requirements.txt` — короткий список назв і версій, з якого на будь-якому комп'ютері можна відтворити таке саме середовище командою `pip install -r requirements.txt`.

</details>

**3. Що змінює активація: саму мову Python, бібліотеки чи щось третє?**

<details>
<summary>Відповідь</summary>

Третє — порядок пошуку команд. Активація ставить папку з `python` і `pip` середовища першою в `PATH`. Мова та сама, бібліотеки ставиш ти; активація лише вирішує, **який** Python відповість на команду `python`.

</details>

## Документація Python

- [Віртуальні середовища та пакети](https://docs.python.org/uk/3/tutorial/venv.html) — розділ туторіалу українською: навіщо venv, як створити, активувати й ставити пакети через `pip`.
- [`venv`](https://docs.python.org/3/library/venv.html) — довідник модуля: що лежить у папці середовища, команди активації для різних оболонок і що активація робить з `PATH`.
- [Using Python on Windows](https://docs.python.org/3/using/windows.html) — Python install manager, команди `python` і `py`, розділ Troubleshooting, коли `python` не знаходиться.
- [Using Python on macOS](https://docs.python.org/3/using/mac.html) і [Using Python on Unix platforms](https://docs.python.org/3/using/unix.html) — встановлення на macOS і Linux.

## Далі

Venv є, Python знаходиться. Тепер Анні потрібен редактор, у якому зручно писати `.py`-файли, — Максим радить почати з [PyCharm](pycharm.md) (або з [VS Code](vscode.md), яким користується він сам).
