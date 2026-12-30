---
title: "SOLID principles in Python: five questions for one change request"
description: "The SOLID principles in Python on one small example: a receipt that must also go to a second provider. Five questions, code and an adapter."
---

# SOLID — review a change request

[Try the interactive till](../../interactive/solid_principles.html) · [The shift ledger](analytics_architecture.md)

## Can I tap Pay again?

Iryna called in the morning. The printer had run out of paper just as Anna paid for dinner. The new roll was in, but the app had no Copy button.

“Just tap it ag—” Anna stopped. “Wait. Let me try that on the practice till first.”

Each call to `pay` in this model records a charge in a list standing in for a bank. How many entries will there be after the second attempt?

```python
charges = []
copies = []

def pay(amount, paper):
    charges.append(amount)
    if not paper:
        raise OSError("Out of paper")
    copies.append(amount)

try:
    pay(180, paper=False)
except OSError:
    pay(180, paper=True)

print(charges, copies)
assert charges == [180, 180] and copies == [180]
```

“One receipt, two charges. I taught the [ledger](analytics_architecture.md) to ignore retries. But it could reject the second entry after the money was taken twice. **I don’t even know which part of this operation I can safely repeat.**”

Cover the lines that must never run again after successful payment. What does the printer need from the first attempt?

<details markdown="1">
<summary>Maksym takes a ticket out of his wallet</summary>

“When I asked you to send the photo of my ticket again, did you open the booking form or your photo gallery?”

</details>

“The gallery. I already had the ticket. Here I have a paid sale. I’ll give the copy function just that record and a way to deliver text. It won’t have access to charging.”

“That’s **separation of responsibilities**. Now pick something to stand in for the printer in a test.”

Anna opened an empty list. Its `append` method will do. For this exercise we recreate the immutable paid sale from the previous project.

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Sale:
    order_id: int
    amount: int

def receipt_text(sale):
    return f"№{sale.order_id} · {sale.amount} UAH"


def issue_copy(sale, send_text):
    send_text(receipt_text(sale))


sale = Sale(7, 180)
printed = []
issue_copy(sale, printed.append)
assert printed == ["№7 · 180 UAH"]
```

## What happens to the receipt number?

Iryna’s new printer takes UTF-8 bytes. Anna substituted `bytearray().extend` for `printed.append`. Both methods take one argument. Is that enough?

```python
device = bytearray()
try:
    issue_copy(sale, device.extend)
except TypeError as error:
    print(error)
```

“I counted the arguments. I never asked what the device would do with `№`. How can I keep the same text for the phone and the printer?”

<details markdown="1">
<summary>Maksym’s hint</summary>

“Try `"№".encode("utf-8")`. Which device needs that conversion?”

</details>

“Only the printer. I’ll turn text into bytes just before writing. Then I’ll read them back to compare the entire receipt.”

“That translator is called an **adapter**.”

Anna picked a sale covered by a voucher. Write your own check that the zero survives.

```python
def utf8_output(write_bytes):
    def send_text(text):
        write_bytes(text.encode("utf-8"))

    return send_text

free = Sale(8, 0)
messages = []
device = bytearray()
issue_copy(free, messages.append)
issue_copy(free, utf8_output(device.extend))
assert device.decode("utf-8") == messages[0] == "№8 · 0 UAH"
```

## Iryna’s five questions

| Iryna asks | Anna checks |
|---|---|
| S · Does new wording affect payment? | Change the format in `receipt_text`. |
| O · Could we add a display? | Connect another text output without editing `issue_copy`. |
| L · Can we swap printers? | Our contract requires accepting the entire text, preserving its meaning and raising an exception on failure. Silently dropping a receipt breaks that promise. |
| I · Must the display know how to feed paper? | The caller only needs one operation that takes text. |
| D · Who chooses the device? | The app connects a device to the operation the copy policy requires. The policy works with any compatible text output. |

Together these principles are called **SOLID**. If the connection drops and the payment outcome is unknown, check its status first. Our copy button works only with a confirmed sale.

Iryna handed Anna the copy. On the back Maksym had written “My turn to invite you.”

“Will you ever pick a place where I don’t have to look after the till?”

“Already did. I’m cooking.”

[Try both outputs in the workbook](../../practice/05_oop/07_patterns.ipynb) or [open the Smachno code and tests](https://github.com/NikoriakViktor/python-fundamentals/tree/main/projects/smachno_reports).

## Compare another design

Here `checkout` simulates notification only. No money changes hands. Try adding a printer to the SMS version.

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
| **L**iskov substitution | does every provider keep the promise? | it accepts the same text, preserves its contents and reports failure |
| **I**nterface segregation | does the caller depend only on what it uses? | on one call, not on a class with ten methods |
| **D**ependency inversion | who chooses the provider? | the rule requires a text output and the caller supplies one |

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
