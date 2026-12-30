---
title: "Алгоритми та структури даних Python: задачі з розв'язками"
description: "Дев'ять зошитів і 53 задачі: Big O, пошук, хешування, зв'язний список, стек і черга, сортування, дерева, графи, динамічне програмування."
---

# Алгоритми та структури даних Python: задачі з розв'язками

**[Почни із сюжетної розминки](https://nikoriak.dev/python-fundamentals/practice/06_algorithms/08_graphs/)** «Без пересадки швидше». Кур’єр через площу прибув раніше. Максим попросив підписати на ребрах хвилини.

**Коротко.** Дев'ять зошитів і 53 задачі: Big O, пошук, хешування, зв'язний список, стек і черга, сортування, дерева, графи, динамічне програмування. Кожну задачу перевіряє сам зошит.

Диспетчерська «Смачно + Таксі» вже зібрана в пакет `dispatch`, і Анна знає, чому кожна її структура саме така. Тепер черга за руками: ті самі ідеї — без підказок у тексті, з перевіркою, що одразу каже, де помилка.

Короткі зошити до [розділу «Алгоритми та структури даних»](../../06_algorithms/01_big_o.ipynb): у кожному — нагадування, приклад на задачах диспетчера таксі та 5–6 завдань з автоматичною перевіркою й прихованим розв'язком. Відкривай у Colab або локально.

- [Складність алгоритмів: задачі на Big O у Python](01_big_o.ipynb) — лічильник кроків, дослід подвоєння, FizzBuzz, паліндром двома вказівниками, шифр Цезаря, заміна `O(n²)` на `O(n)`. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/06_algorithms/01_big_o.ipynb)
- [Бінарний пошук у Python: задачі з розв'язками](02_search.ipynb) — лінійний пошук, власний `bisect_left`, `bisect` для проміжків, два вказівники, ковзне вікно, автодоповнення. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/06_algorithms/02_search.ipynb)
- [Хешування в Python: Two Sum, анаграми та інші задачі](03_hashing.ipynb) — Two Sum з множиною, словник-індекс, `Counter`, канонічний ключ, групування, «GROUP BY» словником. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/06_algorithms/03_hashing.ipynb)
- [Зв'язний список у Python: задачі з розв'язками](04_linked_list.ipynb) — вузли й обхід, побудова й розворот ланцюжка, клас `LinkedList` з `yield`, черга на двох вказівниках. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/06_algorithms/04_linked_list.ipynb)
- [Стек і черга в Python: задачі з розв'язками](05_stack_queue_deque.ipynb) — клас `Stack`, баланс дужок, undo/redo двома стеками, `deque.rotate`, останні адреси, максимум у ковзному вікні. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/06_algorithms/05_stack_queue_deque.ipynb)
- [Сортування в Python: задачі на алгоритми та `sorted`](06_sorting.ipynb) — вставка, злиття, merge sort, бульбашка з раннім виходом, `sorted` з кількома ключами, `heapq.nsmallest`. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/06_algorithms/06_sorting.ipynb)
- [Бінарні дерева в Python: задачі з розв'язками](07_trees.ipynb) — пошук у BST, висота, in-order, обхід по рівнях, перевірка інваріанта, збалансоване дерево. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/06_algorithms/07_trees.ipynb)
- [Графи в Python: задачі на BFS, DFS і Дейкстру](08_graphs.ipynb) — список суміжності, BFS-порядок, найкоротший шлях за переходами, DFS без рекурсії, компоненти, Дейкстра. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/06_algorithms/08_graphs.ipynb)
- [Динамічне програмування в Python: задачі з розв'язками](09_greedy_dp.ipynb) — мемоізація, сумісність інтервалів, жадібний розклад, `p(i)`, таблиця ДП і відновлення розкладу. [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NikoriakViktor/python-fundamentals/blob/main/docs/practice/06_algorithms/09_greedy_dp.ipynb)

## Після практики

Анна збудувала словник за номером замовлення. Пошук прискорився, але один запис зник.

**Максим.** «Чи можуть два ресторани надіслати замовлення №17? Що саме ми вважаємо унікальним?»

Порівняй список із двох таких записів та словник за номером. Віднови обидва замовлення ключем із ресторану й номера. Поясни витрати на побудову індексу та вигоду для повторних запитів.

**Точка росту.** Пошук триває мілісекунди, звіт досі готується пів хвилини. Де програма проводить цей час?

[Повернутися до вибору ключа](../../06_algorithms/04_hashing_dispatcher.ipynb) · [Карта навчання](../../learning_path.md)

## Далі

Структури даних готові, і програма відповідає швидко. Але щоранку диспетчерська довго *чекає*: опитує ресторани-партнери по черзі й рахує статистику по районах. Як робити кілька справ одночасно — наступна частина: [Конкурентність у Python: чекати чи рахувати, I/O і CPU](../../07_concurrency/01_concurrency_intro.ipynb).
