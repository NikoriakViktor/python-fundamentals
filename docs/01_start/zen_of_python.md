---
title: "Дзен Python українською: import this із поясненнями"
description: "Дзен Python — це 19 коротких принципів Тіма Пітерса про те, яким має бути код: явне краще за неявне, просте краще за складне, помилки не мають минати мовчки."
---

# Дзен Python українською: `import this` із поясненнями

**Коротко.** Дзен Python — це 19 коротких принципів Тіма Пітерса про те, яким має бути код: явне краще за неявне, просте краще за складне, помилки не мають минати мовчки. Оригінал покаже команда `import this`.

[English](../en/01_start/zen_of_python.md) · **Українська**
## Філософія мови Python

Python у Анни стоїть, venv працює, і вона вже знає, яка програма виконує її `hello.py`. Тепер вона хоче знати, як пишуть «правильно». Максим відповідає не порадою, а питанням: «Як думаєш, для кого ти пишеш код — для комп'ютера чи для людини, яка читатиме його через пів року?» І показує дев'ятнадцять рядків, які автори Python сховали всередині самої мови.

> **Головне питання розділу:** що на Python вважають гарним кодом — і як це зрозуміти ще до першої справжньої програми?

Python — це не просто мова програмування.
Вона має власну **філософію дизайну коду**, яка називається **Zen of Python**.

Не намагайся зараз усе запам'ятати. Прочитай раз, а потім повертайся: кожна наступна частина книги покаже якийсь із цих принципів на справжньому коді.

---

## 🐍 Як побачити Zen of Python

