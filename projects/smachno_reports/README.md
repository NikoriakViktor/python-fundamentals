# «Смачно» · Smachno

[Українська глава](../../docs/05_oop/09_analytics_engine_project.ipynb) · [English chapter](../../docs/en/05_oop/09_analytics_engine_project.ipynb)

## Два повідомлення чи два гості?

Ірина бачить два чеки на 100 грн. Перш ніж запускати код, порівняй пари номерів `7, 7` і `7, 8`. Чому недостатньо знати лише суми?

Відкрий [схему зміни](../../docs/05_oop/patterns/analytics_architecture.md). У [shift.py](shift.py) перевір, що станеться, якщо вдруге надіслати чек №7 з іншою сумою. Придумай перевірку, яка доведе, що попередній знімок не змінився.

Запускай із кореня репозиторію. Вистачить стандартної бібліотеки Python 3.12. Дані однієї зміни існують лише в пам’яті.

## Two messages or two guests?

Iryna sees two receipts for 100 hryvnias. Before running the code, compare the ID pairs `7, 7` and `7, 8`. Why are the amounts alone insufficient?

Open the [shift diagram](../../docs/en/05_oop/patterns/analytics_architecture.md). In [shift.py](shift.py), try resending order 7 with a different amount. Write a check that proves the original snapshot stayed intact.

Run from the repository root with the Python 3.12 standard library. The example keeps one shift in memory.

```bash
python projects/smachno_reports/shift.py
python -m unittest discover -s projects/smachno_reports -v
```

## Повторний друк · Reprinting a receipt

Вечерю оплачено. У принтері закінчився папір. Які дані потрібні, щоб видати копію? Розбери [сцену в книзі](../../docs/05_oop/patterns/solid_principles.md) й запусти тести вище. У [receipts.py](receipts.py) функція `issue_copy` отримує підтверджений продаж та отримувача тексту. Для принтера, що приймає байти, під’єднай `utf8_output`. Подивись, що станеться, якщо пристрій недоступний.

Dinner was paid for, but the printer ran out of paper. What do you need to issue a copy? Read the [scene in the book](../../docs/en/05_oop/patterns/solid_principles.md) and run the tests above. In [receipts.py](receipts.py), `issue_copy` receives a confirmed sale and a text output. Connect `utf8_output` for a printer that accepts bytes. Check what happens when the device is offline.
