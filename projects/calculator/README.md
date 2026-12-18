# calculator — три калькулятори

Приклади до розділу книги [«Модулі та стандартна бібліотека»](../../docs/04_program/01_modules_stdlib.ipynb) (`docs/04_program/01_modules_stdlib.ipynb`) і до довідника [`eval()` та безпечні альтернативи](../../docs/reference/python_core/eval_and_safe_alternatives.md).

| Файл | Що всередині |
|---|---|
| `cli_calculator.py` | консольний калькулятор без `eval()`: `tokenize` → `to_rpn` (Shunting-Yard) → `eval_rpn` |
| `tk_calculator.py` | графічний калькулятор на Tkinter з `eval()` і обмеженим набором функцій |
| `streamlit_calculator.py` | Python Math Lab на Streamlit: калькулятор, графіки, похідні й інтеграли (SymPy) |

## Запуск

```bash
cd projects/calculator
python cli_calculator.py                 # інтерактивний режим
python cli_calculator.py --once "2 ** 8" # одне обчислення
python cli_calculator.py --help
python tk_calculator.py
```

```bash
# з кореня репозиторію
python -m pip install streamlit numpy matplotlib sympy
python -m streamlit run projects/calculator/streamlit_calculator.py
```
