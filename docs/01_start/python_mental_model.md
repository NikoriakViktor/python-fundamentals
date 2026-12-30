---
title: "Як працює Python: інтерпретатор, байткод, pip, sys.path"
description: "Команда python hello.py запускає інтерпретатор: він перекладає текст у байткод, а віртуальна машина Python виконує його."
---

# Як працює Python: інтерпретатор, байткод, `pip`, `sys.path`

**Коротко.** Команда `python hello.py` запускає інтерпретатор: він перекладає текст у байткод, а віртуальна машина Python виконує його. Бібліотеки `import` шукає в папках зі списку `sys.path`, тому пакет, встановлений для іншого Python, він не побачить.

[English](../en/01_start/python_mental_model.md) · **Українська**

Анна вже двічі запускала свій `hello.py`: спершу Python, який щойно [встановила](install_python.md), потім Python з [`.venv` проєкту кафе](environment_setup.md). Обидва рази на екрані з'явилося «Привіт, я Анна». Працює — і добре? Максим так не вважає. Він пообіцяв допомагати з однією умовою: не даватиме готових відповідей, лише питання. І перше питання таке: «Яка програма насправді надрукувала твоє "Привіт"?» Більшість проблем на старті виникає не через синтаксис Python, а через нерозуміння, **що саме запускається на комп'ютері**. На цій сторінці Анна будує цю модель крок за кроком: від файлу `hello.py` до тексту на екрані.

!!! tip "Інтерактивна схема"
    Усе, про що йдеться нижче, зібрано в одну клікабельну схему: [Що саме запускає твій код](../interactive/python_mental_model.html). Клікни будь-який блок або пройди сценарій Анни крок за кроком: «python hello.py», «import requests», «ModuleNotFoundError», «Клітинка в Jupyter».

## Ситуація: «я ж встановила!»

Наступного ранку Анна дописує в `hello.py` бібліотеку `requests`, яку вчора поставила у `.venv`:

```python
print("Привіт, я Анна")
print("Вчу Python, щоб допомогти кафе «Смачно»")
import requests
print("requests", requests.__version__)
```

Вона відкриває **новий** термінал, переходить у папку `cafe` і, не активуючи venv, пише `python3 hello.py`.

🤔 **Як думаєш:** що надрукує останній рядок, якщо вчора pip поставив у `.venv` версію `requests-2.34.2`?

- `requests 2.34.2` — бібліотеку ж установлено;
- `ModuleNotFoundError` — бо venv не активовано;
- щось третє.

Анна ставить на перший варіант. На Ubuntu вийшло третє:

```text
$ python3 hello.py
Привіт, я Анна
Вчу Python, щоб допомогти кафе «Смачно»
requests 2.31.0
```

А з активованим venv:

```text
(.venv) $ python hello.py
Привіт, я Анна
Вчу Python, щоб допомогти кафе «Смачно»
requests 2.34.2
```

— Я ж ставила 2.34.2! Звідки 2.31.0? — пише Анна Максимові.

— Вірю, — відповідає він. — А куди саме ти її ставила? І який `python` виконав файл цього разу?

