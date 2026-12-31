# Нічний звіт «Смачно» / Smachno night report

[Глава](../../docs/07_concurrency/04_multiprocessing.ipynb) · [Практикум](../../docs/practice/07_concurrency/04_processes.ipynb) · [Chapter](../../docs/en/07_concurrency/04_multiprocessing.ipynb) · [Workbook](../../docs/en/practice/07_concurrency/04_processes.ipynb)

З кореня репозиторію / From the repository root (Python 3.10+)

```bash
python projects/night_report/report.py
python -m unittest discover -s projects/night_report
```

## Кому довелося чекати?

— Половина доставок запізнилася, — Анна показала Максиму два рядки. — На Подолі нуль відсотків, на Оболоні сто.

— Ірина вже збирається телефонувати клієнтам. Поглянь, скільки номерів вона виписала.

Номерів було три. А за зміну — чотири доставки.

— Я б сказала їй подзвонити двом. Кого з трьох я залишила б без вибачення? На папері в мене два однакових рядки. Я загубила те, скільки людей за кожним стоїть.

Максим посунув до неї чотири чеки. На одному було 10 хвилин, на решті по 30. У цьому досліді доставку вважаємо запізнілою, коли вона триває **понад 20 хвилин**.

— Поклади переді мною по одному чеку за кожен дзвінок.

Анна відклала три.

— Три з чотирьох. Отже, 75 %. Поверну від кожного району кількість запізнень і кількість поїздок. Відсоток порахую наприкінці.

— Це зважене середнє районних часток. Вагу задає кількість поїздок.

Анна додала до звіту порожній район. У полі середнього часу лишила прочерк. У районі, де всі приїхали вчасно, записала нуль запізнень.

— А ти довго на мене чекав? — запитала вона.

— Досить довго, щоб знайти нам дорогу додому через парк.

### Дослід

1. Перед запуском передбач три підсумки для `[[10], [30, 30, 30], []]`. Кожне число означає тривалість окремої завершеної доставки у хвилинах.
2. Перегрупуй ті самі поїздки як `[[10, 30], [30, 30]]`. Перевір середнє і частку запізнень. Що станеться з простим середнім районних часток?
3. Порівняй `[[], []]` і `[[0, 20]]`. У першому випадку частка невідома, у другому вона дорівнює нулю.
4. На 200 000 поїздок порівняй пакети по 500 і 50 000 записів. Дані підготовлено до старту таймера. До часу пулу входять запуск, передача даних, обчислення, збирання результатів і завершення. Повтори кілька разів. Не роби висновку про швидкість з одного запуску.

## Who had to wait?

“Half the deliveries were late.” Anna showed Maksym two rows. “Zero percent in Podil, a hundred percent in Obolon.”

“Iryna’s about to call the customers. Look how many numbers she wrote down.”

There were three. They’d made four deliveries all shift.

“I’d have told her to call two people. Which of the three would have missed out on an apology? My two rows look the same. I lost the number of people behind each one.”

Maksym slid four receipts across the table. One said ten minutes, the other three said thirty each. In this exercise a delivery is late if it takes **more than 20 minutes**.

“Hand me one receipt for every call.”

Anna set three aside.

“Three out of four. That’s 75%. I’ll have each district return the late count and the trip count. I’ll calculate the percentage at the end.”

“That’s a weighted mean of the district rates. The trip counts supply the weights.”

Anna added an empty district to the report. She left a dash for its mean time. For a district where everyone arrived on time she recorded zero late trips.

“Did you wait long for me?” she asked.

“Long enough to find us a way home through the park.”

### Experiment

1. Predict the three totals for `[[10], [30, 30, 30], []]`. Each number is the duration of one completed delivery in minutes.
2. Regroup those trips as `[[10, 30], [30, 30]]`. Check the mean and late share. What happens to the simple average of the district rates?
3. Compare `[[], []]` with `[[0, 20]]`. The first share is unknown, the second is zero.
4. Compare batches of 500 and 50,000 records across 200,000 trips. Data preparation happens before timing. Pool times include startup, transfers, computation, collection and shutdown. Repeat the experiment before drawing conclusions about speed.
