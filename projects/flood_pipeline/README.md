# Білий квадрат біля мосту / The white square by the bridge

[Лабораторна українською](../../docs/07_concurrency/05_flood_pipeline_lab.ipynb) · [English lab](../../docs/en/07_concurrency/05_flood_pipeline_lab.ipynb)

З кореня репозиторію / From the repository root, Python 3.10+

```bash
python projects/flood_pipeline/pipeline.py
python -m unittest discover -s projects/flood_pipeline
```

## Чотири рядки у звіті

— Можеш іти спати, — сказала Анна. — Чотири тайли замовили, чотири рядки отримали.

Максим позичив її олівець. На серветці під котом з’явилися чотири слова. Школа, хутір, млин, школа.

— Я ж перевірила кількість двічі, — Анна потерла очі. — Обидва рази чотири. Як мені тепер довести, що міст узагалі потрапив у звіт?

— Намалюй чотири порожні клітинки. Над кожною постав назву, яку чекаєш. Куди впишеш другу школу?

— Нікуди. Якщо звірю обидва списки за назвами, побачу й повтор, і пропуск. А якщо файла немає, рядок для мосту все одно потрібен. Інакше зникне ще й площа, яку ми мали перевірити.

— Це перевірка повноти за переліком очікуваних тайлів.

Анна відкрила звіт про вчорашні доставки. Там теж можна було отримати правильну кількість рядків, записавши одне замовлення двічі. Вона занотувала перевірку за номерами. Максим тим часом домалював над котом парасольку.

### Перевір самостійно

Це синтетичні маски. Кожен із чотирьох тайлів має чотири клітинки по 100 м². Межі відомі, тайли не перекриваються. У файлі JSON вода позначена одиницею, суха клітинка нулем, пропуск — `null`. У Python пропуску відповідає `None`.

1. До запуску порахуй площі для кожного рядка. Перевір, чи разом отримуєш 1600 м².
2. У копії `MASKS` додай `"bridge": [0, 0, 0, 0]`. Скільки лишилося невідомої площі біля млина?
3. Передай для мосту чотири `None`. Чому площі збігаються з першим запуском, а статус відрізняється?
4. Виклич `areas(results[:-1] + results[:1])`. Знайди тест, який перевіряє саме цю помилку.

Потоки читають тимчасові локальні файли. Процеси перевіряють мітки й рахують клітинки. Для такої малої вправи їм передаємо короткий текст JSON. Звіти про реальний паводок за цими даними робити не можна.

## Four rows in the report

“You can get some sleep,” Anna said. “Four tiles requested, four rows back.”

Maksym borrowed her pencil. Under the cat on the napkin he wrote four words. School, hamlet, mill, school.

“I checked the count twice.” Anna rubbed her eyes. “Four both times. How can I prove the bridge made it into the report?”

“Draw four empty boxes. Label each with a name you expect. Where will you put the second school?”

“Nowhere. If I compare both lists by name, I’ll find the duplicate and the omission. Even if the file never arrives, I need a bridge row. Otherwise the area we meant to check disappears too.”

“That’s a completeness check against the expected tile list.”

Anna opened yesterday’s delivery report. Entering one order twice could produce the right row count there too. She made a note to check the order IDs. Meanwhile Maksym drew an umbrella over the cat.

### Try it yourself

The four synthetic tiles have known footprints and do not overlap. Each has four cells of 100 m². JSON uses 1 for water, 0 for dry and `null` for missing data. Python reads `null` as `None`.

1. Calculate areas for each row by hand. Do they add up to 1,600 m²?
2. Add `"bridge": [0, 0, 0, 0]` to a copy of `MASKS`. How much area at the mill is still unknown?
3. Give the bridge four `None` values. Why do the areas match the first run while the status changes?
4. Call `areas(results[:-1] + results[:1])`. Find the test that catches this exact mistake.

Threads read temporary local files. Processes validate labels and count cells. The exercise passes a tiny JSON string to each worker. The data cannot support a real flood assessment.
