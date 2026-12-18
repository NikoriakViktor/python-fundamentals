# data/

## `titanic.csv`

Пасажири «Титаніка»: 891 рядок, 15 колонок — у тому самому вигляді, що набір `titanic` з бібліотеки seaborn.

| Колонка | Що означає |
|---|---|
| `survived` | 1 — вижив, 0 — ні |
| `pclass`, `class` | клас квитка: число 1–3 і назва (`First`, `Second`, `Third`) |
| `sex`, `age`, `who`, `adult_male` | стать, вік, категорія (`man` / `woman` / `child`), чи дорослий чоловік |
| `sibsp`, `parch`, `alone` | братів/сестер і подружжя на борту, батьків і дітей на борту, чи подорожував сам |
| `fare` | вартість квитка |
| `embarked`, `embark_town` | порт посадки: код (`S`, `C`, `Q`) і назва міста |
| `deck` | палуба (часто порожня) |
| `alive` | `yes` / `no` — те саме, що `survived` |

Де використовується:

- [`docs/05_oop/02_classes_titanic_lab.ipynb`](../docs/05_oop/02_classes_titanic_lab.ipynb) — класи на даних пасажирів;
- [`docs/05_oop/04_inheritance_titanic_lab.ipynb`](../docs/05_oop/04_inheritance_titanic_lab.ipynb) — наслідування на тих самих даних;
- приклади завантаження файлу в [Colab](../docs/01_start/colab.md).

У Colab файл можна завантажити напряму:

```python
!wget -q https://raw.githubusercontent.com/NikoriakViktor/python-fundamentals/main/data/titanic.csv
```
