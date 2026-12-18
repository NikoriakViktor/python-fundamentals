# text_modules — як Python виконує модулі й пакети

Маленький приклад до розділу книги [«Модулі та стандартна бібліотека»](../../docs/04_program/01_modules_stdlib.ipynb) (`docs/04_program/01_modules_stdlib.ipynb`): `main.py` імпортує модуль `test_2.my_1`, і кожен файл друкує свої `__file__` і `__name__` — видно, у якому порядку виконуються `test_2/__init__.py`, `my_1.py` і `main.py`.

```bash
cd projects/text_modules
python main.py
```

Під час імпорту пакета `test_2/__init__.py` також відкриває вікно `turtle` з нескінченною спіраллю (`screen.mainloop()`): код пакета виконується в момент `import`. Закрий вікно, щоб програма продовжилась.
