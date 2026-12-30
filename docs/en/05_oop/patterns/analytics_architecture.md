---
title: "Python application design — Smachno checkout and reports"
description: "Anna separates paid receipts from reporting, handles retries and applies the same design to a ShopHub sales analytics project."
---

# Smachno and ShopHub — from checkout to reporting

## When identical receipts mean different things

Anna could already recover the largest receipt from a list of sales. Then two identical entries for 100 hryvnias appeared on Iryna’s screen.

“I’ll keep the first. The connection dropped and the till sent it again.”

“What if two guests each had coffee and pie?” Iryna set two trays side by side.

Anna took her hand off the mouse.

“If I delete one row, I might lose a sale. If I keep both, I might add a hundred by mistake. **The amount can’t tell me how many orders there were.**”

Which single column would you ask for? Explain what happens to it when the till retries.

<details markdown="1">
<summary>Maksym remembers Friday’s film</summary>

“You sent me a picture of my ticket, then another because the row was cut off. How many seats could I take?”

“One. Both pictures show the same seat. I’ll assign an order ID before sending and keep it on retries. If two IDs have the same amount, I’ll record both.”

“Then repeating the same operation leaves the ledger unchanged. That property is called **idempotence**.”

</details>

## Who gets to change the ledger?

Follow receipt 7 from the till to the report. Checkout records a completed payment. Each report reads the same snapshot of the shift.

```mermaid
flowchart TD
    Sale["Sale(order_id, amount)"] --> Record["Shift.record()"]
    Record --> Snapshot["Shift.snapshot()"]
    Snapshot --> Revenue["revenue()"]
    Snapshot --> Largest["largest()"]
    Snapshot --> Mean["mean_receipt()"]
```

### Anna’s experiment

Apply the rule to mobile orders. Predict what happens if the ID matches but the amount changes. Is it safe to treat that as a retry?

In the [Smachno project](https://github.com/NikoriakViktor/python-fundamentals/tree/main/projects/smachno_reports), put this example in `experiment.py` next to `shift.py`. Alternatively, run it in the [notebook](../09_analytics_engine_project.ipynb) after defining `Shift` and skip the import.

```python
from shift import Sale, Shift, revenue

mobile = Shift()
for order in (Sale(7, 100), Sale(7, 100), Sale(8, 100)):
    print(mobile.record(order))

before = mobile.snapshot()
assert revenue(before) == 200
try:
    mobile.record(Sale(7, 150))
except ValueError as error:
    print(error)
else:
    raise AssertionError("Expected a conflict")
assert mobile.snapshot() == before
```

Anna got `True, False, True`. A second ID with the same amount added a sale. A different amount under the old ID raised an error. Anna handed both versions of the receipt to Iryna to check.

**Try it yourself.** Add `Sale(9, 0)`. Revenue stays the same. What are the mean amounts in the previous snapshot and the new one?

<details markdown="1">
<summary>Anna checks the results</summary>

The old snapshot has two receipts averaging 100 hryvnias. The new one has three averaging 66.67. Dropping zeros would lose the guest whose voucher covered the whole bill.

</details>

**Limits of the example.** IDs are unique within one shift. The in-memory ledger disappears on restart. Multiple tills would need shared persistent storage with a unique order key and atomic writes. Record a refund separately with a reference to the sale.

## What Anna took to ShopHub

The shop owner wanted sales on a screen and in his weekly report. Anna laid two printouts in front of him.

“If another order comes in between these two requests on Monday, what figures do you want to see?”

“The same on both. Otherwise we’ll spend all morning looking for the difference.”

Anna used one export for both reports. In the exercise each CSV row represents a purchase. The file has no order ID, so dropping duplicates by price or customer would be unsafe.

| Request | Where Anna makes the change |
|---|---|
| Select a category in the catalogue | `apply_filters` in ShopHub’s `core/data_loader.py` |
| Change the denominator for returns | The notebook’s `ReturnAnalyzer` |
| Display the same figures differently | Use `engine.kpi_dict()` instead of parsing the text of `full_report()` |
| Add another Smachno metric | A function that reads the result of `snapshot()` |

## Running from the repository root

The first experiment only needs Python.

```bash
python projects/smachno_reports/shift.py
python -m unittest discover -s projects/smachno_reports
```

The separate [ShopHub app](https://github.com/NikoriakViktor/python-fundamentals/tree/main/projects/ecommerce_analytics) includes a catalogue and an analytics lab. `app.py` opens the home page, `pages/1_catalog.py` shows filtered data and `pages/2_analyzer.py` uses classes from `core/analyzer.py`. The first large CSV download needs an internet connection. Both notebooks default to locally generated data.

```bash
cd projects/ecommerce_analytics
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

[Template method for reports](pattern_template_method_analytics.md) · [SOLID](solid_principles.md) · [All patterns](index.md)
