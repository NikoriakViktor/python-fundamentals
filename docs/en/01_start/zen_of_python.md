---
title: "The Zen of Python: import this explained with examples"
description: "Read the Zen of Python (import this, PEP 20) with short code examples: explicit names, flat code, visible errors and one obvious way to do it."
---

# The Zen of Python: `import this` explained with examples

**In short.** The Zen of Python is 19 short principles by Tim Peters about what code should be like: explicit is better than implicit, simple is better than complex, errors should never pass silently. The command `import this` shows the original.

[Українська](../../01_start/zen_of_python.md) · **English** · [Getting started](index.md)

At closing time, Iryna asks why a guest paid 145 hryvnias. Anna opens her program.

```python
print(55 + 70 + 20)
```

“The total is right,” she says. Maksym points at the last number. “Was that a tip, a delivery fee or a third item?”

The code works, and nobody can answer. Python has a short text about exactly this.

## Read it in Python: `import this`

Open a Python prompt and enter one line:

```python
import this
```

```text
The Zen of Python, by Tim Peters

Beautiful is better than ugly.
Explicit is better than implicit.
Simple is better than complex.
Complex is better than complicated.
Flat is better than nested.
Sparse is better than dense.
Readability counts.
Special cases aren't special enough to break the rules.
Although practicality beats purity.
Errors should never pass silently.
Unless explicitly silenced.
In the face of ambiguity, refuse the temptation to guess.
There should be one-- and preferably only one --obvious way to do it.
Although that way may not be obvious at first unless you're Dutch.
Now is better than never.
Although never is often better than *right* now.
If the implementation is hard to explain, it's a bad idea.
If the implementation is easy to explain, it may be a good idea.
Namespaces are one honking great idea -- let's do more of those!
```

Nineteen lines, written by Tim Peters in 1999 and recorded in [PEP 20](https://peps.python.org/pep-0020/). They are not rules that Python checks. They are questions you can ask about your own code. You do not need to memorize them: the café program will meet them one by one.

## Explicit is better than implicit

Iryna confirms that the last 20 hryvnias covered delivery. Before looking at Anna’s revision, decide which part a future cashier might misunderstand.

```python
coffee_price = 55
cheesecake_price = 70
delivery_fee = 20
subtotal = coffee_price + cheesecake_price
print(subtotal + delivery_fee)
```

The receipt still totals 145. Now a reader can identify which amount to remove when the guest picks up an order.

That is also what **“Readability counts”** means in practice. To test it, ask someone to change one rule without a verbal explanation from you.

## Flat is better than nested

A free delivery needs three conditions. Both versions give the same answer:

```python
paid, distance, total = True, 2, 340

if paid:
    if distance < 3:
        if total > 300:
            print("free delivery")

if paid and distance < 3 and total > 300:
    print("free delivery")
```

In the first version you have to remember three open questions while you read. In the second there is one. Conditions are explained in [Booleans and conditions](../02_basics/04_bool_and_conditions.ipynb).

## Errors should never pass silently

The till sends prices as text. One of them has a typo: the letter `O` instead of a zero.

```python
def parse_price(text):
    try:
        return int(text)
    except:
        return 0

prices = ["55", "7O", "20"]
print("Total:", sum(parse_price(p) for p in prices))
```

🤔 **Predict first.** What will the guest pay?

<details markdown="1">
<summary>Check yourself</summary>

```text
Total: 75
```

The cheesecake became free, and nobody was told. Without the `try`, the program stops and names the broken value:

```text
ValueError: invalid literal for int() with base 10: '7O'
```

The second result looks worse and is better: someone can fix the price before the guest leaves.

</details>

The next line of the Zen adds **“Unless explicitly silenced”**. You may ignore an error, but one particular error, on purpose, in a place where the reader can see it. [Exceptions](../04_program/03_exceptions.ipynb) shows how.

## Refuse the temptation to guess

Anna considers replacing every missing price with zero. “Would you do the same for a complimentary coffee and a broken price import?” Maksym asks.

A complimentary coffee has a known price of zero. A missing price leaves the total uncertain. Two different facts should not look the same, so Anna flags the receipt for review.

Python itself follows this line. `"5" + 5` could mean 10 or `"55"`. Python does not choose for you, it raises `TypeError`.

## One obvious way to do it

You can walk through a list in several ways. The direct one is usually the one Python programmers expect:

```python
for price in [55, 70, 20]:
    print(price)
```

When everyone writes the same thing in the same way, you can read a stranger’s code sooner. The next line, about being Dutch, is a joke about Guido van Rossum, the Dutch creator of Python.

## If it is hard to explain, it is a bad idea

Explain the calculation to Iryna in one sentence. “Food, minus the discount, plus delivery.” If the code needs a longer story than the rule itself, look for a simpler version.

## Namespaces are one honking great idea

A **namespace** is a separate room for names. `total` in one function does not disturb `total` in another. Modules are namespaces too: you write `math.floor`, and it is clear whose `floor` it is. More in [Namespaces and scope](../03_functions/03_namespaces_legb.ipynb).

## When two lines disagree

“Special cases aren’t special enough to break the rules. *Although* practicality beats purity.” The text contradicts itself on purpose. It does not decide for you. It names both sides, so that you can say which one matters more here.

“Now is better than never. Although never is often better than *right* now.” Start today, but do not ship in a panic: both halves are advice.

![The Python logo and a line from the Zen of Python: Now is better than never](../../assets/img/now-is-better-than-never.webp){ width="1400" height="764" style="height:auto;border-radius:12px" }

## Two surprises

- **The text is encrypted.** The source of the module `this` stores it in ROT13, a cipher that shifts each letter by 13 places. Python decodes it during the import. So a module about readable code is itself unreadable.
- **A second import prints nothing.** Python loads a module once per session. Start a new session to see the text again.

And there is another hidden module: try `import antigravity`.

## Try a change of your own

Add a ten-hryvnia discount on food and drinks. The delivery fee stays the same. State which value the discount applies to, then write the calculation.

<details markdown="1">
<summary>Check yourself</summary>

```python
discount = 10
print(subtotal - discount + delivery_fee)
```

The result is 135. With a fixed discount the order does not matter. With 10 percent it does: `subtotal * 0.9 + delivery_fee` gives 132.5, and `(subtotal + delivery_fee) * 0.9` gives 130.5. Good names make it visible that the second version also discounts the delivery.

</details>

## Check your understanding

<details markdown="1">
<summary>Does Python enforce the Zen?</summary>

No. The program with unnamed numbers runs just as well. The Zen is advice for people who will read the code.

</details>

<details markdown="1">
<summary>Why can a visible error be better than a wrong total?</summary>

An error points to the place and the value. A wrong total looks like a correct one, and is noticed late or never.

</details>

## Next

Choose one editor for the next step. [PyCharm](pycharm.md) and [VS Code](vscode.md) can both use the environment you already created.

**Python documentation:** [PEP 20, The Zen of Python](https://peps.python.org/pep-0020/) · [PEP 8, style guide](https://peps.python.org/pep-0008/)
