---
title: "Template method for reports in Python: one filter for all"
description: "A template method in Python for analytics: one shared filter, several summaries, and the trap of passing the same iterator to two reports."
---

# Analytics template — a shared filter

Two reports about the same day disagree: one counts two payments, the other counts one. “Did you filter the rows in the same way?” asks Maksym.

**In short.** A **template method** keeps the shared steps of an algorithm in a base class and leaves one step open. For reports it means that everyone filters the data in one place and only the summary differs.

## The naive attempt: every report filters for itself

```python
rows = [("paid", 0), ("paid", 50), ("void", 20)]

def count(rows):
    return len([n for status, n in rows if status == "paid"])

def revenue_and_count(rows):
    amounts = [n for status, n in rows if status == "paid" and n]
    return sum(amounts), len(amounts)

print(count(rows), revenue_and_count(rows))
```

```text
2 (50, 1)
```

The second report treated zero as “no payment”. But a guest with a full discount did pay: zero. The rule “what counts as a payment” was written twice, and the two versions differ.

## Follow the decision

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

        Rows["rows"] --> Filter["run(): keep paid rows"]
        Filter --> Summary{"summarize()"}
        Summary --> Count["Count"]
        Summary --> Revenue["Revenue"]
        class Rows step
        class Filter warning
        class Summary decision
        class Count,Revenue success
```

```python
class DatasetAnalyzer:
    def run(self, rows):
        amounts = [n for status, n in rows if status == "paid"]
        return self.summarize(amounts)

    def summarize(self, amounts):
        raise NotImplementedError

class Count(DatasetAnalyzer):
    def summarize(self, amounts):
        return len(amounts)

class Revenue(DatasetAnalyzer):
    def summarize(self, amounts):
        return sum(amounts)

print(Count().run(rows), Revenue().run(rows))
```

```text
2 50
```

The question “what is a payment” now has one answer, in `run`. A new report writes only its summary.

🤔 **Predict first.** The rows now come from a generator, as they do when you read a large file. What does the second report show?

```python
stream = (row for row in rows)
print(Count().run(stream), Revenue().run(stream))
```

```text
2 0
```

<details markdown="1">
<summary>Check yourself</summary>

Zero. The first report read the generator to the end, and nothing is left for the second. No error appears, which makes it dangerous. Read the rows into a list first, or calculate everything in one pass.

</details>

## One pass for several summaries

```python
def report(rows, **summaries):
    amounts = [n for status, n in rows if status == "paid"]
    return {name: summary(amounts) for name, summary in summaries.items()}

print(report((row for row in rows), count=len, revenue=sum, largest=max))
```

```text
{'count': 2, 'revenue': 50, 'largest': 50}
```

The filter runs once, and the summaries are ordinary functions. If the reports have no other behaviour, this version is shorter than the classes.

## When to choose which

| Form | Good when |
|---|---|
| template method | each report has several steps of its own: load, summarize, format |
| functions | only one step differs |

## Check your understanding

<details markdown="1">
<summary>What happens if a new report forgets <code>summarize</code>?</summary>

`run` calls the base version and raises `NotImplementedError`. With `abc.abstractmethod` Python would refuse even earlier, when you create the report.

</details>

<details markdown="1">
<summary>Iryna decides that refunds also count. How many reports change?</summary>

None. Only the filter in `run` changes. Check with Iryna that every report needs the new rule.

</details>

**Change one requirement.** Add the average payment. What should it return on a day without payments?

[ShopHub: separate checkout from reporting](analytics_architecture.md) · [Template method: share the order of operations](pattern_01_template_method.md) · [All patterns](index.md)
