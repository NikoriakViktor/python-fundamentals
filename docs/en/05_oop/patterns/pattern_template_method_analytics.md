# Analytics template — a shared filter

Why did two reports disagree on how many payments were made?

## Follow the decision

One report treated zero as missing. Filter once using the payment status and let the summary choose how to combine the accepted amounts.

```mermaid
flowchart TD
Rows --> PaidFilter
PaidFilter --> Summary
Summary --> Count
Summary --> Revenue
```

## Run the example

```python
class DatasetAnalyzer:
    def run(self, rows):
        return self.summarize(n for status, n in rows if status == "paid")

class Count(DatasetAnalyzer):
    def summarize(self, amounts):
        return sum(1 for _ in amounts)

class Revenue(DatasetAnalyzer):
    def summarize(self, amounts):
        return sum(amounts)

rows = [("paid", 0), ("paid", 50), ("void", 20)]
assert (Count().run(rows), Revenue().run(rows)) == (2, 50)
```

## Change one requirement

Pass the same iterator to both reports. Why does the second answer change? Design a single pass that returns both values.

[ShopHub — separate checkout from reporting](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/analytics_architecture/) · [All patterns](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/)
