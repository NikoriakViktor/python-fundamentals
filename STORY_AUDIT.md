# Анна і Максим · Anna and Maksym

[Українська](docs/index.md) · [English](docs/en/index.md)

## Хронологія

Львівська каса → друга кухня в Києві восени 2019 року → карантин і доставка → повернення гостей → кіноклуб → диспетчерська → ранкова акція → чай о сьомій → вакансія → співбесіда → понеділок у фонді → через кілька тижнів розмова про військо → вишкіл → фронт → голосове.

Анна запрошує Максима в кіно, коли рушає автобус. У фіналі він повертає їй її ж запитання про п’ятницю. Між цими сценами вона вчить його танцювати. Квитки й серветка переходять між розділами. Дата в наборі даних для читача не визначає час дії.

## Continuity

The Lviv till → the second kitchen in Kyiv in autumn 2019 → lockdown deliveries → reopening → film club → dispatch → morning promotion → tea at seven → vacancy → interview → Monday at the charity → several weeks later, the conversation about the army → training → front → voice message.

Anna invites Maksym to the cinema as the bus pulls away. The last voice message brings back their exchange about Friday. In between, she teaches him to dance. The tickets and the napkin carry over between chapters. Dates in optional reader datasets are independent of the story clock.

## Сім кроків · Seven steps

У кожному рядку прочитай першу спробу, знайди суперечність і зупинися на тому, чого Анна не знає. Закрий останні дві колонки. Чи досить підказки, щоб сформулювати відкриття своїми словами? Назву має дати співрозмовник після відкриття. Завершує сцену нова задача.

Read across each row up to Anna’s impasse. Cover the last two columns. Can you derive the insight from the hint? The other speaker supplies the term after Anna has discovered the rule. Look for a new application at the end.

| Частина / Part | 1–2. Припущення й збій / Prediction and conflict | 3. Апорія / Impasse | 4. Підказка / Hint | 5–6. Відкриття й назва / Insight and term | 7. Перенесення / Transfer |
|---|---|---|---|---|---|
| [Старт](docs/01_start/index.md) · [Start](docs/en/01_start/index.md) | Суму видно, ціни зникли / Visible total, missing prices | Чек свіжий? / Is the receipt current? | Зміни ціну без запуску / Edit without running | Вивід пережив перезапуск ядра / Output survives a kernel restart | Десерт / Dessert |
| [Основи](docs/02_basics/05_bool_logic_summary.ipynb) · [Basics](docs/en/02_basics/05_bool_logic_summary.ipynb) | «0» спрацьовує в порожній залі / “0” passes in an empty room | Що перевірила умова? / What did the test check? | Два клаптики / Two slips | Непорожній рядок істинний / String truthiness | Вільні столики / Free tables |
| [Функції](docs/03_functions/02b_four_patterns.ipynb) · [Functions](docs/en/03_functions/02b_four_patterns.ipynb) | Видалення локальне, зміна спільна / Removal isolated, edit shared | Що скопійовано? / What was copied? | Номер рецепта / Recipe number | Спільні елементи, поверхнева копія / Shared items, shallow copy | Завтрашнє меню / Tomorrow’s menu |
| [Програма](docs/04_program/01a_command_line.ipynb) · [Programs](docs/en/04_program/01a_command_line.ipynb) | 10 проходить ліміт 9 / 10 passes a limit of 9 | Як десять менше? / How can ten be smaller? | Імена файлів / Filenames | Перший різний символ, лексикографічний порядок / First differing character, lexicographic order | Знижка / Discount |
| [Потоки даних](docs/03_functions/08c_one_pass_memory.ipynb) · [Data streams](docs/en/03_functions/08c_one_pass_memory.ipynb) | 90 чи 105? / 90 or 105? | Як відновити кількість? / Can we recover counts? | Два числа зі зміни / Two numbers per shift | Суми й кількості, зважене середнє / Totals and counts, weighted mean | Час очікування / Waiting time |
| [Надійність](docs/04_program/10a_mypy.ipynb) · [Reliability](docs/en/04_program/10a_mypy.ipynb) | Ціна −40 проходить / −40 passes | Де записане правило? / Where is the rule? | По обидва боки нуля / Either side of zero | Перевірка значення, валідація / Runtime validation | Самовивіз / Pickup |
| [ООП](docs/05_oop/05c_safe_order.ipynb) · [OOP](docs/en/05_oop/05c_safe_order.ipynb) | Одна знижка, два рішення / One discount, two outcomes | Чого бракує в сумі? / What can’t the bill tell us? | Закрий суми / Cover the totals | Стан до дії, передумова / State before action, precondition | Вручення / Handover |
| [Алгоритми](docs/06_algorithms/09_search_hashing_lab.ipynb) · [Algorithms](docs/en/06_algorithms/09_search_hashing_lab.ipynb) | Три дзвінки, знайомий голос / Three calls, familiar voice | Скільки людей? / How many callers? | Риски біля номерів / Tally per ID | Ключі й частоти, частотний словник / Keys and counts, frequency dictionary | Скарги / Complaints |
| [Конкурентність](docs/07_concurrency/01_concurrency_intro.ipynb) · [Concurrency](docs/en/07_concurrency/01_concurrency_intro.ipynb) | П’ятий повільний, відповіді однакові / Last looks slow, equal response times | Коли кухня дізналася? / When did the kitchen know? | Риски на конверті / Lines on envelope | Незалежні очікування перекриваються, конкурентність / Independent waits overlap, concurrency | Перевірка інших запитів / Other requests |
| [Фінал](docs/07_concurrency/06c_promo.ipynb) · [Finale](docs/en/07_concurrency/06_asyncio.ipynb) | +10, продавець ціну не змінював / +10, unchanged shelf price | Де подорожчало? / Which price rose? | Рядок на крамницю / Row per shop | Порівнювали різні групи, склад вибірки / Different groups, sample composition | Маршрут вантажівки / Truck route |

## Межі перевірки · Scope

Запусти `python tools/audit_story.py`. Скрипт читає Markdown і текстові клітинки, звіряє склад папок 01–07 і порядок сюжетних позначок за навігацією. В англійській версії шість уроків входять до двох більших зошитів. Окремий український довідник не входить до попарної перевірки. Таблиця фіксує вибрані діалоги кожної частини. Довідки, схеми й тести не вимагають окремого діалогу.

Run `python tools/audit_story.py` to read Markdown and notebook prose, compare chapter inventories in folders 01–07 and check story markers in navigation order. Six lessons are embedded in two longer English notebooks. The separate Ukrainian reference section is outside the pairing check. The table records selected dialogues from every part. Reference entries, diagrams and tests need no standalone dialogue. The script cannot judge the quality of an impasse.
