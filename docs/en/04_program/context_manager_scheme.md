---
title: "How the Python with statement works when an error happens"
description: "Python first calls __enter__, then runs the body of with, and then always calls __exit__. If an exception happened in the body, __exit__ receives it and…"
---

# How the Python `with` statement works when an error happens

**In short.** Python first calls `__enter__`, then runs the body of `with`, and then always calls `__exit__`. If an exception happened in the body, `__exit__` receives it and decides whether it goes further.

The cashier sees an exception after the file has closed. “Did the failure happen before or after cleanup?” Anna asks. Maksym draws the order of calls.

```mermaid
flowchart TD
    A["Call __enter__"] --> B{"Entry succeeded?"}
    B -->|No| C["Propagate entry error"]
    B -->|Yes| D["Bind result and run body"]
    D --> E{"Exception?"}
    E -->|No| F["Call __exit__ with three None values"]
    E -->|Yes| G["Call __exit__ with exception details"]
    G --> H{"Truthy result?"}
    H -->|Yes| I["Continue after block"]
    H -->|No| J["Propagate exception"]
    F --> I
```

The diagram assumes ordinary fall-through and an exit method that completes successfully. A return, break or continue also triggers cleanup before control transfers. If cleanup raises, its exception propagates.

## Trace a nested block

Anna enters a tray transaction, then opens a file inside it. The second entry fails. Which exit method still runs?

1. The outer manager already saved the tray.
2. Opening the inner file raises FileNotFoundError. The inner manager never finishes entry.
3. The outer manager receives the exception, restores the tray and returns False.
4. The caller can now handle the missing file.

**Change one line.** If the outer manager returns True after restoring the tray, would the caller still receive the error? Explain how a cashier could mistake suppression for success.

[Compare the two implementations](context_manager_pattern.md) · [Run the lesson](07_context_managers.ipynb)
