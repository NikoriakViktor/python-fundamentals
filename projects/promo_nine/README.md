# Акція о дев’ятій / The nine o’clock promotion

[Вправа](../../docs/practice/07_concurrency/index.md) · [Exercise](../../docs/en/practice/07_concurrency/index.md)

З кореня репозиторію / From the repository root (Python 3.11+)

```bash
python projects/promo_nine/promo.py
python -m unittest discover -s projects/promo_nine
```

## Дві черги

У моделі тисяча клієнтів переглядає меню. Одночасно базу можуть запитувати щонайбільше двадцятеро. Потім дев’ятеро оформлюють замовлення і погоджуються отримати SMS. Усі затримки локальні. Програма не надсилає повідомлень.

Анна звільнила три місця за 0,05 с. Чому четвертий клієнт усе одно чекає? Звір час старту першої та четвертої спроб. У вікні `(t − 1, t]` дозволено три старти. Запис рівно секундної давності вже вийшов із вікна. У тесті `test_boundary` пройди олівцем позначки 0, 0,25 і 0,5 с. Скільки місць звільниться на першій секунді?

Зміни `slots` на 2, потім поверни 20 і зміни `period` на 0,5. Перед кожним запуском передбач, що зміниться в журналі. Початок спроби не доводить, що адресат отримав SMS.

## Two queues

In the simulation a thousand customers view the menu. Up to twenty can query the database at once. Afterwards nine place orders and opt in to texts. All delays are local. No messages are sent.

Anna freed three slots after 0.05 seconds. Why is the fourth customer still waiting? Compare the first and fourth start times. Three starts are allowed in the window `(t − 1, t]`. A start exactly one second old has left the window. In `test_boundary`, trace the timestamps 0, 0.25 and 0.5 seconds. How many slots open up at exactly one second?

Change `slots` to 2. Then restore 20 and change `period` to 0.5. Predict which log entries will change each time. A start time alone cannot confirm delivery of a text.
