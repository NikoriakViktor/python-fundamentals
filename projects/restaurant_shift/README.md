# Дві лінії й п’ять кухонь / Two lines for five kitchens

[Українська вправа](../../docs/practice/07_concurrency/index.md) · [English exercise](../../docs/en/practice/07_concurrency/index.md)

Запусти з кореня репозиторію. Потрібен Python 3.11 або новіший. Усі відповіді змодельовано локально.

Run from the repository root with Python 3.11 or later. All replies are simulated locally.

```bash
python projects/restaurant_shift/shift.py
python -m unittest discover -s projects/restaurant_shift
```

Анна спершу хотіла поставити таймер перед входом у семафор. Уяви одну лінію й два дзвінки. A мовчить до кінця відведеного часу. Скільки часу тоді лишиться B? Зміни місце таймера в копії програми й перевір прогноз тестом `test_line_reused_after_timeout`. Віднови початковий порядок і поясни, чому весь звіт може тривати довше за один тайм-аут.

Anna initially wanted to start the timer before acquiring the semaphore. Imagine a single line and two calls. A stays silent for the entire timeout. How much time would B have left? Move the timer in a copy and check your prediction with `test_line_reused_after_timeout`. Restore the original order and explain why the whole report can take longer than one timeout.

## П’ять столиків / Five tables

```bash
python projects/restaurant_shift/closing.py
```

Другий і четвертий столики мають однакову помилку. Збережи обидва номери, навіть якщо завдання завершаться в іншому порядку. У цій вправі кількість гостей — невід’ємне ціле число, нуль означає, що даних бракує.

Tables two and four have the same error. Keep both table numbers even if the jobs finish out of order. In this exercise guest counts are nonnegative integers and zero means the count is missing.

## Скільки коштують 100 г? / What do 100 grams cost?

```bash
python projects/restaurant_shift/menu_watch.py
python -m unittest discover -s projects/restaurant_shift
```

Анна перевіряє по одній страві на сторінку. Ключ — пара з коду ресторану та коду страви. Кожна сторінка містить два теги `meta`, по одному для `price` (цілі гривні) та `grams` (цілі грами, більше нуля). Дані локальні. Зміни рахують від учорашньої порції до сьогоднішньої. Знак `?` означає, що для порівняння бракує даних. У B є ціна 0, але немає вчорашнього запису.

Anna checks one dish per page, keyed by restaurant and dish ID. Each local page needs two `meta` tags, one for `price` (whole hryvnias) and one for `grams` (positive whole grams). The two changes compare today’s serving with yesterday’s. A `?` means there is too little information to compare. B has a price of zero but no entry for yesterday.

[Вправа](../../docs/practice/07_concurrency/index.md) · [Exercise](../../docs/en/practice/07_concurrency/index.md)