Анні ще пощастило: у системному Python Ubuntu теж знайшлася якась `requests`. Там, де її немає (наприклад, на Windows Анни без venv чи в порожньому середовищі `other_env`, яке з'явиться нижче), той самий рядок закінчується так:

```text
Traceback (most recent call last):
  File "…/cafe/hello.py", line 3, in <module>
    import requests
ModuleNotFoundError: No module named 'requests'
```

Файл той самий, комп'ютер той самий.

> **Головне питання розділу:** як той самий код може працювати в одному місці й падати в іншому — і що насправді виконує код, коли Анна запускає файл?

Максим пропонує розкласти все на **п'ять речей**, які на старті здаються одним цілим:

| Річ | Що це | Головне питання |
|---|---|---|
| інтерпретатор `python` | програма, що виконує код | **який саме** файл `python` запущено? |
| `pip` | встановлювач бібліотек | **у який** python він поставив пакет? |
| venv | окрема папка з власним python і бібліотеками | **чи** цей python з venv? |
| IDE (PyCharm, VS Code) | редактор | **який** інтерпретатор у ній вибрано? |
| Jupyter / Colab | ноутбук у браузері; **кернел** — процес python, що виконує його клітинки | на **якому** python працює кернел? |

Усі п'ять питань зводяться до одного: **який python виконує код і які бібліотеки він бачить**. Анна розбирає їх по черзі.

Перші три Анна вже тримала в руках: [інтерпретатор](install_python.md), [`pip` і venv](environment_setup.md). Редактор і ноутбуки в неї з'являться далі — розділи про них на цій сторінці позначені 📍 і посиланням на крок, де Анна до них дійде. Зараз їх можна прочитати як карту наперед, а повернутися — коли дійдеш до відповідного кроку.

## Програма, процес та інтерпретатор

— Твій `hello.py` — це програма? — питає Максим.

Анна вагається. Відкриває файл Блокнотом — там просто текст.

**Програма** — це файл з інструкціями для комп'ютера. Поки вона лежить на диску, нічого не відбувається. Коли її запускають, операційна система створює **процес** — запущену програму з власною пам'яттю. Програма завершилася — процес зник, а з ним і все, що було в його пам'яті.

`hello.py` — не програма для комп'ютера, а **текст**. Процесор не вміє його виконувати. Це робить **інтерпретатор Python** — програма, яка:

1. читає код;
2. перекладає його у простіші інструкції;
3. виконує їх.

— А де він лежить, цей інтерпретатор? — питає Максим.

Інтерпретатор — звичайний **файл** на диску. Наприклад:

| Де | Файл інтерпретатора |
|---|---|
| Linux / macOS, системний Python | `/usr/bin/python3` |
| venv на Linux / macOS | `твій_проєкт/.venv/bin/python` |
| venv на Windows | `твій_проєкт\.venv\Scripts\python.exe` |

На одному комп'ютері таких файлів зазвичай кілька: системний Python, встановлений вручну, по одному в кожному venv. Дізнатися, **який саме** виконує код, можна з самого коду:

```python
import sys

print(sys.executable)
```

Вивід у проєкті Анни з активованим venv (Linux, Python 3.12; тут і далі початок шляху до папки `cafe` скорочено до `…`):

```text
…/cafe/.venv/bin/python
```

— Запам'ятай цей рядок, — каже Максим. — Коли щось «не бачить» бібліотеку, перше питання — що друкує `sys.executable`.

- ✅ Python = програма (інтерпретатор), тобто конкретний файл
- ❌ Python ≠ IDE
- ❌ Python ≠ бібліотеки

## Що відбувається, коли ти пишеш `python` у терміналі

**Термінал** — вікно, у якому пишуть команди текстом. Усередині працює **оболонка** (shell): `bash` чи `zsh` на macOS і Linux, PowerShell на Windows. Вона читає команду і запускає потрібну програму.

Команда

```bash
python hello.py
```

означає: «знайди програму з назвою `python` і передай їй файл `hello.py`».

— Файлів `python` на комп'ютері кілька, — нагадує Максим. — Як оболонка вибирає, який запустити? Невже шукає по всьому диску?

Ні — це було б надто довго. Оболонка дивиться в змінну середовища **PATH** — список папок, розділених `:` (на Windows — `;`). Вона перебирає папки **зліва направо** і запускає **перший** знайдений файл з такою назвою.

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph S1["Анна пише команду"]
        direction LR
        A1["python hello.py"] --> A2["шукати файл<br>з назвою python"]
    end
    subgraph S2["перша папка в PATH: .venv/bin"]
        direction LR
        B1{"є файл python?"} -->|так| B2[".venv/bin/python"]
        B1 -->|ні| B3["наступна папка<br>в PATH"]
    end
    subgraph S3["ОС запускає знайдений файл"]
        direction LR
        C1["процес python"] --> C2["читає hello.py"]
    end
    S1 --> S2 --> S3

    class A1,A2,C2 step
    class B1 warning
    class B2,C1 success
    class B3 step
```

Подивитися, який файл знайде оболонка:

=== "macOS / Linux"

    ```bash
    which python
    ```

=== "Windows"

    ```bash
    where.exe python
    ```

Справжній приклад з Linux, на якому виконувалися приклади розділу: до активації venv команди `python` там **не було взагалі** — лише `python3` (`/usr/bin/python3`). Тому інструкції в книзі пишуть «якщо `python` не працює — використай `python3`».

🤔 **Як думаєш:** Анна активувала venv. Що покаже `which python`?

- `/usr/bin/python3`, бо це «справжній» Python;
- python з папки `.venv`;
- нічого, бо команди `python` на цьому Linux немає.

??? success "Перевір себе"
    Python з `.venv`. Активація **додає папку `.venv/bin` на початок PATH**, тож оболонка знаходить python там першим:

    ```text
    …/cafe/.venv/bin/python
    ```

    Після `deactivate` PATH повертається до попереднього, і `python` знову не знаходиться.

— А редактор теж шукає в PATH? — питає Максим.

!!! note "IDE не користується PATH"
    Коли тиснеш ▶ у PyCharm чи VS Code, редактор нічого не шукає в PATH: він запускає **повний шлях** до інтерпретатора, вибраного в налаштуваннях проєкту. Тому в терміналі і в IDE можуть працювати **різні** python. Редактора в Анни ще немає, але Максим просить запам'ятати це вже зараз: коли вона дійде до [PyCharm](pycharm.md), там буде та сама пастка, що й з новим терміналом без `(.venv)`.

## Від тексту до дії: байткод і віртуальна машина

Інтерпретатор запущено. Що він робить з текстом? Анна бере простий приклад без сторонніх бібліотек — середню ціну трьох страв з меню кафе:

```python
import statistics

prices = [120, 90, 150]
print("Середня ціна:", statistics.mean(prices))
```

— Як думаєш, python читає файл рядок за рядком і одразу виконує? — питає Максим.

Не зовсім. Спершу **компілятор** перекладає весь файл у **байткод** — набір простих інструкцій. Потім **віртуальна машина Python** (PVM) виконує ці інструкції одну за одною. Обидва — частини того самого процесу `python`, а не окремі програми. «Віртуальна машина» тут — просто назва виконавця байткоду, а не VirtualBox.

Байткод можна побачити модулем `dis`. Ось справжній байткод рядка `print("Привіт!")` у Python 3.12 (в інших версіях інструкції трохи відрізняються):

```python
import dis

dis.dis(compile('print("Привіт!")', "hello.py", "exec"))
```

```text
  0           0 RESUME                   0

  1           2 PUSH_NULL
              4 LOAD_NAME                0 (print)
              6 LOAD_CONST               0 ('Привіт!')
              8 CALL                     1
             16 POP_TOP
             18 RETURN_CONST             1 (None)
```

`LOAD_NAME` — знайти ім'я `print`, `LOAD_CONST` — взяти рядок, `CALL` — викликати функцію з одним аргументом. Байткод — не машинний код процесора: його розуміє лише PVM, тому той самий `.py` працює на Windows, macOS і Linux.

### Python рахує ще під час перекладу

Що саме Python робить на цьому кроці — просто переписує текст іншими літерами чи вже щось обчислює? Анна перевіряє це на замовленні з [першої програми](01_first_program.ipynb): кава за 55 грн і сирник за 70.

🤔 **Як думаєш:** у рядку `55 + 70` додавання відбувається…

1. щоразу, коли програма доходить до цього рядка;
2. ще під час перекладу в байткод, до запуску;
3. лише якщо результат надрукувати.

Анна ставить на перший варіант: додавати ж треба тоді, коли програма дійде до рядка.

```python
import dis

dis.dis(compile("55 + 70", "<рядок>", "eval"))   # кава + сирник
```

```text
  0           0 RESUME                   0

  1           2 RETURN_CONST             0 (125)
```

??? success "Перевір себе"
    Правильна відповідь — 2, і Анна тут помилилася. У байткоді немає жодного додавання: є готова константа `125` — сума чека за каву й сирник. Python помітив, що обидва числа відомі заздалегідь, і порахував вираз **під час компіляції** в байткод. Програмі лишається тільки повернути готове число.

### «Інтерпретована» чи «компільована»?

Python зазвичай називають **інтерпретованою мовою** — не тому, що компіляції немає (вона є, у байткод), а тому що ти запускаєш програму просто з джерельного файлу, без окремого кроку «спочатку скомпілювати в exe». Правильніше думати про це не як про бінарний вибір, а як про спектр: швидкість зворотного зв'язку проти швидкості виконання.

### Спершу перекласти, потім виконати

У [першій програмі](01_first_program.ipynb) одна незакрита лапка зупинила весь файл. Тепер можна пояснити чому.

Максим перевіряє, чи Анна зрозуміла різницю між «перекласти» і «виконати».

🤔 **Як думаєш:** у файлі `bad.py` два рядки, і в другому забули дужку. Що виведе `python bad.py`?

```python
print("перший рядок")
print("другий"
```

- «перший рядок», а потім помилку;
- лише помилку;
- нічого.

??? success "Перевір себе"
    Лише помилку — перший рядок **не виконується**. Компілятор перекладає весь файл до того, як PVM виконає хоч одну інструкцію, і зупиняється на синтаксичній помилці:

    ```text
      File "…/bad.py", line 2
        print("другий"
             ^
    SyntaxError: '(' was never closed
    ```

Байткод **імпортованих** модулів Python зберігає в папці `__pycache__` (файли `.pyc`), щоб наступного разу не компілювати знову. Для головного файлу, який запускаєш, `.pyc` не створюється. Наприклад, після `python hello.py`, де `hello.py` імпортує сусідній `greet.py`, у папці з'явився лише `__pycache__/greet.cpython-312.pyc`.

Ось увесь запуск `python hello.py` по кроках, з тими самими даними:

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph R1["компіляція"]
        direction LR
        R1a["hello.py<br>4 рядки тексту"] --> R1b["байткод<br>синтаксис коректний"]
    end
    subgraph R2["import statistics"]
        direction LR
        R2a{"папка скрипта?"} -->|ні| R2b{"/usr/lib/python3.12?"}
        R2b -->|так| R2c["statistics.py<br>завантажено"]
    end
    subgraph R3["prices = [120, 90, 150]"]
        direction LR
        R3a["prices → список<br>у пам'яті процесу"]
    end
    subgraph R4["print(...)"]
        direction LR
        R4a["statistics.mean(prices)<br>= 120"] --> R4b["Середня ціна: 120"]
    end
    subgraph R5["кінець файлу"]
        direction LR
        R5a["процес завершився<br>prices зникла"]
    end
    R1 --> R2 --> R3 --> R4 --> R5

    class R1a,R1b,R3a,R4a step
    class R2a,R2b warning
    class R2c,R4b success
    class R5a step
```

Ці кроки можна пройти й в [інтерактивній схемі, сценарій ①](../interactive/python_mental_model.html#run). Файли з першої програми, `silent.py` і `broken.py`, розібрано разом із їхнім байткодом на схемі [Шлях рядка від .py до екрана](../interactive/flow_01_start_print.html#silent).

## Звідки береться `import`: `sys.path`

— На кроці `import statistics` python шукає модуль, — каже Максим. — Де саме?

У списку папок `sys.path`. Порядок такий:

1. папка скрипта;
2. **стандартна бібліотека** — модулі, що приходять разом з Python (`statistics`, `json`, `pathlib`…);
3. **`site-packages`** — папка для сторонніх бібліотек, які ставить pip. У **кожного** python вона своя.

Перший збіг виграє. Не знайшов ніде — `ModuleNotFoundError`.

```python
import sys

for folder in sys.path:
    print(folder)
```

Вивід python-а з `.venv` (скрипт лежить у `cafe`):

```text
…/cafe
/usr/lib/python312.zip
/usr/lib/python3.12
/usr/lib/python3.12/lib-dynload
…/cafe/.venv/lib/python3.12/site-packages
```

Перші чотири папки — від базового Python, спільні для всіх venv, створених з нього. Остання — особиста полиця **цього** venv. Звідки взявся конкретний модуль, показує його `__file__`:

```python
import statistics

print(statistics.__file__)
```

```text
/usr/lib/python3.12/statistics.py
```

!!! warning "Не називай свої файли як модулі"
    Папка скрипта стоїть у `sys.path` першою. Файл `statistics.py` поруч із `hello.py` знайдеться раніше за стандартний модуль і «сховає» його. Так і вийшло: `import statistics` виконав локальний файл, а `statistics.mean(...)` впав з `AttributeError: module 'statistics' has no attribute 'mean'`.

## pip: доставка бібліотек на конкретну полицю

— А тепер `requests`, — каже Максим. — Її немає в стандартній бібліотеці. Хто її приносить і куди кладе?

`pip` — **менеджер пакетів**. Команда

```bash
pip install requests
```

- завантажує пакет з інтернету (з PyPI — каталогу бібліотек Python);
- розпаковує його в `site-packages` **того python, яким pip запущено**.

Остання частина — ключова. Команда `pip` — маленький скрипт, перший рядок якого вказує на «свій» python. Справжні перші рядки файлу `.venv/bin/pip`:

```text
#!…/cafe/.venv/bin/python3
# -*- coding: utf-8 -*-
import re
```

— Що буде, якщо в PATH першим знайдеться `pip` від одного python, а `python` — від іншого? — питає Максим.

Пакет ляже не туди. Тому надійніше запускати pip **через** потрібний python:

```bash
python -m pip install requests
python -m pip --version
```

`-m pip` означає «запусти модуль pip **цим** python». Вивід `--version` показує, куди pip ставитиме пакети:

```text
pip 24.0 from …/cafe/.venv/lib/python3.12/site-packages/pip (python 3.12)
```

- ✅ pip встановлює бібліотеки — у `site-packages` свого python
- ❌ pip НЕ запускає код
- ❌ pip НЕ ставить пакет «у комп'ютер» — лише в один конкретний python

## venv: окрема полиця для кожного проєкту

### Проблема без venv

— Уяви, що в тебе два проєкти, — каже Максим. — Один хоче pandas першої версії, інший — другої. Куди ставити?

Якщо встановлювати бібліотеки глобально, усі проєкти ділять одну полицю:

```text
Python
 ├ numpy v1
 ├ pandas v2
 └ matplotlib v3
```

Інший проєкт може вимагати інші версії тих самих бібліотек — 💥 конфлікт. А ще з часом уже не згадаєш, які бібліотеки потрібні якому проєкту.

### Рішення — venv

`venv` створює для проєкту **окремий python з окремою полицею бібліотек**:

```text
Project A
 └ .venv → власний python і власні бібліотеки

Project B
 └ .venv → інший python і інші бібліотеки
```

### Створення

=== "Windows"

    ```bash
    python -m venv .venv
    ```

=== "macOS / Linux"

    ```bash
    python3 -m venv .venv
    ```

### Що всередині

— Як думаєш, що таке venv фізично? — питає Максим. Анна відкриває папку й бачить: venv — це просто **папка**. Справжній вміст свіжого `.venv` (Linux, Python 3.12):

```text
.venv
├── bin
│   ├── Activate.ps1
│   ├── activate
│   ├── activate.csh
│   ├── activate.fish
│   ├── pip
│   ├── pip3
│   ├── pip3.12
│   ├── python -> python3
│   ├── python3 -> /usr/bin/python3
│   └── python3.12 -> python3
├── include
│   └── python3.12
├── lib
│   └── python3.12
│       └── site-packages
├── lib64 -> lib
└── pyvenv.cfg
```

- `bin/python` — **посилання** на базовий Python: мова та сама, копії Python немає. На Windows замість `bin` — папка `Scripts` з `python.exe`;
- `lib/python3.12/site-packages` — своя полиця бібліотек; у свіжому venv там лише `pip` (на Windows — `Lib\site-packages`);
- `activate` — скрипти активації для різних оболонок;
- `pyvenv.cfg` — звідки взято базовий Python. Справжній вміст (без рядка `command` зі шляхом):

```text
home = /usr/bin
include-system-site-packages = false
version = 3.12.3
executable = /usr/bin/python3.12
```

Починаючи з Python 3.13, venv кладе всередину ще й `.gitignore`, щоб папка не потрапила в Git.

### Активація

=== "Windows"

    ```bash
    .venv\Scripts\activate
    ```

=== "macOS / Linux"

    ```bash
    source .venv/bin/activate
    ```

Активація змінює **лише PATH** поточного терміналу: ставить `.venv/bin` (`.venv\Scripts`) на початок списку й додає `(.venv)` до рядка запрошення. На Linux:

```text
до активації:     python не знайдено
після активації:  …/cafe/.venv/bin/python
перша папка PATH: …/cafe/.venv/bin
```

Вийти — `deactivate`. Активація — лише зручність: можна обійтися без неї й запускати python за повним шляхом, `.venv/bin/python hello.py`. Так роблять IDE.

- ✅ venv ізолює бібліотеки
- ❌ venv НЕ змінює мову Python
- ❌ venv НЕ працює «сам»: його python треба запустити — через активацію, повний шлях або вибір в IDE

Покроково Анна вже зробила це в розділі [Як створити віртуальне середовище Python: `venv` і `pip`](environment_setup.md).

## Вау: один файл — два різні python

— Тепер перевір свою модель, — пропонує Максим.

Анна створює в `cafe` два середовища: `.venv`, куди встановлює `requests`, і свіже `other_env`. Файл `hello.py`:

```python
import sys

print("Python:", sys.executable)
import requests
print("requests", requests.__version__, "з", requests.__file__)
```

Запуск python-ом з `.venv`:

```text
Python: …/cafe/.venv/bin/python
requests 2.34.2 з …/cafe/.venv/lib/python3.12/site-packages/requests/__init__.py
```

🤔 **Як думаєш:** що виведе **той самий файл**, якщо запустити його командою `other_env/bin/python hello.py`?

- те саме — бібліотеку ж встановлено на цьому комп'ютері;
- рядок `Python: …` і помилку;
- лише помилку, бо `import` перевіряється до запуску.

??? success "Перевір себе"
    Рядок `Python: …`, а потім `ModuleNotFoundError`:

    ```text
    Python: …/cafe/other_env/bin/python
    Traceback (most recent call last):
      File "…/cafe/hello.py", line 3, in <module>
        import requests
    ModuleNotFoundError: No module named 'requests'
    ```

    `import` — звичайна інструкція: вона виконується, коли PVM до неї доходить, тому перший `print` встигає спрацювати. А шукає вона в `sys.path` **цього** python, де остання папка — `other_env/lib/python3.12/site-packages`. Там лише `pip`.

Ось і відповідь на головне питання. Код однаковий; відрізняється python, який його виконує, а з ним — полиця бібліотек. «Я ж встановила» — правда, але **в інший python**. Анна дивиться на свій новий термінал: `(.venv)` на початку рядка немає, тож `python3` знайшовся в `/usr/bin`, а не в `.venv`. Цей сценарій покроково — в [інтерактивній схемі, сценарій ③](../interactive/python_mental_model.html#err).

## IDE: редактор, який запускає вибраний python

📍 Анна дійде до цього на кроці [PyCharm](pycharm.md) / [VS Code](vscode.md). Тут — лише що редактор робить з інтерпретатором.

IDE (PyCharm, VS Code) — це **редактор коду**. Вона:

* допомагає писати код;
* підсвічує синтаксис і помилки;
* запускає Python.

ВАЖЛИВО: IDE **сама не виконує код**. Вона викликає інтерпретатор — той, що **вибраний у налаштуваннях проєкту** — і передає йому шлях до файлу. Від цього вибору залежить усе: які бібліотеки бачить код, куди IDE ставить пакети, які імпорти підсвічує червоним.

```text
PyCharm / VS Code
   ↓  вибраний інтерпретатор
.venv/bin/python
   ↓  sys.path
бібліотеки з .venv/lib/python3.12/site-packages
```

Де вибрати інтерпретатор:

- **PyCharm** — у правому нижньому куті вікна (рядок стану) або **Settings → Python → Interpreter**; докладно — [PyCharm: інтерпретатор](pycharm.md#інтерпретатор-який-python-виконує-код);
- **VS Code** — палітра команд → **Python: Select Interpreter**; докладно — [VS Code: віртуальне середовище та інтерпретатор](vscode.md#віртуальне-середовище-та-інтерпретатор).

Вбудований термінал IDE — окрема історія: це звичайна оболонка з PATH. Чи активовано в ньому venv, видно з `(.venv)` на початку рядка.

## Jupyter: браузер, сервер і кернел

📍 Анна дійде до цього на кроці [Jupyter на своєму комп'ютері](jupyter.md), після редактора.

Максим попереджає наперед: «Коли відкриєш ноутбук, `import requests` може впасти знову». І коли це станеться, Анна напише йому вже не «чому», а «який python у ноутбука?». Це правильне питання, і ось чому.

Ноутбук — це інтерфейс запуску Python. Він складається з трьох частин:

- **інтерфейс у браузері** (JupyterLab, Notebook, або ноутбук у VS Code чи PyCharm) показує клітинки й вивід, але код не виконує;
- **Jupyter Server** — програма, яку запускає команда `jupyter lab`: відкриває й зберігає `.ipynb`, запускає кернели;
- **кернел (kernel)** — **окремий процес python**, що виконує код клітинок і тримає в пам'яті всі змінні.

```mermaid
sequenceDiagram
    participant B as Браузер
    participant S as Jupyter Server
    participant K as Кернел (python з .venv)
    B->>S: Shift+Enter, текст клітинки
    S->>K: виконай цей код
    K->>K: x = 42 у пам'яті процесу
    K-->>S: вивід print
    S-->>B: показати під клітинкою
    Note over K: Restart = новий процес,<br>змінні зникли
```

### Який python у кернела: kernelspec

Кожен кернел описано файлом `kernel.json` (разом з папкою це **kernelspec**). Головне в ньому — `argv`: команда, якою сервер запускає кернел. Перший елемент — шлях до python. `kernel.json` venv-а Анни, зареєстрованого як кернел:

```text
{
 "argv": [
  "…/cafe/.venv/bin/python",
  "-Xfrozen_modules=off",
  "-m",
  "ipykernel_launcher",
  "-f",
  "{connection_file}"
 ],
 "display_name": "Python (cafe)",
 ...
}
```

У стандартного кернела `Python 3 (ipykernel)` в `argv` стоїть просто `"python"`: Jupyter підставляє туди той python, на якому працює сам сервер. У такому кернелі `sys.executable` збігся з python сервера, хоча команди `python` у PATH не було.

Зареєструвати venv як кернел допомагає пакет **ipykernel** (у терміналі з активованим venv):

```bash
python -m pip install ipykernel
python -m ipykernel install --user --name python-course --display-name "Python Course (.venv)"
```

Тепер кернел треба **вибрати**:

```text
Python Course (.venv)
```

У JupyterLab — назва кернела вгорі праворуч у ноутбуці; у VS Code і PyCharm — список кернелів над ноутбуком (**Select Kernel**). Список зареєстрованих кернелів — `jupyter kernelspec list`. Докладно — [Jupyter локально: кернели](jupyter.md#кернели-як-підключити-venv).

🤔 **Як думаєш:** у клітинці виконано `x = 42`. Потім **Kernel → Restart Kernel**, і в новій клітинці — `print(x)`. Що буде?

- `42`, бо клітинка з `x = 42` є в ноутбуці;
- `NameError`;
- `None`.

??? success "Перевір себе"
    `NameError`. Змінні живуть у процесі-кернелі, а не у файлі `.ipynb`. Restart завершує процес і запускає новий — з порожньою пам'яттю. Результат, отриманий через `jupyter_client` для двох кернелів (стандартного і `Python (cafe)`):

    ```text
    NameError: name 'x' is not defined
    ```

    Щоб відновити стан, виконай клітинки знову: **Restart Kernel and Run All Cells**.

Звідси два правила для ноутбуків:

- перевірка, де працює кернел, — та сама клітинка `import sys; print(sys.executable)`;
- встановлювати бібліотеки з ноутбука — через `%pip install назва`: так пакет потрапить у python **кернела**, а не в той, що першим знайдеться в PATH.

Цей шлях клітинки — в [інтерактивній схемі, сценарій ④](../interactive/python_mental_model.html#jup).

## Colab: та сама схема, але в хмарі

📍 Анна дійде до цього на кроці [Google Colab](colab.md) — варіанті для комп'ютера, на якому нічого не встановлено.

На ноутбуці кафе Python не встановлено, тож там Анна відкриватиме [Google Colab](colab.md). Це те саме «браузер → сервер → кернел», але сервер і кернел працюють на віртуальній машині Google. На комп'ютері лише браузер. Тому:

- venv і вибір інтерпретатора не потрібні: python і популярні бібліотеки вже є на машині;
- пакети ставиш `%pip install` — і вони живуть **до кінця сесії**, разом зі змінними й файлами в `/content`;
- клітинку з `%pip install` тримай на початку ноутбука, щоб наступного разу виконати її першою.

## 🚨 Найчастіші помилки

Анна виписує собі три ситуації: на першій вона вже спіткнулася, на двох інших Максим радить не спіткнутися, коли дійде до редактора й ноутбуків (на них спотикаються майже всі).

### ❌ «Я встановила бібліотеку, але import не працює»

Причина: pip встановив пакет в **інший** python. Перевір `sys.executable` у коді й `python -m pip --version` у терміналі: шляхи мають вести в одну папку.

### ❌ «У PyCharm працює, а в ноутбуці ні»

Причина: різні інтерпретатор і кернел. У PyCharm вибрано python з `.venv`, а кернел ноутбука працює на іншому. Вибери кернел цього venv або постав пакет через `%pip install`.

### ❌ «Python зламався»

Зазвичай: venv не активовано. Термінал знаходить інший python (або не знаходить жодного), а з ним — інші бібліотеки. Перевір `(.venv)` на початку рядка.

Як шукати причину `ModuleNotFoundError`:

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    E["ModuleNotFoundError"] --> Q1{"sys.executable веде<br>в .venv проєкту?"}
    Q1 -->|ні| F1["вибери інтерпретатор<br>або кернел з .venv"]
    Q1 -->|так| Q2{"python -m pip show пакет<br>знаходить пакет?"}
    Q2 -->|ні| F2["python -m pip install пакет<br>у ноутбуці: %pip install"]
    Q2 -->|так| Q3{"назва в import така сама,<br>як у pip install?"}
    Q3 -->|ні| F3["перевір назву модуля<br>beautifulsoup4 → import bs4"]
    Q3 -->|так| F4["запусти ще раз<br>у ноутбуці: Restart кернела"]

    class E error
    class Q1,Q2,Q3 decision
    class F1,F2,F4 success
    class F3 warning
```

## ✅ Золоте правило Python

Максим дає Анні одне правило на всі випадки. Перед роботою:

```text
Activate environment → Install packages → Run code
```

І головне: **встановлюй і запускай через той самий python**. У терміналі — `python -m pip install …` з активованим venv; в IDE — той самий `.venv` як інтерпретатор; у ноутбуці — кернел цього venv і `%pip install`.

## 🧠 Уся картина

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    YOU["hello.py<br>текст програми"]
    IDE["IDE<br>PyCharm, VS Code"]
    TERM["термінал<br>python hello.py"]
    NB["ноутбук<br>Jupyter, Colab"]
    YOU --> IDE
    YOU --> TERM
    YOU --> NB
    subgraph VENV[".venv — папка проєкту"]
        PY["bin/python<br>інтерпретатор"]
        SITE["site-packages<br>сторонні бібліотеки"]
    end
    STD["стандартна бібліотека<br>разом з базовим Python"]
    PIP["pip"]
    OUT["вивід на екран"]
    IDE -->|вибраний у налаштуваннях| PY
    TERM -->|перший у PATH| PY
    NB -->|кернел за kernel.json| PY
    PY -->|import, sys.path| STD
    PY -->|import, sys.path| SITE
    PIP -->|python -m pip install| SITE
    PY -->|print| OUT

    class YOU warning
    class IDE,TERM,NB step
    class PY,OUT success
    class SITE,STD step
    class PIP decision
```

Анна, яка роками організовувала роботу кафе, пояснює собі все кухнею:

| Річ       | Аналогія           |
| --------- | ------------------ |
| Python    | кухня              |
| pip       | доставка продуктів |
| venv      | окрема кухня       |
| libraries | інгредієнти        |
| IDE       | робочий стіл       |
| Notebook  | кулінарна книга    |

Доставка (pip) везе продукти на ту кухню, адресу якої їй дали. Готуєш на іншій — продуктів там немає.

Головна ідея:

- Python = Interpreter — конкретний файл, який виконує код
- pip = Package manager — ставить бібліотеки в site-packages свого python
- venv = Isolation — окрема папка з власним python і бібліотеками
- IDE = Tool — редактор, що запускає вибраний python
- Notebook = Interface — інтерфейс до кернела, окремого процесу python

Якщо це зрозуміло — 80% проблем з Python зникають.

## 🧭 Перевір розуміння

Максим ставить Анні шість питань наостанок.

1. Чому `pip install` «успішно» поставив пакет, а програма все одно падає з `ModuleNotFoundError`?
2. Чому після активації venv команда `python` запускає інший файл, ніж до неї?
3. Чому файл із синтаксичною помилкою в останньому рядку не виконує навіть перший?
4. Чому `python -m pip install` надійніший за просто `pip install`?
5. Чому після Restart кернела змінні зникають, хоча клітинки з ними лишилися в ноутбуці?
6. Чому Python називають інтерпретованою мовою, якщо `dis` показав, що він компілює код у байткод?

<details markdown>
<summary>Відповіді</summary>

1. Пакет ліг у `site-packages` того python, яким запущено pip, а код виконує інший python з іншим `sys.path`. Порівняй `sys.executable` і `python -m pip --version`.
2. Активація ставить `.venv/bin` (`.venv\Scripts`) на початок PATH, а оболонка запускає перший знайдений файл `python`.
3. Python спершу компілює весь файл у байткод і лише потім виконує його; на синтаксичній помилці компіляція зупиняється.
4. `-m pip` запускає pip саме того python, що стоїть перед `-m`, тож пакет гарантовано потрапить у його `site-packages`. Окрема команда `pip` може належати іншому python з PATH.
5. Змінні живуть у пам'яті процесу-кернела, а не у файлі `.ipynb`. Restart завершує процес і запускає новий з порожньою пам'яттю.
6. Бо компіляція відбувається автоматично, у момент запуску: ти запускаєш `python script.py` прямо з джерельного файлу, без окремого кроку «зібрати exe». Байткод виконує віртуальна машина Python, а не процесор напряму.

</details>

## Що далі

Тепер Анна знає, що саме запускає її код: термінал знаходить `python` у `PATH`, інтерпретатор компілює файл у байткод і виконує його, а `import` шукає бібліотеки на полиці саме цього python. Максим питає вже не про те, **що** запускається, а про те, **як** писати: «Твій код читатиме не тільки комп'ютер. Як писати так, щоб через пів року ти сама його зрозуміла?» Python має на це відповідь, вбудовану в саму мову: [Дзен Python українською: `import this` із поясненнями](zen_of_python.md).

Далі в цій частині:

- [Дзен Python українською: `import this` із поясненнями](zen_of_python.md) — `import this` у REPL, який Анна вже вміє відкривати.
- [PyCharm](pycharm.md) або [VS Code](vscode.md) — вибрати в редакторі інтерпретатор з `.venv`.
- [Jupyter локально](jupyter.md) — підключити venv як кернел.
- [Google Colab](colab.md) — коли під рукою комп'ютер без Python.

## Документація Python

- [Використання інтерпретатора Python](https://docs.python.org/uk/3/tutorial/interpreter.html) — як запускати python і передавати йому файл (українською).
- [Віртуальні середовища та пакети](https://docs.python.org/uk/3/tutorial/venv.html) — venv і pip у Tutorial (українською).
- [`venv`](https://docs.python.org/3/library/venv.html) — розділ «How venvs work»: що робить активація, `sys.prefix`, запуск без активації.
- [`sys.executable`](https://docs.python.org/3/library/sys.html#sys.executable) і [`sys.path`](https://docs.python.org/3/library/sys.html#sys.path), а також [як формується `sys.path`](https://docs.python.org/3/library/sys_path_init.html).
- [Installing Python Modules](https://docs.python.org/3/installing/index.html) — чому `python -m pip` і куди ставляться пакети.
- Глосарій: [bytecode](https://docs.python.org/3/glossary.html#term-bytecode), [virtual machine](https://docs.python.org/3/glossary.html#term-virtual-machine), [virtual environment](https://docs.python.org/3/glossary.html#term-virtual-environment); модуль [`dis`](https://docs.python.org/3/library/dis.html) — як читати байткод.
- [Installing the IPython kernel](https://ipython.readthedocs.io/en/stable/install/kernel_install.html) і [Jupyter: Kernels](https://docs.jupyter.org/en/latest/projects/kernels.html) — кернели для різних середовищ.