Відкрий REPL — інтерактивний Python, у якому Анна надрукувала свій перший рядок у розділі [Як встановити Python на Windows, macOS і Linux](install_python.md#перший-рядок-repl): у терміналі введи `python` (на macOS і Linux — `python3`), а потім:

```python
import this
```

Python виведе:

```
The Zen of Python, by Tim Peters
```

та 19 принципів написання коду.

---

## 📜 Zen of Python (оригінал)

```
Beautiful is better than ugly.
Explicit is better than implicit.
Simple is better than complex.
Complex is better than complicated.
Flat is better than nested.
Sparse is better than dense.
Readability counts.
Special cases aren't special enough to break the rules.
Although practicality beats purity.
Errors should never pass silently.
Unless explicitly silenced.
In the face of ambiguity, refuse the temptation to guess.
There should be one-- and preferably only one --obvious way to do it.
Although that way may not be obvious at first unless you're Dutch.
Now is better than never.
Although never is often better than *right* now.
If the implementation is hard to explain, it's a bad idea.
If the implementation is easy to explain, it may be a good idea.
Namespaces are one honking great idea -- let's do more of those!
```

---

## 🇺🇦 Переклад і пояснення

### ✅ Beautiful is better than ugly

Красиве краще за потворне. Код повинен бути зрозумілим і акуратним.

Python заохочує читабельність.

---

### ✅ Explicit is better than implicit

Явний код кращий за приховану магію.

```python
# добре
total = price * quantity

# погано
do_magic()
```

З першого рядка видно, що рахується сума: ціна, помножена на кількість. З другого не видно нічого — щоб зрозуміти, що зробить `do_magic()`, доведеться шукати її код.

---

### ✅ Simple is better than complex

Просте краще за складне. Рішення має бути максимально простим.

---

### ✅ Complex is better than complicated

Складне краще за заплутане. Іноді складність неминуча,
але код не повинен бути заплутаним.

---

### ✅ Flat is better than nested

Пласке краще за вкладене. Менше вкладеності → легше читати.

```python
# погано
if a:
    if b:
        if c:

# краще
if a and b and c:
```

Умови `if` розбираємо в частині [Основи мови](../02_basics/04_bool_and_conditions.ipynb); поки що досить бачити, що три сходинки відступів читати важче, ніж один рядок.

---

### ✅ Readability counts

Читабельність важлива. Код читають частіше, ніж пишуть.

---

### ✅ Errors should never pass silently

Помилки не мають минати непомітно. Помилки потрібно бачити.

```python
try:
    run()
except:
    pass   # ❌ погано
```

Тут програма «ковтає» будь-яку помилку і мовчить, тож ніхто не дізнається, що щось пішло не так. Як ловити помилки правильно — у розділі про [винятки](../04_program/03_exceptions.ipynb). А першу помилку Python ти побачиш уже в [першій програмі](01_first_program.ipynb): одна незакрита лапка, і Python одразу каже `SyntaxError`, замість того щоб мовчки виконати «щось».

---

### ✅ In the face of ambiguity, refuse the temptation to guess

Коли щось неоднозначно, не вгадуй. Python не намагається "вгадувати".

Краще явна помилка.

---

### ✅ One obvious way to do it

Має бути один — і бажано лише один — очевидний спосіб це зробити. У Python зазвичай є один рекомендований спосіб.

Це протилежність Perl:

> "There is more than one way to do it"

---

### ✅ Now is better than never

![Логотип Python і рядок із Дзену Python: Now is better than never (зараз краще, ніж ніколи)](../assets/img/now-is-better-than-never.webp){ width="1400" height="764" style="height:auto;border-radius:12px" }

Краще зараз, ніж ніколи. Працююче рішення краще ідеального плану.

---

### ✅ If implementation is hard to explain — it's a bad idea

Якщо код складно пояснити —
він, ймовірно, неправильний.

---

### ✅ Namespaces are one honking great idea

Простори імен — ключова ідея Python. **Простір імен** — це окрема «кімната» для імен: змінна `total` в одній кімнаті не заважає змінній `total` в іншій.

Саме тому існують:

* modules (модулі — окремі файли з кодом, кожен зі своїми іменами);
* packages (пакети — папки з модулями);
* virtual environments (віртуальні середовища — окремий набір бібліотек для кожного проєкту, див. [venv](environment_setup.md)).

Детально простори імен розбираємо в розділі [Простори імен і LEGB](../03_functions/03_namespaces_legb.ipynb).

---

## 🧠 Історія створення

Zen of Python був написаний у **1999 році**
розробником Python **Tim Peters**.

У 2001 році його додали у Python як приховану
пасхалку — модуль `this`.

---

## 🥚 Пасхалка №1 — шифрування

Текст Zen у модулі `this`
зашифрований за допомогою:

```
ROT13 cipher
```

Python розшифровує його під час імпорту.

---

## 🥚 Пасхалка №2 — Dutch joke

```
Although that way may not be obvious at first unless you're Dutch.
```

Жарт про творця Python —
**Guido van Rossum**, який є голландцем.

---

## 🥚 Пасхалка №3 — import antigravity

Спробуй:

```python
import antigravity
```

🙂

---

## 🧠 Чому Zen of Python важливий

Python навчає не тільки синтаксису,
а **мисленню програміста**.

Zen визначає:

* стиль коду
* архітектуру
* дизайн API
* культуру Python community

---

## ✅ Головна ідея

Python — це мова, де:

> Код пишеться для людей,
> а не тільки для комп’ютера.

Тепер у Анни є відповідь на питання Максима: код пишуть для людини, яка його читатиме, — і цією людиною часто буде вона сама.

## Документація Python

- [PEP 20 — The Zen of Python](https://peps.python.org/pep-0020/) — оригінальний текст і пояснення, як знайти його в самому Python.
- [Глосарій Python](https://docs.python.org/3/glossary.html) — короткі означення термінів (namespace, module, package), які трапляються в Zen і далі в книзі.

## Далі

Принципи є, але писати довгий код у REPL чи Блокноті незручно: жодних підказок, а помилку видно лише після запуску. Максим питає: «Якщо в Блокноті ти пропустиш одну лапку в сотому рядку, як ти її знайдеш?» — і пропонує редактор коду: [PyCharm](pycharm.md) (або [VS Code](vscode.md), яким користується він сам).

---

## 🐍 Happy Pythoning!
