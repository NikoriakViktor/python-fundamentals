---
title: "Потоки, процеси й asyncio в Python: задачі з розв'язками"
description: "П'ять зошитів і 28 задач: що чекає, а що рахує, потоки й Lock, скрапер, процеси та asyncio. Кожну задачу перевіряє сам зошит, а розв'язок схований під кнопкою."
---

# Потоки, процеси й asyncio в Python: задачі з розв'язками

**[Почни із сюжетної розминки](https://nikoriak.dev/python-fundamentals/practice/07_concurrency/02_threads/)** Дві каси прочитали один залишок. Обидві додали по покупці, а звіт виріс на одну. Максим попросив відтворити порядок читань до записів.

**Коротко.** П'ять зошитів і 28 задач: що чекає, а що рахує, потоки й `Lock`, скрапер, процеси та `asyncio`. Кожну задачу перевіряє сам зошит, а розв'язок схований під кнопкою.

Акцію о дев'ятій диспетчерська витримала, огляд новин для Ірини збирається за секунди. Останній крок книги — закріпити потоки, процеси й `asyncio` руками.

Короткі зошити до частини [«Конкурентність»](../../07_concurrency/01_concurrency_intro.ipynb): у кожному — нагадування, приклад і 5–6 завдань з автоматичною перевіркою та прихованим розв'язком. Мережу й диск імітує `time.sleep`, тож усе працює офлайн; відкривай у Colab або локально.

- [I/O-bound і CPU-bound у Python: задачі на вимірювання](01_wait_or_compute.ipynb) — задачі, що чекають, і задачі, що рахують: `perf_counter`, `process_time`, оцінка часу в потоках. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/07_concurrency/01_wait_or_compute.ipynb)
- [Потоки в Python: задачі на `ThreadPoolExecutor` і `Lock`](02_threads.ipynb) — `ThreadPoolExecutor`, `Thread` вручну, стан гонитви й `Lock`, `submit` + `as_completed`, винятки в потоках. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/07_concurrency/02_threads.ipynb)
- [Парсинг на Python: задачі без мережі, з потоками](03_scraper.ipynb) — чисті функції розбору HTML, послідовний і конкурентний скрапер, спільна множина під замком, збір помилок. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/07_concurrency/03_scraper.ipynb)
- [Multiprocessing у Python: задачі на `ProcessPoolExecutor`](04_processes.ipynb) — `ProcessPoolExecutor`, що пакує `pickle`, шматки даних для процесів, вимір прискорення. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/07_concurrency/04_processes.ipynb)
- [asyncio в Python: задачі на `gather` і `Semaphore`](05_asyncio.ipynb) — `await` і `gather`, `wait_for`, блокуючий виклик, `Semaphore`, `to_thread`, `as_completed`. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/07_concurrency/05_asyncio.ipynb)

## Дві лінії й п’ять кухонь

Біля воріт парку Максим простягнув Анні конверт. На ньому з’явився план їхньої суботньої прогулянки. Ще й зупинка на вареники.

— А чому ти викреслив вареничну?

— Ти ж сама сказала, що вчора вона не відповіла.

— І я теж так зробила у звіті, — Анна спинилася. — Там однаковий `False` і для тих, хто сказав «зачинено», і для тих, хто мовчав. Якщо я відкрию вчорашній файл, то вже не зможу сказати, хто що відповів.

Максим провів олівцем лінію посередині конверта.

— Зліва запиши їхні слова. Справа — що сталося з дзвінком. Куди запишеш «час вийшов»?

**Зупинись перед запуском.** Є дві телефонні лінії. A мовчить, B каже «відчинено», C каже «зачинено», у D обривається зв’язок, E каже «відчинено». Запиши обидва поля для кожної кухні. Чи може C почати розмову, поки A мовчить? Коли починати відлік часу для C, якщо ми обмежуємо тривалість самого дзвінка?

[Відкрий локальну модель зміни](https://github.com/NikoriakViktor/python-fundamentals/tree/main/projects/restaurant_shift) і запусти з кореня репозиторію на Python 3.11 або новішому.

```bash
python projects/restaurant_shift/shift.py
python -m unittest discover -s projects/restaurant_shift
```

<details markdown="1">
<summary>Звір свій прогноз із записом Анни</summary>

— Зачинена тільки C. У B та E записую `open, ok`, у C — `closed, ok`. У A — `None, timeout`, у D — `None, error`. Поки A мовчить, B звільняє другу лінію для C. Годинник C запускаю, коли вона отримає лінію.

— Ти щойно розділила **стан кухні** й **результат запиту**. А `asyncio.Semaphore(2)` стежить, щоб одночасно телефонували щонайбільше двоє.

Анна обвела вареничну на плані й узяла Максима під руку. Дорогою сама придумала перевірку для карти кур’єрів. Якщо телефон кур’єра поза мережею, чи можна позначити його вільним? Допиши тест, у якому зв’язок обривається, а останнє відоме завдання зберігається.

</details>

## Після практики

Три ресторани відповідають за одну, дві й три секунди. Найповільніший іноді взагалі мовчить.

**Максим.** «Як зміниться час, якщо запити стартують разом? Чи можна показати Ірині звіт лише за двома ресторанами?»

Порівняй послідовне очікування з одночасним на локальній імітації. Поясни оцінки шість і три секунди за ідеальних умов. Обмеж час очікування та познач неповний результат. Окремо виміряй обчислення, перш ніж вибирати процеси.

**Точка росту.** Ірина хоче бачити звіт у браузері. Які функції й тести можна перенести без змін? Які рішення залежать від HTTP, користувача та сховища?

[Повернутися до вимірювання очікування](../../practice/07_concurrency/01_wait_or_compute.ipynb) · [Карта навчання](../../learning_path.md)

## Далі

Це остання практика книги. Що в тебе є наприкінці і куди йти далі — сайт на Django, вебсервіс на FastAPI чи аналіз даних — у фіналі розділу [«asyncio»](../../07_concurrency/06_asyncio.ipynb). [Зміст книги](../../index.md) завжди під рукою, коли треба повернутися до основ.
