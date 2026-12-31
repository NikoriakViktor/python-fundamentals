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
