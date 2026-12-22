# Context manager patterns — ListTransaction and DataLoader

Anna wants to reuse the tray rollback code when importing a file. “What should survive after the block ends?” asks Maksym.

| Decision | ListTransaction | DataLoader |
| --- | --- | --- |
| Who owns the resource? | The caller owns the tray. | The loader opens the file. |
| What does entry return? | The original list. | A readable stream. |
| What happens on success? | The changes stay. | The stream closes. |
| What happens on failure? | Restore the shallow snapshot. | Close the stream. |

## Read the relationships

```mermaid
classDiagram
    class ListTransaction {
        +__enter__()
        +__exit__(kind, error, traceback)
    }
    class DataLoader {
        +__enter__()
        +__exit__(kind, error, traceback)
    }
    ListTransaction --> Tray : borrows
    DataLoader --> Stream : opens and closes
```

## Build the second manager

Run this after the [context manager lesson](07_context_managers.ipynb). Use a fresh manager for each block.

```python
from pathlib import Path
from tempfile import TemporaryDirectory

class DataLoader:
    def __init__(self, path):
        self.path = path

    def __enter__(self):
        self.source = self.path.open(encoding="utf-8")
        return self.source

    def __exit__(self, kind, error, traceback):
        self.source.close()
        return False

with TemporaryDirectory() as folder:
    path = Path(folder) / "orders.txt"
    path.write_text("45\nbad\n", encoding="utf-8")
    try:
        with DataLoader(path) as rows:
            total = sum(int(row) for row in rows)
    except ValueError:
        assert rows.closed
    else:
        raise AssertionError("The damaged payment went unnoticed")
```

For ordinary file reading, using path.open directly already gives you a context manager. A custom class earns its place if it also owns a recurring policy such as configuring an import stream.

**Predict the failure.** Delete the write_text line. Does rows receive a new value? Which manager is responsible for cleanup if open fails? [Follow the execution paths](context_manager_scheme.md).
