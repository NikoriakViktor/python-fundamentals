---
title: "SOLID principles in Python: five questions for one change request"
description: "The SOLID principles in Python on one small example: a receipt that must also go to a second provider. Five questions, code and an adapter."
---

# SOLID — review a change request

Iryna asks for two changes in one day: a printed copy of the receipt and a second notification provider. “Before you write anything,” says Maksym, “which decisions must change together?”

**In short.** **SOLID** is five questions to ask about a change. They do not tell you how many classes to write. They show where one change will spread.

## The naive attempt: one function knows everything

```python
def checkout(amount, provider):
    text = f"Paid {amount} UAH"
    if provider == "sms":
        return "SMS: " + text
    elif provider == "printer":
        return "PRINT: " + text
    raise ValueError(provider)

print(checkout(90, "sms"))
```

```text
SMS: Paid 90 UAH
```

A new provider opens this function. A new text opens it too. A test of the text has to choose a provider, although the text does not depend on it.

## Follow the decision

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

        Checkout["checkout()"] --> Text["receipt_text()"]
        Checkout -->|"calls output(text)"| Output["output: any callable"]
        Output --> Printer["printer"]
        Output --> Sms["SMS"]
        Output --> Recorder["list in a test"]
        class Checkout warning
        class Text step
        class Output decision
        class Printer,Sms,Recorder success
```

```python
def receipt_text(amount):
    return f"Paid {amount} UAH"

def checkout(amount, output):
    output(receipt_text(amount))

def sms(text):
    print("SMS:", text)

recorded = []
checkout(90, sms)
checkout(90, recorded.append)
print(recorded)
```

```text
SMS: Paid 90 UAH
['Paid 90 UAH']
```

The test needed no provider at all: `list.append` accepts a text, so it fits.

## Five questions about this code

| Principle | Question | Here |
|---|---|---|
| **S**ingle responsibility | for what reason does it change? | the text and the sending change separately |
| **O**pen–closed | can I add a provider without opening `checkout`? | yes, pass another callable |
| **L**iskov substitution | does every provider keep the promise? | it accepts a text and does not ask for more |
| **I**nterface segregation | does the caller depend only on what it uses? | on one call, not on a class with ten methods |
| **D**ependency inversion | who chooses the provider? | the code outside; the rule does not import it |

🤔 **Predict first.** The new provider accepts only bytes. What happens if you pass it to `checkout` as it is?

```python
def radio(data):
    print("RADIO:", len(data), "bytes,", data.decode())

try:
    checkout(90, radio)
except AttributeError as error:
    print("AttributeError:", error)
```

```text
AttributeError: 'str' object has no attribute 'decode'
```

<details markdown="1">
<summary>Check yourself</summary>

It fails. `radio` breaks the promise “I accept a text”, which is the Liskov question. Do not change `checkout`. Write a small adapter that keeps the promise.

</details>

```python
def radio_text(text):
    radio(text.encode())

checkout(90, radio_text)
```

```text
RADIO: 11 bytes, Paid 90 UAH
```

## When SOLID becomes a problem

- **An interface with one implementation, “for the future”.** Wait for the second one.
- **A class for every sentence of the task.** Here two functions were enough.

## Check your understanding

<details markdown="1">
<summary>Which principle did the first version break when the provider was added?</summary>

Open–closed: a new provider meant editing a function that already worked. Single responsibility too, because the text and the sending shared one place.

</details>

<details markdown="1">
<summary>Does dependency inversion mean “always write an abstract class”?</summary>

No. The rule must not depend on the detail. In Python a callable parameter is often enough for that.

</details>

**Change one requirement.** The printer needs the amount in large letters. Is that a new text or a new output?

[Dependency injection: test an SMS gateway offline](pattern_01_dependency_injection.md) · [SOLID in depth](https://nikoriak.dev/python-architecture-patterns/en/foundations/solid/) · [All patterns](index.md)
