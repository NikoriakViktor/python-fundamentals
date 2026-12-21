# Практика: Конкурентність

Акцію о дев'ятій диспетчерська витримала, огляд новин для Ірини збирається за секунди. Останній крок книги — закріпити потоки, процеси й `asyncio` руками.

Короткі зошити до частини [«Конкурентність»](../../07_concurrency/01_concurrency_intro.ipynb): у кожному — нагадування, приклад і 5–6 завдань з автоматичною перевіркою та прихованим розв'язком. Мережу й диск імітує `time.sleep`, тож усе працює офлайн; відкривай у Colab або локально.

- [Чекати чи рахувати: вимірювання](01_wait_or_compute.ipynb) — задачі, що чекають, і задачі, що рахують: `perf_counter`, `process_time`, оцінка часу в потоках. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/07_concurrency/01_wait_or_compute.ipynb)
- [Потоки: Thread, ThreadPoolExecutor, Lock](02_threads.ipynb) — `ThreadPoolExecutor`, `Thread` вручну, стан гонитви й `Lock`, `submit` + `as_completed`, винятки в потоках. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/07_concurrency/02_threads.ipynb)
- [Скрапер без мережі](03_scraper.ipynb) — чисті функції розбору HTML, послідовний і конкурентний скрапер, спільна множина під замком, збір помилок. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/07_concurrency/03_scraper.ipynb)
- [Процеси: ProcessPoolExecutor](04_processes.ipynb) — `ProcessPoolExecutor`, що пакує `pickle`, шматки даних для процесів, вимір прискорення. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/07_concurrency/04_processes.ipynb)
- [asyncio: корутини, gather, Semaphore](05_asyncio.ipynb) — `await` і `gather`, `wait_for`, блокуючий виклик, `Semaphore`, `to_thread`, `as_completed`. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/07_concurrency/05_asyncio.ipynb)

## Далі

Це остання практика книги. Що в тебе є наприкінці і куди йти далі — сайт на Django, вебсервіс на FastAPI чи аналіз даних — у фіналі розділу [«asyncio»](../../07_concurrency/06_asyncio.ipynb). [Зміст книги](../../index.md) завжди під рукою, коли треба повернутися до основ.
