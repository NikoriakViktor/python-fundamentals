# Design patterns: from clean architecture to UML 2 and the Gang of Four

> **Who it is for:** readers who have finished the chapters on classes, inheritance, encapsulation, `@property` and dunder methods, iterators and tests.
> **What you will be able to do:** split code into the layers of clean architecture; read and draw UML class, sequence and state diagrams; recognize the 23 classic patterns in other people's code; refactor your own code with patterns, or decide not to use them, because in Python a function is often enough.

Anna can already write classes, but each class comes out "however it comes out". Maksym shows her how experienced developers put classes together: for typical problems they have ready-made shapes with names, called **patterns**. Anna recognizes her own solutions in them (`Order.from_line`, `DeliveryService`, `NightMixin`) and sees how to name and improve the rest. This page is long. It is a reference, and you do not have to read it from start to finish: the reading order is suggested below the contents.

The whole chapter is about one system: the delivery and taxi service **"Smachno + Taxi"**. Restaurants ("Borscht & Co", "Pizza Podil", "Sushi Obolon") prepare orders, and drivers and couriers deliver them. In their free hours the couriers are waiters you know from the café: Taras, Maria and Oleksii. The dispatch office coordinates everything. Each pattern solves one real problem of this system.

Every code example is self-contained: copy it into a file or a cell, run it, and you will get exactly the output shown below it.

## Contents

| # | Section | What is inside |
|---|---|---|
| 0 | [What a pattern is](#0-what-a-pattern-is) | the history from Alexander to Cosmic Python, how each pattern is described |
| 1 | [Clean architecture: layers first](#1-clean-architecture-layers-first-then-patterns) | Martin's 4 circles, the dependency rule, ports and adapters, the same code split into layers |
| 2 | [UML 2 for OOP](#2-uml-2-for-oop-the-language-of-diagrams) | a class, 6 relationships, multiplicity, interfaces; sequences, states, activities; 14 diagrams |
| 3 | [OOP and principles](#3-oop-and-the-principles-behind-the-patterns) | the 4 pillars of OOP, SOLID with code, the Liskov principle, functional interfaces |
| 4 | [Creational patterns](#4-creational-patterns) | simple factory, Factory Method, Abstract Factory, Builder, Prototype, Singleton (5 ways) |
| 5 | [Structural patterns](#5-structural-patterns) | Adapter, Bridge, Composite, Decorator, Facade, Flyweight, Proxy |
| 6 | [Behavioral patterns](#6-behavioral-patterns) | Chain, Command, Interpreter, Iterator, Mediator, Memento, Observer, State, Strategy, Template Method, Visitor |
| 7 | [Architectural patterns in Python](#7-architecture-patterns-what-clean-architecture-looks-like-in-python-code) | DDD, Repository, Unit of Work, Service Layer, CQRS, events and the Message Bus, bootstrap; API and UI |
| 8 | [Refactoring our code](#8-refactoring-patterns-on-the-code-from-earlier-chapters) | "Smachno + Taxi" from the chapters on classes and inheritance, step by step; the Titanic; cars |
| 9 | [How to choose a pattern](#9-how-to-choose-a-pattern) | the table "pain → pattern → Pythonic form" |
| 10 | [Clean code and antipatterns](#10-clean-code-smells-antipatterns-and-when-a-pattern-is-not-needed) | Beck's rules, G14, G23, the Law of Demeter, CQS, antipatterns, F.I.R.S.T. |
| 11 | [Patterns in the stdlib](#11-patterns-in-the-python-standard-library) | where you already use patterns |
| 12 | [Check yourself](#12-check-yourself) | 16 questions with answers, 6 tasks, 5 essay topics |
| 13 | [Glossary](#13-glossary) | |
| 14 | [Sources](#14-sources) | |

How to read: **sections 0–3** are the foundation, so read them in order. **Sections 4–6** are a reference: open the pattern you need. **Sections 7–8** put everything together. It is best to go through section 8 with an editor open and repeat every step.

---

## 0. What a pattern is

The dispatch office of "Smachno + Taxi" calculates the delivery cost in three ways: by distance, at a fixed price for partners, and with a night surcharge. The first developer wrote 40 lines of `if/elif`. The second moved each way into a separate object with the same method, `cost(order)`. The third read the second one's code, said "Ah, this is Strategy", and knew at once how to add a fourth way.

A **pattern** is a name for a solution that keeps coming back: "a problem of this type is solved by code of this shape". It is not a library and not ready-made code. It is a **scheme of roles**: who knows what, who calls whom, and what can be replaced.

The name gives you two things:

1. **A vocabulary.** "This is an Observer" replaces a paragraph of explanation in a code review.
2. **Known consequences.** Together with the shape you get the knowledge of what it gives and what you pay for it.

In 1994 Erich Gamma, Richard Helm, Ralph Johnson and John Vlissides, the "Gang of Four" (**GoF**), described 23 patterns of object-oriented design. They are grouped by purpose:

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    GOF["23 GoF patterns"]
    C["Creational<br>how to create an object"]
    S["Structural<br>how to put objects together"]
    B["Behavioral<br>who does what and how they talk"]
    C1["Factory Method · Abstract Factory<br>Builder · Prototype · Singleton"]
    S1["Adapter · Bridge · Composite · Decorator<br>Facade · Flyweight · Proxy"]
    B1["Chain · Command · Interpreter · Iterator<br>Mediator · Memento · Observer"]
    B2["State · Strategy<br>Template Method · Visitor"]

    GOF --> C
    GOF --> S
    GOF --> B
    C --> C1
    S --> S1
    B --> B1
    B1 --> B2

    class GOF warning
    class C,S,B decision
    class C1,S1,B1,B2 step
```

### A short history of patterns

| Year | Who | What | Why it matters |
|---|---|---|---|
| 1977 | Christopher Alexander | *A Pattern Language*: 253 patterns of the **architecture of buildings and towns** | the word "pattern" itself and the form "context → problem → solution" |
| 1987 | Kent Beck, Ward Cunningham | a talk at OOPSLA: Alexander's patterns applied to interfaces in Smalltalk | the idea came to programming |
| 1987 | Barbara Liskov | the substitution principle (L in SOLID) | the rule of correct inheritance |
| 1994 | Gamma, Helm, Johnson, Vlissides (**GoF**) | *Design Patterns*: 23 OOP patterns in C++ and Smalltalk | a shared vocabulary for the whole industry |
| 1999 | Martin Fowler | *Refactoring*: a catalog of smells and refactorings | how to get to a pattern from working code |
| 2000 | Robert Martin | the paper *Design Principles and Design Patterns* → later the acronym **SOLID** | the principles from which patterns "follow" |
| 2002 | Martin Fowler | *Patterns of Enterprise Application Architecture* | Repository, Unit of Work, Service Layer, Active Record |
| 2003 | Eric Evans | *Domain-Driven Design* | Entity, Value Object, Aggregate, Bounded Context |
| 2005 | Alistair Cockburn | hexagonal architecture (ports and adapters) | a business core that does not depend on infrastructure |
| 2008 | Robert Martin | *Clean Code* | smells G1–G36, F.I.R.S.T. |
| 2012–2017 | Robert Martin | the article and the book *Clean Architecture* | the 4 circles and the dependency rule |
| 2020 | Harry Percival, Bob Gregory | *Architecture Patterns with Python* ("Cosmic Python") | all of the above, in Python with pytest |

You can see a trend: patterns moved up **from the level of classes to the level of systems**. This chapter goes in the opposite direction: first the big frame (clean architecture), then the language of diagrams (UML), then the bricks (GoF), and finally how to put it all together on code you have already written.

### How each pattern is described in this chapter

The chapter [Classes and instances](https://nikoriak.dev/python-fundamentals/en/05_oop/01_classes/) taught you to **design** a class first and write it afterwards, using a class card (what it is / what it knows / what it can do / what its rules are / what it does not do). A pattern gets the same kind of card:

| Card field | Question |
|---|---|
| **Intent** | What problem it solves, in one sentence |
| **The problem in "Smachno + Taxi"** | Where exactly it came up in our system |
| **Participants** | Which roles (classes or functions) there are, and what each one knows and can do |
| **When to use it** | Signs in the code that the pattern will pay off |
| **When not to use it** | When it will only add one more layer to read |
| **The Pythonic way** | How to do the same with Python's own tools, often without classes |

After that come a **UML class diagram** (the structure), an **interaction diagram** (how the roles talk at run time), the **code** and the **output**.

> [!NOTE]
> **Python is not Java**
>
> Most GoF patterns were described for languages where you cannot pass a function as a value or create a class "on the fly". In Python, functions are first-class objects ([Functions as first-class objects](https://nikoriak.dev/python-fundamentals/en/03_functions/04_function_objects/)), and there are duck typing, generators, decorators and modules. That is why some patterns shrink to a few lines in Python or are built into the language. For each pattern, the part "The Pythonic way" shows this shorter form. You still need to know the classic form: you will meet it in Django, in FastAPI, in libraries and at job interviews.

---

## 1. Clean architecture: layers first, then patterns

GoF patterns answer the question "how do I arrange a few classes?". But there is a bigger question to answer first: **where in the program does each class live, and what is it allowed to depend on?** Without this answer even a perfect Strategy ends up in an HTTP request handler next to SQL, and you can neither test it nor move it.

In the book *Clean Architecture* (2017), Robert Martin ("Uncle Bob") brought together the ideas of hexagonal architecture (Alistair Cockburn, "ports and adapters"), "onion" architecture (Jeffrey Palermo) and DDD in one scheme: **clean architecture**.

### 1.1. The problem: everything in one function

This is what the first version of placing an order in "Smachno + Taxi" often looks like:

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE orders (customer TEXT, total INT, status TEXT)")


def handle_post_order(request_json):           # the "controller" does everything
    items = request_json["items"]
    total = sum(item["price"] * item["qty"] for item in items)
    if total < 100:                            # a business rule
        return {"status": 400, "error": "the minimum order is 100 UAH"}
    if request_json.get("night"):
        total = round(total * 1.2)             # one more business rule
    db.execute("INSERT INTO orders VALUES (?, ?, 'new')",
               (request_json["customer"], total))          # the database
    print(f"SMS {request_json['customer']}: accepted, {total} UAH")  # the notification
    return {"status": 201, "total": total}


print(handle_post_order({"customer": "Olena", "items": [{"price": 120, "qty": 1}]}))
```

```text
SMS Olena: accepted, 120 UAH
{'status': 201, 'total': 120}
```

It works. But:

- to check the rule "at least 100 UAH", a test has to create a database and catch an SMS;
- a Telegram bot that also places orders will copy these rules, and in a month the two copies will differ;
- moving from SQLite to PostgreSQL will touch the function that holds the rules about money.

There is one cause: **the business rules are mixed with the details**, that is, the web, the database and SMS.

### 1.2. Four circles

Clean architecture splits the code into concentric layers. The closer to the center, the more stable and valuable the code is, and the less it knows about the outside world.

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph FW ["4 · Frameworks and drivers: FastAPI, Django, SQLite, Telegram API"]
        subgraph IA ["3 · Interface adapters: controllers, repositories, presenters"]
            subgraph UC ["2 · Use cases: PlaceOrder, CancelOrder"]
                EN["1 · Entities<br>Order, Money, rules"]
            end
        end
    end

    class EN success
```

| Circle | What lives there | In "Smachno + Taxi" | It changes when… |
|---|---|---|---|
| **1. Entities** | business objects and rules that would exist even without the program | `Order`, `Money`, the rule "at least 100 UAH", "the night surcharge is 20%" | the business itself changes |
| **2. Use Cases** | what the application *does*: the sequence of steps in one user action | `PlaceOrder`: check → save → notify | the product gets a new feature |
| **3. Interface Adapters** | translators between the format of the use cases and the format of the outside world | the HTTP controller, `SqliteOrderRepository`, `SmsNotifier`, the JSON presenter | the API, the database schema or the response format changes |
| **4. Frameworks & Drivers** | other people's code that we only configure | FastAPI, Django ORM, `sqlite3`, the Telegram library | a library is updated or we change the provider |

### 1.3. The dependency rule

Everything rests on one rule:

> **Dependencies in the code point only inward.** An inner circle knows nothing about an outer one: it does not import its modules and does not mention its classes, functions or data formats.

```mermaid
flowchart LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    F["Frameworks<br>FastAPI, sqlite3"] --> A["Adapters<br>controller, repository"]
    A --> U["Use cases<br>PlaceOrder"]
    U --> E["Entities<br>Order"]
    E -. "❌ forbidden" .-> A

    class F step
    class A decision
    class U warning
    class E success
```

`domain/order.py` does not do `import sqlite3` and does not do `from fastapi import ...`. You can check this literally, by searching for imports (large projects automate it with a tool called `import-linter`).

### 1.4. How a use case calls the database if it cannot import it

The use case `PlaceOrder` has to save the order. The database is in the outer circle. How do you call something outside without depending on it?

The answer is **dependency inversion** (the letter D in SOLID). The inner circle **itself declares the interface** it needs: a **port**. The outer circle **implements** it: an **adapter**. The call goes outward, but the dependency in the code points inward.

```mermaid
classDiagram
    direction LR
    class PlaceOrder {
        -OrderRepository repo
        -Notifier notifier
        +execute(customer, items, night) int
    }
    class OrderRepository {
        <<interface>>
        +add(order)
    }
    class Notifier {
        <<interface>>
        +send(customer, text)
    }
    class SqliteOrderRepository {
        +add(order)
    }
    class SmsNotifier {
        +send(customer, text)
    }
    PlaceOrder --> OrderRepository : port
    PlaceOrder --> Notifier : port
    OrderRepository <|.. SqliteOrderRepository : adapter
    Notifier <|.. SmsNotifier : adapter
```

`PlaceOrder` and both interfaces are in the inner circle. `SqliteOrderRepository` and `SmsNotifier` are in the outer one, and their realization arrows point **inward**.

At run time a request crosses the boundaries like this:

```mermaid
sequenceDiagram
    actor K as Customer
    participant C as Controller<br>adapter
    participant U as PlaceOrder<br>use case
    participant O as Order<br>entity
    participant R as SqliteOrderRepository<br>adapter
    participant N as SmsNotifier<br>adapter
    K->>C: POST /orders JSON
    C->>U: execute("Olena", items, night=True)
    U->>O: Order(...)
    O-->>U: the order, rules checked
    U->>R: add(order) through the port
    U->>N: send("Olena", ...) through the port
    U-->>C: 432
    C-->>K: 201 {"total": 432}
```

### 1.5. The same code, split into layers

Below is the same scenario, split into circles. In a project these would be separate packages (see 1.6). Here it is one file, so that you can run it.

```python
# ───────── 1. Entities: domain/ ─────────────────────────────────────
from dataclasses import dataclass
from typing import Protocol


class DomainError(Exception):
    pass


@dataclass(frozen=True)
class Item:
    dish: str
    price: int
    qty: int = 1


@dataclass
class Order:
    customer: str
    items: tuple
    night: bool = False
    status: str = "new"

    MIN_TOTAL = 100

    def __post_init__(self):
        if self.subtotal() < self.MIN_TOTAL:
            raise DomainError(f"the minimum order is {self.MIN_TOTAL} UAH")

    def subtotal(self):
        return sum(item.price * item.qty for item in self.items)

    def total(self):
        return round(self.subtotal() * 1.2) if self.night else self.subtotal()


# ───────── 2. Use cases: application/ (+ the ports they need) ───────
class OrderRepository(Protocol):
    def add(self, order: Order) -> None: ...


class Notifier(Protocol):
    def send(self, customer: str, text: str) -> None: ...


class PlaceOrder:
    def __init__(self, repo: OrderRepository, notifier: Notifier):
        self.repo, self.notifier = repo, notifier

    def execute(self, customer, items, night=False):
        order = Order(customer, tuple(Item(**i) for i in items), night)
        self.repo.add(order)
        self.notifier.send(customer, f"accepted, {order.total()} UAH")
        return order.total()


# ───────── 3. Adapters: adapters/ ───────────────────────────────────
import sqlite3


class SqliteOrderRepository:
    def __init__(self, connection):
        self.db = connection
        self.db.execute("CREATE TABLE IF NOT EXISTS orders (customer, total, status)")

    def add(self, order):
        self.db.execute("INSERT INTO orders VALUES (?, ?, ?)",
                        (order.customer, order.total(), order.status))


class SmsNotifier:
    def send(self, customer, text):
        print(f"SMS {customer}: {text}")


def post_order_controller(request_json, use_case):   # HTTP → use case → HTTP
    try:
        total = use_case.execute(request_json["customer"], request_json["items"],
                                 request_json.get("night", False))
        return {"status": 201, "total": total}
    except DomainError as error:
        return {"status": 400, "error": str(error)}


# ───────── 4. Assembly (composition root): main.py ─────────────────
use_case = PlaceOrder(SqliteOrderRepository(sqlite3.connect(":memory:")), SmsNotifier())
print(post_order_controller({"customer": "Olena", "night": True,
                             "items": [{"dish": "borscht", "price": 120, "qty": 3}]}, use_case))
print(post_order_controller({"customer": "Taras",
                             "items": [{"dish": "uzvar", "price": 35}]}, use_case))
```

```text
SMS Olena: accepted, 432 UAH
{'status': 201, 'total': 432}
{'status': 400, 'error': 'the minimum order is 100 UAH'}
```

Now you can check the business rules **without a database, without HTTP and without SMS**: put simple fakes into the ports ([Testing with pytest](https://nikoriak.dev/python-fundamentals/en/04_program/09_pytest/)):

```python
from dataclasses import dataclass


class DomainError(Exception):
    pass


@dataclass
class Order:
    customer: str
    subtotal: int
    night: bool = False

    def __post_init__(self):
        if self.subtotal < 100:
            raise DomainError("the minimum order is 100 UAH")

    def total(self):
        return round(self.subtotal * 1.2) if self.night else self.subtotal


class PlaceOrder:
    def __init__(self, repo, notifier):
        self.repo, self.notifier = repo, notifier

    def execute(self, customer, subtotal, night=False):
        order = Order(customer, subtotal, night)
        self.repo.add(order)
        self.notifier.send(customer, f"accepted, {order.total()} UAH")
        return order.total()


class FakeRepo:                         # an adapter for tests: a list in memory
    def __init__(self):
        self.saved = []

    def add(self, order):
        self.saved.append(order)


class FakeNotifier:
    def __init__(self):
        self.sent = []

    def send(self, customer, text):
        self.sent.append((customer, text))


def test_night_surcharge():
    repo, notifier = FakeRepo(), FakeNotifier()
    assert PlaceOrder(repo, notifier).execute("Olena", 360, night=True) == 432
    assert len(repo.saved) == 1
    assert notifier.sent == [("Olena", "accepted, 432 UAH")]


def test_minimum_rejected_and_nothing_saved():
    repo = FakeRepo()
    try:
        PlaceOrder(repo, FakeNotifier()).execute("Taras", 35)
    except DomainError:
        pass
    assert repo.saved == []


test_night_surcharge()
test_minimum_rejected_and_nothing_saved()
print("the use case tests passed, with no database and no network")
```

```text
the use case tests passed, with no database and no network
```

### 1.6. Layers as packages (the UML package diagram)

In a real project the circles are packages. The arrows on a package diagram are the allowed `import`s:

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    M["main.py<br>puts everything together"]
    API["adapters/api.py<br>FastAPI routes"]
    DB["adapters/sqlite_repo.py"]
    SMS["adapters/sms.py"]
    APP["application/<br>place_order.py, ports.py"]
    DOM["domain/<br>order.py, money.py"]
    M --> API
    M --> DB
    M --> SMS
    API --> APP
    DB --> APP
    SMS --> APP
    DB --> DOM
    APP --> DOM

    class M step
    class API,DB,SMS decision
    class APP warning
    class DOM success
```

```text
smachno_taxi/
├── domain/              # 1 · entities: pure Python, no framework imports
│   ├── order.py
│   └── money.py
├── application/         # 2 · use cases + ports (Protocol / ABC)
│   ├── ports.py
│   └── place_order.py
├── adapters/            # 3 · port implementations and inbound adapters
│   ├── api.py           #     FastAPI routes → a use case call
│   ├── sqlite_repo.py
│   └── sms.py
└── main.py              # 4 · composition root: creates adapters and passes them to use cases
```

The only place that knows **everything** is `main.py` (the **composition root**). This is where concrete adapters are plugged into the ports. In FastAPI this role is often played by `Depends(...)`, and in Django by `settings.py` and `apps.py`.

### 1.7. The boundary between layers: what crosses it

**Plain data** crosses the boundary, not framework objects. The use case receives `customer: str` and a list of dictionaries, not a `fastapi.Request`. It returns a number or a `dataclass`, not a `JSONResponse`. Otherwise the inner circle starts to depend on the outer one through "foreign" types: the dependency rule is broken even though there is no `import`.

| What we pass across the boundary | What we do not pass |
|---|---|
| `str`, `int`, a `dataclass`, a DTO, a dictionary | `Request`, `HttpResponse`, a Django ORM model, a database cursor |
| the domain error `DomainError` | `HTTPException(status_code=400)` |
| an interface (a port) | a concrete adapter class |

### 1.8. Where GoF patterns live in the layers

Clean architecture is the frame, and patterns are the details inside each circle. So later in the chapter, for each pattern, we will mention the layer where it usually appears.

| Layer | Typical patterns | What they do there |
|---|---|---|
| **Entities** | State, Strategy, Composite, Value Object, Specification | business behavior and rules without I/O |
| **Use cases** | Command, Template Method, Observer (domain events), Unit of Work, ports | orchestrate the steps of one action |
| **Adapters** | Adapter, Repository, Facade, Proxy (cache), Decorator (retries, logging), Presenter | translate to and from the outside world |
| **Assembly** | Factory, Abstract Factory, Builder, Singleton (one configuration) | create and connect objects |

### 1.9. When clean architecture is too much

Four circles have a price: more files, more interfaces and more "translation" of data between layers. For a 200-line script, a weekend prototype or a simple CRUD admin in Django they do not pay off. Martin himself advises you to start simple and **draw boundaries when a change appears that you need protection from**: a second database, a second channel (a bot and a website), complex rules that have to be tested separately.

The minimal version, which almost always pays off: **move the business rules out of the handlers into ordinary functions or classes that import no framework**. That is already half of clean architecture.

> **More detail:** the layers Layers → Service Layer → Repository → Unit of Work are explained in section 7 of this page.

## 2. UML 2 for OOP: the language of diagrams

**UML** (Unified Modeling Language) is a standard language of diagrams for software systems. The version **UML 2** (2005, the current one is 2.5.1) defines 14 types of diagrams. In everyday work a developer uses four or five of them, and all of those are in this chapter.

We draw UML in **Mermaid**, a text format that GitHub and MkDocs show as a diagram. The diagram lives next to the code and changes together with it.

### 2.1. A class on a diagram

Let's start with the card of the class `Order` from the chapter [Classes and instances](https://nikoriak.dev/python-fundamentals/en/05_oop/01_classes/) and see how it turns into a UML rectangle:

```python
class Order:
    service_fee = 20                       # class attribute (shared)

    def __init__(self, customer, dishes):
        self.customer = customer           # public attribute
        self._dishes = list(dishes)        # "internal" attribute
        self.__paid = False                # "private" (name mangling)

    def total(self):                       # public method
        return sum(price for _, price in self._dishes) + Order.service_fee

    @classmethod
    def from_names(cls, customer, *names):  # factory class method
        prices = {"borscht": 120, "varenyky": 95, "uzvar": 35}
        return cls(customer, [(n, prices[n]) for n in names])


order = Order.from_names("Olena", "borscht", "uzvar")
print(order.customer, order.total())
```

```text
Olena 175
```

```mermaid
classDiagram
    class Order {
        +int service_fee$
        +str customer
        #list _dishes
        -bool __paid
        +total() int
        +from_names(customer, names)$ Order
    }
```

The rectangle has three parts: the **class name**, the **attributes** and the **operations**. In front of each member stands its **visibility**:

| UML symbol | Visibility | In Python |
|---|---|---|
| `+` | public | `customer` |
| `#` | protected: for subclasses | `_dishes` (an agreement: "do not touch from outside") |
| `-` | private: only this class | `__paid` (name mangling → `_Order__paid`, see the chapter [on encapsulation](https://nikoriak.dev/python-fundamentals/en/05_oop/05_encapsulation/)) |
| `~` | package: inside the package | Python does not have it; in practice, a module with `_` |

Other notation:

- **underline** (in Mermaid, `$` after the member): a static member, that is, a class attribute or a `@classmethod`/`@staticmethod`;
- **italics** (in Mermaid, `*` after the method): an abstract method (`@abstractmethod`);
- `«interface»`, `«abstract»` above the name: a **stereotype**, the role of the class;
- `: int` after an operation: the return type; in Python this is the annotation `-> int`.

### 2.2. Six relationships between classes

The most important things on a class diagram are the **lines**. Each line is one sentence about the code. There are six kinds, from the weakest to the strongest:

```mermaid
classDiagram
    direction LR
    class Courier
    class Bike
    class Order
    class Dish
    class Restaurant
    class Menu
    class Kitchen
    class Driver
    class Payment
    class Mono
    class Tariff

    Courier ..> Tariff : dependency
    Driver --> Order : association
    Restaurant o-- Courier : aggregation
    Menu *-- Dish : composition
    Bike <|-- Courier : inheritance
    Payment <|.. Mono : realization
```

| Relationship | UML arrow | Mermaid | Sentence | What it looks like in Python |
|---|---|---|---|---|
| **Dependency** | dashed line, open arrow | `A ..> B` | A *uses* B for a moment | B is a method parameter or a local variable |
| **Association** | solid line, arrow | `A --> B` | A *knows about* B for a long time | B is stored in an attribute: `self.order = order` |
| **Aggregation** | empty diamond next to the whole | `A o-- B` | A *has* B, but B can live without A | a list of objects created outside |
| **Composition** | filled diamond next to the whole | `A *-- B` | A *consists of* B; B does not exist without A | A itself creates B in `__init__` |
| **Inheritance** (generalization) | solid line, empty triangle | `A <\|-- B` | B *is* an A | `class B(A)` |
| **Realization** | dashed line, empty triangle | `A <\|.. B` | B *fulfills the contract* of A | `class B(A)` for an ABC, or matching a `Protocol` |

> [!WARNING]
> **In Mermaid the arrow symbol stands next to the "main" class**
>
> `Bike <|-- Courier` reads "Courier inherits from Bike": the triangle is next to the parent. In `Menu *-- Dish` the diamond is next to the whole, that is, next to the menu.

Here are the same six relationships in code, so that you can "read" each line in Python:

```python
from abc import ABC, abstractmethod


class Tariff:                                  # for the dependency
    per_km = 12


class Payment(ABC):                            # the "interface" for the realization
    @abstractmethod
    def pay(self, amount): ...


class Mono(Payment):                           # Payment <|.. Mono: realization
    def pay(self, amount):
        return f"mono: charged {amount} UAH"


class Bike:                                    # Bike <|-- Courier: inheritance
    wheels = 2


class Courier(Bike):
    def __init__(self, name):
        self.name = name

    def price(self, km, tariff):               # Courier ..> Tariff: only a parameter
        return km * tariff.per_km


class Dish:
    def __init__(self, title):
        self.title = title


class Menu:                                    # Menu *-- Dish: composition
    def __init__(self, *titles):
        self.dishes = [Dish(t) for t in titles]  # the menu ITSELF creates the dishes


class Restaurant:                              # Restaurant o-- Courier: aggregation
    def __init__(self, couriers):
        self.couriers = couriers               # the couriers were passed in from outside


class Order:
    pass


class Driver:                                  # Driver --> Order: association
    def __init__(self):
        self.current_order = None              # knows about the order for a long time

    def take(self, order):
        self.current_order = order


taras = Courier("Taras")
cafe = Restaurant([taras])
del cafe                                       # the restaurant is gone, the courier is alive
print(taras.name, taras.wheels, taras.price(5, Tariff()))

menu = Menu("borscht", "varenyky")
print([d.title for d in menu.dishes])          # the dishes live inside the menu
print(Mono().pay(175))
```

```text
Taras 2 60
['borscht', 'varenyky']
mono: charged 175 UAH
```

**Multiplicity** is written near the ends of a line: how many objects there are on each side.

| Notation | Meaning |
|---|---|
| `1` | exactly one |
| `0..1` | zero or one (in Python, `None` or an object) |
| `*` or `0..*` | any number (a list, which may be empty) |
| `1..*` | at least one |

```mermaid
classDiagram
    direction LR
    class Order {
        +str customer
        +total() int
    }
    class OrderItem {
        +str dish
        +int price
        +int qty
    }
    class Driver {
        +str name
    }
    Order "1" *-- "1..*" OrderItem : contains
    Driver "0..1" --> "0..1" Order : is delivering now
```

Read it like this: an order has one or more items, and each item belongs to exactly one order; a driver delivers at most one order, and an order may not have a driver yet.

### 2.3. Interfaces and abstract classes

In Python you can set a contract in two ways, and UML draws both in the same manner, with a stereotype:

```python
from abc import ABC, abstractmethod
from typing import Protocol


class Notifier(ABC):                     # an explicit contract: inherit and implement
    @abstractmethod
    def send(self, text): ...


class Payable(Protocol):                 # a structural contract: just have the method
    def pay(self, amount) -> str: ...


class Telegram(Notifier):
    def send(self, text):
        return f"telegram: {text}"


class Cash:                              # inherits from nothing
    def pay(self, amount):
        return f"cash: {amount} UAH"


def checkout(method: Payable, amount):  # accepts anything that has a pay method
    return method.pay(amount)


print(Telegram().send("Your order is ready"))
print(checkout(Cash(), 175))
try:
    Notifier()
except TypeError as error:
    print("TypeError:", error)
```

```text
telegram: Your order is ready
cash: 175 UAH
TypeError: Can't instantiate abstract class Notifier without an implementation for abstract method 'send'
```

```mermaid
classDiagram
    direction LR
    class Notifier {
        <<abstract>>
        +send(text)*
    }
    class Telegram {
        +send(text)
    }
    class Payable {
        <<interface>>
        +pay(amount) str
    }
    class Cash {
        +pay(amount) str
    }
    Notifier <|-- Telegram
    Payable <|.. Cash
```

- **ABC** (`abc.ABC`) is a nominal contract: a class must explicitly inherit from it and implement every `@abstractmethod`, otherwise you cannot create an object. On the diagram: `«abstract»` and inheritance.
- **`Protocol`** (`typing`) is a structural contract, "duck typing with a check": any class with the right methods fits, and it does not have to inherit. The check is done by mypy or the IDE, not by Python at run time. On the diagram: `«interface»` and realization (a dashed line).

In the pattern diagrams below, "interface" means either of these two ways.

### 2.4. The sequence diagram: who calls whom

A class diagram shows the **structure**: what exists. A **sequence diagram** shows **behavior over time**: who calls whom during one operation. Time runs from top to bottom.

```mermaid
sequenceDiagram
    actor C as Customer
    participant A as Application
    participant P as Payment
    participant D as Dispatcher
    C->>A: place an order
    activate A
    A->>P: pay(175)
    activate P
    P-->>A: "charged 175 UAH"
    deactivate P
    A-)D: new order (asynchronous)
    A-->>C: order number
    deactivate A
    Note over D: looks for a free driver
```

| Element | Notation | Meaning |
|---|---|---|
| **Lifeline** | a rectangle + a vertical dashed line | an object or a participant |
| **Actor** | a stick figure | a person or an external system |
| **Synchronous message** | a solid arrow `->>` | a method call: we wait for the answer |
| **Reply** | a dashed arrow `-->>` | `return` |
| **Asynchronous message** | an arrow `-)` | sent, and we do not wait (a queue, an event, `create_task`) |
| **Activation** | a narrow rectangle on the lifeline | the method is running now |
| **Fragments** | `alt` / `opt` / `loop` / `par` frames | `if/else`, `if`, a loop, in parallel |

### 2.5. The state diagram: the life of one object

An order goes through states: new → preparing → on the way → delivered, and it can be cancelled from the first two. A **state machine diagram** shows which transitions are allowed and what triggers them. You will need it for the State pattern.

```mermaid
stateDiagram-v2
    [*] --> New
    New --> Preparing : the restaurant accepted it
    New --> Cancelled : the customer cancelled
    Preparing --> OnTheWay : the driver picked it up
    Preparing --> Cancelled : the restaurant refused
    OnTheWay --> Delivered : the customer received it
    Delivered --> [*]
    Cancelled --> [*]
```

`[*]` is the start and the end. An arrow with a label is a **transition** with the **event** that triggers it. If something is not on the diagram (for example, `Delivered → Preparing`), the code must not allow it either.

### 2.6. The activity diagram: the algorithm of a process

An **activity diagram** is a flowchart of a process with branches. Mermaid draws it as a `flowchart`. You have seen diagrams like this in every chapter of the book.

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    S["new order"] --> Q1{"are the dishes<br>available?"}
    Q1 -- no --> X["cancel<br>tell the customer"]
    Q1 -- yes --> Q2{"did the payment<br>go through?"}
    Q2 -- no --> X
    Q2 -- yes --> K["send to the kitchen"]
    K --> D["find a driver"]
    D --> OK["the order is in progress"]

    class S,K,D step
    class Q1,Q2 decision
    class X error
    class OK success
```

### 2.7. All 14 UML 2 diagrams

| Group | Diagram | What it shows | Mermaid | In this chapter |
|---|---|---|---|---|
| Structural | **Class** | classes, attributes, relationships | `classDiagram` | yes, in every pattern |
| Structural | **Object** | specific objects at one moment in time | with `classDiagram` or `flowchart` | Composite, Flyweight |
| Structural | Component | the modules of a system and their interfaces | with `flowchart` | section 7 |
| Structural | Package | classes grouped into packages | with `flowchart` and `subgraph` | section 7 |
| Structural | Deployment | servers, containers, nodes | with `flowchart` | — |
| Structural | Composite structure | the internal structure of a class | — | — |
| Structural | Profile | extensions of UML itself | — | — |
| Behavioral | **Sequence** | calls between objects over time | `sequenceDiagram` | yes, most behavioral patterns |
| Behavioral | **State machine** | the states of an object and the transitions | `stateDiagram-v2` | State, Memento |
| Behavioral | **Activity** | the algorithm of a process | `flowchart` | Chain, Template Method, section 9 |
| Behavioral | Use case | who does what with the system | with `flowchart` | section 7 |
| Behavioral | Communication | the same calls as in a sequence diagram, but as a graph | with `flowchart` | Mediator |
| Behavioral | Interaction overview | sequence fragments connected by an activity | — | — |
| Behavioral | Timing | state changes on a time scale | — | — |

The main rule of UML in practice: **draw exactly as much as you need to explain the decision**. A diagram that repeats every field of the code is out of date in a week. A diagram with five classes and three lines explains the architecture for years.

---

## 3. OOP and the principles behind the patterns

Patterns are not a set of separate tricks. Almost every one of them applies several principles. If you know the principles, you can "derive" a pattern yourself.

### 3.1. The four pillars of OOP

All patterns are built from four basic ideas of OOP (the chapters on classes, inheritance, encapsulation and `@property`). Here is each of them with one example from "Smachno + Taxi".

| Pillar | The idea | In "Smachno + Taxi" | Chapter |
|---|---|---|---|
| **Abstraction** | a model keeps only what matters *in this context* | for the dispatch office a car is its capacity and its district; for a repair shop the same car is its mileage and the date of the last service | [Classes](https://nikoriak.dev/python-fundamentals/en/05_oop/01_classes/) |
| **Encapsulation** | an object controls its own state and **never becomes invalid**; from outside you see only the public interface | `Money` cannot be negative; you can change the amount only through methods | [Encapsulation](https://nikoriak.dev/python-fundamentals/en/05_oop/05_encapsulation/), [`@property`](https://nikoriak.dev/python-fundamentals/en/05_oop/07_property_dunder/) |
| **Inheritance** | a new class gets the interface and the implementation of its parent | `TaxiDelivery(Delivery)` | [Inheritance](https://nikoriak.dev/python-fundamentals/en/05_oop/03_inheritance_polymorphism/) |
| **Polymorphism** | one call, different behavior depending on the class of the object | `delivery.fare()` for a taxi, a courier and pickup | [Polymorphism](https://nikoriak.dev/python-fundamentals/en/05_oop/03_inheritance_polymorphism/) |

Encapsulation is not "a getter and a setter for every field". Its goal is an **invariant**: a rule that is always true for the object.

```python
class Wallet:
    def __init__(self, balance=0):
        self._balance = balance

    @property
    def balance(self):                       # reading is allowed
        return self._balance

    def pay(self, amount):                   # changing: only through the rule
        if amount > self._balance:
            raise ValueError(f"not enough money: {self._balance} < {amount}")
        self._balance -= amount


wallet = Wallet(100)
wallet.pay(70)
try:
    wallet.pay(70)
except ValueError as error:
    print("ValueError:", error)
try:
    wallet.balance = 10**6                   # you cannot get around the rule
except AttributeError:
    print("AttributeError: the balance cannot be assigned directly")
print(wallet.balance)
```

```text
ValueError: not enough money: 30 < 70
AttributeError: the balance cannot be assigned directly
30
```

Inheritance is the strongest relationship between classes: a subclass sees all the details of its parent and breaks when they change. That is why the principles below more often recommend **composition**, and polymorphism is achieved through a shared interface (ABC, `Protocol`, duck typing) and not through deep hierarchies.

### 3.2. Encapsulate what changes

Find the place in the code that changes most often (tariffs, payment methods, notification channels) and put it behind a stable interface. The rest of the code will stop changing together with it. This is the idea of Strategy, State, Bridge and Factory.

### 3.3. Program to an interface, not to an implementation

The code of the dispatch office should know "there is something with a `send(text)` method", not "there is a class `TelegramBot`". Then you can replace Telegram with SMS, or with a fake in tests ([Testing with pytest](https://nikoriak.dev/python-fundamentals/en/04_program/09_pytest/)), without touching the dispatch office.

### 3.4. Composition over inheritance

Inheritance is the tightest relationship between classes: a subclass depends on all the details of its parent, and you cannot change the behavior while the program is running. Composition ("has a" instead of "is a") gives you flexibility.

```python
class Car:
    def move(self):
        return "goes by road"


class Bike:
    def move(self):
        return "goes by the bike lane"


class Courier:                       # has a vehicle, is not a vehicle
    def __init__(self, name, transport):
        self.name = name
        self.transport = transport

    def deliver(self):
        return f"{self.name} {self.transport.move()}"


maria = Courier("Maria", Bike())
print(maria.deliver())
maria.transport = Car()              # switched to a car, with no new class
print(maria.deliver())
```

```text
Maria goes by the bike lane
Maria goes by road
```

With inheritance you would need the classes `BikeCourier` and `CarCourier`, and an object could not switch from one to the other.

```mermaid
classDiagram
    direction LR
    class Courier {
        +str name
        +deliver() str
    }
    class Transport {
        <<interface>>
        +move() str
    }
    Courier o-- Transport
    Transport <|.. Car
    Transport <|.. Bike
```

### 3.5. SOLID

These are five principles of Robert Martin. Here is each one as a short phrase, with a sign that the code breaks it:

| Principle | The idea | Sign of a violation | Patterns that help |
|---|---|---|---|
| **S** — Single Responsibility | a class has one reason to change | the class `OrderManager` calculates the price, writes to the database and sends an SMS | Facade, Command, Service Layer |
| **O** — Open/Closed | open for extension, closed for modification | a new tariff = a new `elif` in an old function | Strategy, Decorator, Observer, Template Method |
| **L** — Liskov Substitution | a subclass can be used in place of its parent | a subclass raises `NotImplementedError` or changes the meaning of a method | correct hierarchies, composition |
| **I** — Interface Segregation | many narrow interfaces are better than one wide one | a class implements 10 methods and needs only 2 of them | Adapter, a `Protocol` with 1–2 methods |
| **D** — Dependency Inversion | depend on abstractions, not on concrete things | `OrderService` itself creates `PostgresRepository()` | Factory, Dependency Injection, Repository |

Now each principle in code: the violation and the fix.

#### S: one reason to change

```python
class OrderManagerBad:                         # ❌ three reasons to change
    def place(self, customer, total):
        price = round(total * 1.2)             # 1) the business rule for the price
        saved = f"INSERT {customer} {price}"   # 2) the storage format
        sms = f"SMS {customer}: {price} UAH"   # 3) the text of the notification
        return price, saved, sms


def night_price(total):                        # ✅ each responsibility is separate
    return round(total * 1.2)


class OrderRepository:
    def save(self, customer, price):
        return f"INSERT {customer} {price}"


class Notifier:
    def text(self, customer, price):
        return f"SMS {customer}: {price} UAH"


price = night_price(300)
print(OrderManagerBad().place("Olena", 300) ==
      (price, OrderRepository().save("Olena", price), Notifier().text("Olena", price)))
```

```text
True
```

The behavior is the same, but a change in the SMS text no longer touches the class that counts money.

#### O: extend without modifying

```python
def fare_bad(kind, km):                        # ❌ a new way = an edit here
    if kind == "taxi":
        return km * 12
    elif kind == "courier":
        return 40
    raise ValueError(kind)


FARES = {                                      # ✅ a new way = a new line
    "taxi": lambda km: km * 12,
    "courier": lambda km: 40,
}
FARES["drone"] = lambda km: 25 + km * 5        # extended, the old code was not touched

print(fare_bad("taxi", 5), FARES["taxi"](5), FARES["drone"](5))
```

```text
60 60 50
```

#### L: a subclass must keep the parent's contract

Barbara Liskov (1987): if `S` is a subtype of `T`, then an object of type `T` in a program can be replaced with an object of type `S`, and the program stays correct. In simpler words: **code that works with the parent should not have to guess that it was given a subclass.**

Four rules for the methods of a subclass:

| Rule | What it means | A violation in "Smachno + Taxi" |
|---|---|---|
| **Do not strengthen preconditions** | the subclass does not demand more from the client than the parent does | `Delivery(order_id, district)` accepts any district, but `CourierDelivery` accepts only Podil |
| **Do not weaken postconditions** | the subclass guarantees at least as much as the parent | the parent promises `fare() >= 0`, the subclass returns `None` |
| **Keep the invariants** | the parent's integrity rules also hold in the subclass | the subclass allows a negative balance |
| **Do not raise new exceptions** | only those the parent's client is ready for | `save()` in the subclass raises `NotImplementedError` |

The classic violation is a "read-only" document that inherits from a document:

```python
class Receipt:
    def __init__(self, text):
        self.text = text

    def save(self, storage):
        storage.append(self.text)


class ArchivedReceipt(Receipt):                # ❌ "is a receipt" but cannot save
    def save(self, storage):
        raise PermissionError("an archived receipt cannot be changed")


def save_all(receipts, storage):               # the client was written for Receipt
    for receipt in receipts:
        receipt.save(storage)


storage = []
try:
    save_all([Receipt("#1"), ArchivedReceipt("#0")], storage)
except PermissionError as error:
    print("broken:", error)
```

```text
broken: an archived receipt cannot be changed
```

Now the client has to write `if not isinstance(r, ArchivedReceipt)`, so polymorphism is broken. The fix is to **split the contract**: everyone can "read", and only those who really know how can "save":

```python
class ReadableReceipt:
    def __init__(self, text):
        self.text = text

    def show(self):
        return f"receipt {self.text}"


class Receipt(ReadableReceipt):                # ✅ can do more, the parent's contract is intact
    def save(self, storage):
        storage.append(self.text)


class ArchivedReceipt(ReadableReceipt):        # ✅ does not promise save, and does not have to
    pass


def show_all(receipts):                        # for everyone
    return [r.show() for r in receipts]


def save_all(receipts: list[Receipt], storage):  # only for those who can
    for receipt in receipts:
        receipt.save(storage)


storage = []
save_all([Receipt("#1"), Receipt("#2")], storage)
print(show_all([Receipt("#1"), ArchivedReceipt("#0")]), storage)
```

```text
['receipt #1', 'receipt #0'] ['#1', '#2']
```

You have already seen a violation of LSP: `FriendlyPickup` in the chapter [Inheritance and polymorphism](https://nikoriak.dev/python-fundamentals/en/05_oop/03_inheritance_polymorphism/) ("A subclass that breaks its parent").

#### LSP in practice: five rules for Python

Python does not check contracts when a class is defined, so it is especially easy to break LSP here. This is what you need to check in a subclass.

**1. The constructor does not demand more than the parent's.** If the client creates objects through the class itself (a factory, a registry, `cls(...)`), a subclass with a new required argument breaks the creation. This is a real case from the chapter on inheritance: `TaxiDelivery` added a required `driver`.

```python
class Delivery:
    def __init__(self, order_id, district):
        self.order_id, self.district = order_id, district


class Pickup(Delivery):
    pass


class TaxiDelivery(Delivery):                       # ❌ a required driver
    def __init__(self, order_id, district, driver):
        super().__init__(order_id, district)
        self.driver = driver


class TaxiDeliveryFixed(Delivery):                  # ✅ the driver is assigned later
    def __init__(self, order_id, district, driver=None):
        super().__init__(order_id, district)
        self.driver = driver


def create_all(classes, order_id, district):        # the client knows only the Delivery contract
    for cls in classes:
        try:
            print(cls.__name__, "→", type(cls(order_id, district)).__name__)
        except TypeError as error:
            print(cls.__name__, "→ TypeError:", error)


create_all([Pickup, TaxiDelivery, TaxiDeliveryFixed], 1, "Obolon")
```

```text
Pickup → Pickup
TaxiDelivery → TypeError: TaxiDelivery.__init__() missing 1 required positional argument: 'driver'
TaxiDeliveryFixed → TaxiDeliveryFixed
```

If the extra thing really is required, that is a signal that "is a Delivery" does not fit here. Composition is better (a delivery **has** a driver, section 3.4), or a separate alternative constructor with `@classmethod`.

**2. The arguments are not narrower, the result is not wider.** A subclass method may accept **wider** types than the parent (contravariance of arguments) and return **narrower** ones (covariance of the result), but not the other way round:

```mermaid
flowchart LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    B["Tariff.cost<br>Order → Money"]
    OK1["✅ object → Money<br>accepts more"]
    OK2["✅ Order → DiscountMoney<br>returns a subtype"]
    BAD1["❌ NightOrder → Money<br>accepts less"]
    BAD2["❌ Order → object<br>promises less"]
    B --> OK1
    B --> OK2
    B --> BAD1
    B --> BAD2

    class B warning
    class OK1,OK2 success
    class BAD1,BAD2 error
```

The logic is simple. A client that works with `Tariff` passes any `Order`, so the subclass must accept it. The client expects `Money`, so the subclass must return it.

```python
class Order:
    def __init__(self, km):
        self.km = km


class NightOrder(Order):
    def __init__(self, km, hour):
        super().__init__(km)
        self.hour = hour


class Money(int):
    pass


class Tariff:
    def cost(self, order: Order) -> Money:
        return Money(order.km * 12)


class NightTariffBad(Tariff):
    def cost(self, order: NightOrder) -> object:        # ❌ narrower argument, wider result
        return Money(order.km * 18) if order.hour >= 23 else None


class NightTariff(Tariff):
    def cost(self, order: Order) -> Money:              # ✅ the parent's contract
        hour = getattr(order, "hour", 12)               # an ordinary order is a daytime one
        return Money(order.km * (18 if hour >= 23 else 12))


def total(tariff: Tariff, orders):                      # the client knows only Tariff
    return sum(tariff.cost(order) for order in orders)


orders = [Order(5), NightOrder(5, 23)]
print(total(NightTariff(), orders))
try:
    total(NightTariffBad(), orders)
except AttributeError as error:
    print("AttributeError:", error)
```

```text
150
AttributeError: 'Order' object has no attribute 'hour'
```

Python ran `NightTariffBad` without a single warning, and the error came out only on an ordinary order. A static analyzer finds it **before you run the code**. This is what `mypy` says about the class `NightTariffBad`:

```text
error: Return type "object" of "cost" incompatible with return type "Money" in supertype "Tariff"  [override]
error: Argument 1 of "cost" is incompatible with supertype "Tariff"; supertype defines the argument type as "Order"  [override]
note: This violates the Liskov substitution principle
```

So type annotations with `mypy`/`pyright` in CI are the main practical protection of LSP in Python.

**3. No "zeroed" methods and no new exceptions.** A subclass that overrides a working method with `raise NotImplementedError` / `PermissionError` / `pass` breaks the clients: see the `ArchivedReceipt` example above. There is an important difference here. `NotImplementedError` in an **abstract parent** (like `Delivery.fare()` in the chapter [Inheritance and polymorphism](https://nikoriak.dev/python-fundamentals/en/05_oop/03_inheritance_polymorphism/)) is a normal placeholder: "subclass, define me". It is safer to write it with `ABC` and `@abstractmethod`. It is a violation when a **subclass** takes away behavior that the parent has already promised.

**4. Do not strengthen preconditions.** The parent works right away, but the subclass demands "call `connect()` first". A client written for the parent does not know this.

**5. Do not weaken postconditions.** The parent promises "a list of drivers sorted by distance", but the subclass returns `None` for an empty result, or an unsorted list.

The easiest way to catch violations of both rules is a **contract test**: one check of the parent's contract that you run for every implementation (in pytest, `@pytest.mark.parametrize` over the classes):

```python
class DriverFinder:
    DRIVERS = {"Taras": 3.1, "Maria": 1.2, "Oleksii": 6.0}

    def nearest(self, max_km):
        """Contract: a list of names sorted by distance; empty if there is nobody."""
        found = [(km, name) for name, km in self.DRIVERS.items() if km <= max_km]
        return [name for km, name in sorted(found)]


class CachedFinder(DriverFinder):                   # ❌ a stronger precondition
    def __init__(self):
        self.ready = False

    def connect(self):
        self.ready = True

    def nearest(self, max_km):
        if not self.ready:
            raise RuntimeError("call connect() first")
        return super().nearest(max_km)


class FastFinder(DriverFinder):                     # ❌ a weaker postcondition
    def nearest(self, max_km):
        found = [name for name, km in self.DRIVERS.items() if km <= max_km]
        return found or None                        # unsorted, and None instead of []


class LazyFinder(DriverFinder):                     # ✅ connects by itself
    def __init__(self):
        self.ready = False

    def nearest(self, max_km):
        self.ready = True                           # meets the precondition itself
        return super().nearest(max_km)


def check_contract(finder):                         # the contract test
    try:
        assert finder.nearest(5) == ["Maria", "Taras"], "not sorted"
        assert finder.nearest(0.5) == [], "an empty result must be []"
        return "✅ contract kept"
    except (AssertionError, RuntimeError) as error:
        return f"❌ {type(error).__name__}: {error}"


for cls in (DriverFinder, CachedFinder, FastFinder, LazyFinder):
    print(f"{cls.__name__:12}", check_contract(cls()))
```

```text
DriverFinder ✅ contract kept
CachedFinder ❌ RuntimeError: call connect() first
FastFinder   ❌ AssertionError: not sorted
LazyFinder   ✅ contract kept
```

A contract test turns LSP from advice into a check: a new implementation (`PostgresFinder`, or `FakeFinder` for tests) is added to the list of classes and automatically goes through the same check. This is exactly how the adapters of ports are tested in clean architecture (section 1.5).

**An LSP checklist for Python:**

| Check | Sign of a violation | Tool |
|---|---|---|
| the constructor | a new required argument in the subclass | a default value, composition, `@classmethod` |
| the types of arguments and results | the subclass narrows an argument or widens the result | annotations + `mypy`/`pyright` in CI (`[override]`) |
| exceptions | the subclass raises something the parent did not raise; `pass` instead of an action | split the interface (ISP), like `ReadableReceipt` |
| preconditions | "call X first", a narrower range of values | the subclass meets the precondition itself |
| postconditions and invariants | `None` instead of `[]`, lost sorting, a negative balance | a contract test for all implementations |
| client code | `if isinstance(obj, ChildClass)` in business logic | any of the above: look for the contract that is broken |
| a deep hierarchy | 3+ levels of inheritance for the sake of reuse | `typing.Protocol`: a contract for behavior without a hierarchy |

#### I: narrow interfaces

```python
from typing import Protocol


class Payable(Protocol):                       # ✅ each client gets its own contract
    def pay(self, amount: int) -> str: ...


class Refundable(Protocol):
    def refund(self, amount: int) -> str: ...


class Card:                                    # can do both
    def pay(self, amount):
        return f"card −{amount}"

    def refund(self, amount):
        return f"card +{amount}"


class Cash:                                    # can only pay, and does not have to
    def pay(self, amount):                     # write an empty refund()
        return f"cash −{amount}"


def checkout(method: Payable, amount):
    return method.pay(amount)


def cancel(method: Refundable, amount):
    return method.refund(amount)


print(checkout(Cash(), 120), "|", checkout(Card(), 120), "|", cancel(Card(), 120))
```

```text
cash −120 | card −120 | card +120
```

One "fat" interface `PaymentMethod` with `pay`, `refund`, `split` and `installments` would force `Cash` to implement three stubs that raise exceptions, and that already breaks L.

#### D: depend on abstractions

High-level modules (business rules) do not depend on low-level modules (the database, SMS). Both depend on an abstraction that **the high level defines**. This is exactly what we did in clean architecture (section 1.4): `PlaceOrder` declares the port `OrderRepository`, and `SqliteOrderRepository` implements it.

```mermaid
flowchart LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph BEFORE ["without inversion"]
        P1["PlaceOrder"] --> S1["SqliteRepository"]
    end
    subgraph AFTER ["with inversion"]
        P2["PlaceOrder"] --> I2["OrderRepository<br>port"]
        S2["SqliteRepository"] --> I2
    end
    BEFORE ~~~ AFTER

    class P1,P2 warning
    class S1 error
    class I2 success
    class S2 step
```

The arrow from `SqliteRepository` now goes **to** the abstraction: the dependency has been "inverted".


### 3.6. What Python gives you out of the box

| Python feature | Chapter of the book | Which pattern it simplifies |
|---|---|---|
| functions are objects, closures | [First-class functions](https://nikoriak.dev/python-fundamentals/en/03_functions/04_function_objects/) | Strategy, Command, Observer, Factory |
| decorators `@` | [Decorators](https://nikoriak.dev/python-fundamentals/en/03_functions/05_decorators/) | Decorator, Proxy |
| generators, `__iter__` / `__next__` | [Iterators and generators](https://nikoriak.dev/python-fundamentals/en/03_functions/07_iterators_generators/), [Advanced iteration](https://nikoriak.dev/python-fundamentals/en/03_functions/09_iterators_advanced/) | Iterator |
| modules (imported only once) | [Modules and the standard library](https://nikoriak.dev/python-fundamentals/en/04_program/01_modules_stdlib/) | Singleton |
| `copy.copy` / `copy.deepcopy` | [Inheritance](https://nikoriak.dev/python-fundamentals/en/05_oop/03_inheritance_polymorphism/) | Prototype |
| `abc.ABC`, `typing.Protocol`, duck typing | [Inheritance](https://nikoriak.dev/python-fundamentals/en/05_oop/03_inheritance_polymorphism/) | all patterns with an "interface" |
| `@dataclass`, default arguments | [`@property`, dunder methods](https://nikoriak.dev/python-fundamentals/en/05_oop/07_property_dunder/) | Builder |
| `functools.singledispatch`, `match` | — | Visitor |
| context managers, `with` | [Context managers](https://nikoriak.dev/python-fundamentals/en/04_program/07_context_managers/) | Template Method, Unit of Work |

### 3.7. Functional interfaces: when a class with one method is too much

In Java, a **functional interface** is an interface with one abstract method: `Runnable.run()`, `Comparator.compare()`, `Command.execute()`. To pass behavior there, you write a class that implements it.

In Python, functions are first-class objects: you can store them in variables, pass them, return them and create them on the fly. So "an interface with one method" is simply **something you can call**. You can describe such a contract in three ways:

```python
from typing import Callable, Protocol

PriceRule = Callable[[int], int]                # 1. Callable: "a function int → int"


class Discount(Protocol):                       # 2. a Protocol with __call__
    def __call__(self, amount: int) -> int: ...


class Percent:                                  # 3. a functor: an object with __call__
    def __init__(self, percent):
        self.percent = percent                  # has state, like an ordinary object

    def __call__(self, amount):
        return amount * self.percent // 100


def checkout(amount: int, discount: Discount) -> int:
    return amount - discount(amount)


def student(amount):                            # an ordinary function
    return 30


print(checkout(500, student))                   # a function
print(checkout(500, Percent(10)))               # a functor object
print(checkout(500, lambda amount: 0))          # an anonymous function
print(callable(student), callable(Percent(10)), callable(500))
```

```text
470
450
500
True True False
```

`checkout` does not care *what* it was given: a function, a `lambda` or an object with `__call__`. All that matters is that it can be called with one argument. This is the same duck typing, and `Protocol` or `Callable` only writes the contract down for mypy and the IDE.

Two tools "sew" data into a function: closures and `functools.partial`:

```python
from functools import partial


def notify(channel, text):
    return f"[{channel}] {text}"


def make_notifier(channel):              # a closure: channel is "remembered"
    def send(text):
        return notify(channel, text)
    return send


sms = make_notifier("sms")
telegram = partial(notify, "telegram")  # the same in one line
print(sms("the driver has arrived"))
print(telegram("your order is ready"))
```

```text
[sms] the driver has arrived
[telegram] your order is ready
```

This is why some patterns shrink to functions in Python:

| Pattern | Classic form (Java, C++) | Functional equivalent in Python | Where in this chapter |
|---|---|---|---|
| **Strategy** | an interface + a class for each strategy | a function as an argument: `Callable`, `key=` in `sorted` | 6.9 |
| **Command** | the interface `Command.execute()` | a closure, `functools.partial`, `lambda` | 6.2 |
| **Decorator** | a wrapper class with the same interface | a higher-order function and the `@` syntax | 5.4 |
| **Observer** | the interface `Observer.update()` | a list of callback functions (callbacks) | 6.7 |
| **Factory Method** | an abstract `Creator` and subclasses | a class or a function passed as a factory | 4.1 |
| **Template Method** | an abstract class with steps | a skeleton function that takes the steps as functions | 6.10 |
| **Dependency Injection** | a dependency container | a dependency function as a parameter, `partial` at startup | 4.5, 7 |

You need classes when a "strategy" has **state** and **several related methods** (for example, `pay()` and `refund()` of one provider), or when it is important that the contract is checked at creation (ABC). For one action without state, use a function.

---

## 4. Creational patterns

**The shared idea:** the code that *uses* an object should not have to know *how* the object is created or *which exact class* it belongs to. Then you add a new class in one place, not in every `if` across the project.

Let's start with the problem that all five patterns solve. The dispatch office chooses a vehicle for a delivery:

```python
def deliver(order_km):
    if order_km <= 3:
        transport = "bicycle"
    elif order_km <= 15:
        transport = "car"
    else:
        transport = "truck"
    return f"{order_km} km: {transport}"


print(deliver(2), "|", deliver(9))
```

```text
2 km: bicycle | 9 km: car
```

While there is only one such `if`, all is well. But when the same choice is repeated in the price calculation, in the report and in the notification, every new kind of vehicle means edits in all of these places. Creational patterns gather the creation of objects in one place.

### Idiom: Simple Factory

This is not a GoF pattern, but it is the most common first step: **one function that knows what to create**. Head First starts with exactly this idiom.

```python
class Bike:
    speed = 15

    def describe(self):
        return f"bicycle, {self.speed} km/h"


class Car:
    speed = 40

    def describe(self):
        return f"car, {self.speed} km/h"


TRANSPORTS = {"bike": Bike, "car": Car}       # registry: name → class


def make_transport(kind):                     # simple factory
    try:
        return TRANSPORTS[kind]()
    except KeyError:
        raise ValueError(f"unknown transport: {kind}") from None


print(make_transport("bike").describe())
print(make_transport("car").describe())
```

```text
bicycle, 15 km/h
car, 40 km/h
```

A new vehicle is one line in the dictionary. In Python, a simple factory with a registry dictionary covers most of the tasks for which people write a Factory Method in Java.

### 4.1. Factory Method

| Card | |
|---|---|
| **Intent** | The parent class decides *when* to create an object, and the subclasses decide *which one* |
| **Task in "Smachno + Taxi"** | All delivery services handle an order in the same way (find a vehicle → calculate the time), but the Bike service uses a bicycle and the City service uses a car |
| **Participants** | `Creator` (the service: the shared algorithm + the abstract `create_transport`); `ConcreteCreator` (a particular service); `Product` (the vehicle interface); `ConcreteProduct` (bicycle, car) |
| **When to use it** | the overall algorithm is the same, and only the class of one object inside it differs; a library provides a base class, and its user plugs in their own products |
| **When not to use it** | choosing the class is simply "name → class": a simple factory with a registry is shorter |
| **The Pythonic way** | pass a class or a factory function as a parameter: `Delivery(transport_factory=Bike)` |

**The canonical GoF structure**, with the roles named as in the books:

```mermaid
classDiagram
    direction LR
    class Creator {
        <<abstract>>
        +an_operation()
        +factory_method()* Product
    }
    class ConcreteCreator {
        +factory_method() Product
    }
    class Product {
        <<interface>>
        +do_stuff()
    }
    Creator <|-- ConcreteCreator
    Product <|.. ConcreteProduct
    Creator ..> Product : works with
    ConcreteCreator ..> ConcreteProduct : creates
```

**In "Smachno + Taxi":**

```mermaid
classDiagram
    direction LR
    class Delivery {
        <<abstract>>
        +plan(km) str
        +create_transport()* Transport
    }
    class BikeDelivery {
        +create_transport() Transport
    }
    class CityDelivery {
        +create_transport() Transport
    }
    class Transport {
        <<interface>>
        +speed int
        +name str
    }
    Delivery <|-- BikeDelivery
    Delivery <|-- CityDelivery
    Transport <|.. Bike
    Transport <|.. Car
    Delivery ..> Transport : uses
    BikeDelivery ..> Bike : creates
    CityDelivery ..> Car : creates
```

```mermaid
sequenceDiagram
    participant C as Client code
    participant D as BikeDelivery
    participant B as Bike
    C->>D: plan(6)
    activate D
    D->>D: create_transport()
    D->>B: Bike()
    B-->>D: bicycle
    D-->>C: "bicycle: 6 km in 24 min"
    deactivate D
```

```python
from abc import ABC, abstractmethod


class Bike:
    name, speed = "bicycle", 15


class Car:
    name, speed = "car", 40


class Delivery(ABC):
    def plan(self, km):                       # the shared algorithm, the same for all
        transport = self.create_transport()   # factory method
        minutes = round(km / transport.speed * 60)
        return f"{transport.name}: {km} km in {minutes} min"

    @abstractmethod
    def create_transport(self): ...


class BikeDelivery(Delivery):
    def create_transport(self):
        return Bike()


class CityDelivery(Delivery):
    def create_transport(self):
        return Car()


for service in (BikeDelivery(), CityDelivery()):
    print(service.plan(6))
```

```text
bicycle: 6 km in 24 min
car: 6 km in 9 min
```

`plan` does not know a single concrete vehicle class. To add a scooter, you write a new subclass `ScooterDelivery` and change nothing in `Delivery`.

**The Pythonic way** gives the same flexibility without a hierarchy of services:

```python
class Bike:
    name, speed = "bicycle", 15


class Delivery:
    def __init__(self, transport_factory):    # a class is a "factory" too
        self.transport_factory = transport_factory

    def plan(self, km):
        transport = self.transport_factory()
        return f"{transport.name}: {round(km / transport.speed * 60)} min"


print(Delivery(Bike).plan(6))
```

```text
bicycle: 24 min
```

### 4.2. Abstract Factory

| Card | |
|---|---|
| **Intent** | Create **families** of related objects that must fit together |
| **Task in "Smachno + Taxi"** | Payment providers: for monobank you need *both* a payment *and* a receipt from monobank; mixing a mono payment with a PrivatBank receipt is a mistake |
| **Participants** | `AbstractFactory` (the interface: `create_payment`, `create_receipt`); `ConcreteFactory` (MonoFactory, PrivatFactory); `AbstractProduct` ×2; a `ConcreteProduct` for each family |
| **When to use it** | there are several "sets", and objects from different sets must not be mixed (providers, UI themes, databases) |
| **When not to use it** | there is only one product: use Factory Method or a simple factory |
| **The Pythonic way** | the factory can be a module or a dictionary of functions: `PROVIDERS["mono"]["payment"]()` |

**The canonical GoF structure**, with the roles named as in the books:

```mermaid
classDiagram
    class Client
    class AbstractFactory {
        <<interface>>
        +create_product_a() AbstractProductA
        +create_product_b() AbstractProductB
    }
    class AbstractProductA {
        <<interface>>
    }
    class AbstractProductB {
        <<interface>>
    }
    Client ..> AbstractFactory
    Client ..> AbstractProductA
    Client ..> AbstractProductB
    AbstractFactory <|.. ConcreteFactory1
    AbstractFactory <|.. ConcreteFactory2
    AbstractProductA <|.. ProductA1
    AbstractProductA <|.. ProductA2
    AbstractProductB <|.. ProductB1
    AbstractProductB <|.. ProductB2
    ConcreteFactory1 ..> ProductA1
    ConcreteFactory1 ..> ProductB1
    ConcreteFactory2 ..> ProductA2
    ConcreteFactory2 ..> ProductB2
```

**In "Smachno + Taxi":**

```mermaid
classDiagram
    class ProviderFactory {
        <<interface>>
        +create_payment() Payment
        +create_receipt() Receipt
    }
    class MonoFactory
    class PrivatFactory
    class Payment {
        <<interface>>
        +charge(amount) str
    }
    class Receipt {
        <<interface>>
        +render(amount) str
    }
    ProviderFactory <|.. MonoFactory
    ProviderFactory <|.. PrivatFactory
    Payment <|.. MonoPayment
    Payment <|.. PrivatPayment
    Receipt <|.. MonoReceipt
    Receipt <|.. PrivatReceipt
    MonoFactory ..> MonoPayment
    MonoFactory ..> MonoReceipt
    PrivatFactory ..> PrivatPayment
    PrivatFactory ..> PrivatReceipt
```

```python
class MonoPayment:
    def charge(self, amount):
        return f"mono: charged {amount} UAH"


class MonoReceipt:
    def render(self, amount):
        return f"🐈 monobank receipt for {amount} UAH"


class PrivatPayment:
    def charge(self, amount):
        return f"privat24: charged {amount} UAH"


class PrivatReceipt:
    def render(self, amount):
        return f"PrivatBank receipt for {amount} UAH"


class MonoFactory:
    def create_payment(self):
        return MonoPayment()

    def create_receipt(self):
        return MonoReceipt()


class PrivatFactory:
    def create_payment(self):
        return PrivatPayment()

    def create_receipt(self):
        return PrivatReceipt()


def checkout(factory, amount):            # knows nothing about any bank
    payment = factory.create_payment()
    receipt = factory.create_receipt()    # guaranteed to be from the same family
    return f"{payment.charge(amount)} | {receipt.render(amount)}"


print(checkout(MonoFactory(), 175))
print(checkout(PrivatFactory(), 320))
```

```text
mono: charged 175 UAH | 🐈 monobank receipt for 175 UAH
privat24: charged 320 UAH | PrivatBank receipt for 320 UAH
```

### 4.3. Builder

| Card | |
|---|---|
| **Intent** | Build a complex object **step by step** and get it only at the end, when it is complete and valid |
| **Task in "Smachno + Taxi"** | An order: the restaurant, the dishes (one or many), the address, and an optional promo code, comment and "contactless" flag. A constructor with 9 parameters is unreadable, and an order without an address must never appear at all |
| **Participants** | `Builder` (step methods that return `self`, and `build()`); `Product` (the finished immutable order); `Director` (optional: a ready recipe of steps, for example "repeat yesterday's order") |
| **When to use it** | many optional parts; integrity rules that can be checked only at the end; several representations from one process (an order → JSON, → a receipt) |
| **When not to use it** | 3–5 fields without complex rules: a `@dataclass` with default values and keyword arguments is already readable |
| **The Pythonic way** | `@dataclass(frozen=True)` + `__post_init__` for the checks; a Builder when the steps really happen one by one |

**The canonical GoF structure**, with the roles named as in the books:

```mermaid
classDiagram
    direction LR
    class Director {
        -Builder builder
        +construct()
    }
    class Builder {
        <<interface>>
        +reset()
        +build_part_a()
        +build_part_b()
    }
    class ConcreteBuilder {
        +build_part_a()
        +build_part_b()
        +get_result() Product
    }
    Director o-- Builder : directs the steps
    Builder <|.. ConcreteBuilder
    ConcreteBuilder ..> Product : constructs
    Client ..> Director
    Client ..> ConcreteBuilder : get_result()
```

**In "Smachno + Taxi":**

```mermaid
classDiagram
    direction LR
    class OrderBuilder {
        -str _restaurant
        -list _items
        -str _address
        -str _promo
        +from_restaurant(name) OrderBuilder
        +add(dish, price) OrderBuilder
        +deliver_to(address) OrderBuilder
        +with_promo(code) OrderBuilder
        +build() Order
    }
    class Order {
        <<dataclass frozen>>
        +str restaurant
        +tuple items
        +str address
        +int discount
        +total() int
    }
    OrderBuilder ..> Order : build()
```

```mermaid
sequenceDiagram
    participant C as Client
    participant B as OrderBuilder
    participant O as Order
    C->>B: from_restaurant("Pizza Podil")
    B-->>C: self
    C->>B: add("Margherita", 210)
    B-->>C: self
    C->>B: deliver_to("5 Khoryva St")
    B-->>C: self
    C->>B: build()
    activate B
    B->>B: check integrity
    B->>O: Order(...)
    O-->>B: order
    B-->>C: finished order
    deactivate B
```

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    restaurant: str
    items: tuple
    address: str
    discount: int = 0

    def total(self):
        return sum(price for _, price in self.items) - self.discount


class OrderBuilder:
    PROMOS = {"SMACHNO50": 50}

    def __init__(self):
        self._restaurant = None
        self._items = []
        self._address = None
        self._promo = None

    def from_restaurant(self, name):
        self._restaurant = name
        return self                       # return self → calls can be chained

    def add(self, dish, price):
        self._items.append((dish, price))
        return self

    def deliver_to(self, address):
        self._address = address
        return self

    def with_promo(self, code):
        self._promo = code
        return self

    def build(self):
        missing = [name for name, value in [("restaurant", self._restaurant),
                   ("dishes", self._items), ("address", self._address)] if not value]
        if missing:
            raise ValueError("missing: " + ", ".join(missing))
        discount = self.PROMOS.get(self._promo, 0)
        return Order(self._restaurant, tuple(self._items), self._address, discount)


order = (OrderBuilder()
         .from_restaurant("Pizza Podil")
         .add("Margherita", 210)
         .add("Lemonade", 60)
         .deliver_to("5 Khoryva St")
         .with_promo("SMACHNO50")
         .build())
print(order.restaurant, order.total())

def repeat_yesterday(builder):            # Director: a ready recipe of steps
    return (builder.from_restaurant("Borscht & Co")
            .add("Borscht", 120).add("Uzvar", 35)
            .deliver_to("12 Sichovykh Striltsiv St")
            .build())


print(repeat_yesterday(OrderBuilder()).total())

try:
    OrderBuilder().add("Borscht", 120).build()
except ValueError as error:
    print("ValueError:", error)
```

```text
Pizza Podil 220
155
ValueError: missing: restaurant, address
```

An incomplete order cannot exist: before `build()` there is only the builder, and after it there is a complete, immutable `Order`. `repeat_yesterday` plays the role of the **Director**: it knows the *order* of the steps but not how the builder carries them out. The `build()` method here is `get_result()` from the canonical diagram.

### 4.4. Prototype

| Card | |
|---|---|
| **Intent** | Create new objects by **copying** a ready sample, not from scratch |
| **Task in "Smachno + Taxi"** | The "Repeat order" button: take yesterday's order, change the date and perhaps one dish. Building it again takes a long time, and if you copy it by hand, field by field, it is easy to forget the nested lists |
| **Participants** | `Prototype` (the `clone()` method); `ConcretePrototype` (the order); a client that clones the object and changes the copy |
| **When to use it** | the object is expensive to create (a database query, complex setup), and you need similar copies; a set of order "templates" |
| **When not to use it** | the object is simple: calling the constructor is easier |
| **The Pythonic way** | `copy.deepcopy(obj)` or `dataclasses.replace(obj, field=...)`; your own `__deepcopy__` if some part must not be copied |

**The canonical GoF structure**, with the roles named as in the books:

```mermaid
classDiagram
    direction LR
    class Client {
        +operation()
    }
    class Prototype {
        <<interface>>
        +clone() Prototype
    }
    Client --> Prototype : clone()
    Prototype <|.. ConcretePrototype1
    Prototype <|.. ConcretePrototype2
```

**In "Smachno + Taxi":**

```mermaid
classDiagram
    direction LR
    class Prototype {
        <<interface>>
        +clone() Prototype
    }
    class Order {
        +str customer
        +list items
        +str day
        +clone() Order
    }
    Prototype <|.. Order
    Order ..> Order : clone() creates a copy
```

The main trap of a prototype is a **shallow copy**: the original and the copy share the nested list.

```python
import copy


class Order:
    def __init__(self, customer, items, day):
        self.customer = customer
        self.items = items                 # nested list
        self.day = day

    def clone(self):
        return copy.deepcopy(self)         # deep copy: its own lists


yesterday = Order("Olena", ["borscht", "uzvar"], "Mon")

shallow = copy.copy(yesterday)             # ❌ shallow
shallow.items.append("pampushky")
print("original after shallow:", yesterday.items)

today = yesterday.clone()                  # ✅ deep
today.day = "Tue"
today.items.append("varenyky")
print("original:", yesterday.items, yesterday.day)
print("copy:    ", today.items, today.day)
```

```text
original after shallow: ['borscht', 'uzvar', 'pampushky']
original: ['borscht', 'uzvar', 'pampushky'] Mon
copy:     ['borscht', 'uzvar', 'pampushky', 'varenyky'] Tue
```

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph SH ["copy.copy: shallow"]
        direction LR
        Y1["yesterday"] --> L1["list of dishes"]
        S1["shallow"] --> L1
    end
    subgraph DP ["copy.deepcopy: deep"]
        direction LR
        Y2["yesterday"] --> L2["list of dishes"]
        T2["today"] --> L3["its own list"]
    end
    SH ~~~ DP

    class Y1,S1 step
    class L1 error
    class Y2,T2,L2 step
    class L3 success
```

### 4.5. Singleton

| Card | |
|---|---|
| **Intent** | A class has exactly **one** instance and a global point of access to it |
| **Task in "Smachno + Taxi"** | The service settings (tariffs, API keys) are read from a file once, and all parts of the program must see the same values |
| **Participants** | `Singleton` (stores the only instance and returns it instead of creating a new one) |
| **When to use it** | there really is one such resource per process: settings, a connection pool, a logger |
| **When not to use it** | almost every time you just want "to reach it easily from anywhere": this is a global variable that hides dependencies and breaks tests (the state survives between tests) |
| **The Pythonic way** | a **module** is already a singleton: Python imports it once and caches it in `sys.modules`. Or put `functools.cache` on a factory function |

**The canonical GoF structure**, with the roles named as in the books:

```mermaid
classDiagram
    class Singleton {
        -Singleton unique_instance$
        -singleton_data
        -Singleton()
        +get_instance()$ Singleton
        +singleton_operation()
    }
    Singleton --> Singleton : unique_instance
```

**In "Smachno + Taxi":**

```mermaid
classDiagram
    class Settings {
        -Settings _instance$
        +dict tariffs
        +__new__(cls) Settings
    }
    Settings --> Settings : _instance
```

The classic form uses `__new__`. Learn it so that you can recognize it in other people's code:

```python
class Settings:
    _instance = None

    def __new__(cls):
        if cls._instance is None:                 # create it only once
            cls._instance = super().__new__(cls)
            cls._instance.tariffs = {"km": 12, "night": 1.5}
        return cls._instance


a = Settings()
b = Settings()
a.tariffs["km"] = 14
print(a is b, b.tariffs["km"])
```

```text
True 14
```

> [!WARNING]
> **Trap: `__init__` is called every time**
>
> `__new__` returns the same object, but after it Python calls `__init__` **every time**. If the initialization is in `__init__`, the second call overwrites the state from the first one:

```python
class Settings:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, city="Kyiv"):
        print(f"__init__({city!r})")
        self.city = city                          # ❌ overwritten on every call


a = Settings("Kyiv")
b = Settings("Lviv")
print(a is b, a.city)
```

```text
__init__('Kyiv')
__init__('Lviv')
True Lviv
```

This is why people initialize only in `__new__` (as above) or add a flag: `if getattr(self, "_initialized", False): return`. Both options are one more reason to prefer a module or `@cache`.

The Pythonic form is a module (the file `settings.py`) or a cached function:

```python
from functools import cache


@cache
def get_settings():                       # the body runs once
    print("reading settings from the file…")
    return {"km": 12, "night": 1.5}


get_settings()["km"] = 14
print(get_settings()["km"], get_settings() is get_settings())
```

```text
reading settings from the file…
14 True
```

#### The inheritance trap

`_instance` is an attribute of the **parent** class. A subclass inherits it, so it may get the parent's instance:

```python
class Settings:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance


class TestSettings(Settings):
    pass


prod = Settings()
test = TestSettings()                 # we expect TestSettings…
print(type(test).__name__, test is prod)
```

```text
Settings True
```

Python found `TestSettings._instance` in the parent, so the subclass returned an object that is not its own. The cure is to store the instances separately for each class, as in the metaclass below.

#### A singleton through a metaclass

A class is an object too: it is an instance of its metaclass, `type` (see section 1 of the chapter [on classes and instances](https://nikoriak.dev/python-fundamentals/en/05_oop/01_classes/)). The expression `Settings()` is a call to `type.__call__`, which in turn calls `__new__` and `__init__`. If we intercept `__call__`, we control creation from outside the class, and the class itself stays ordinary:

```python
class SingletonMeta(type):
    _instances = {}                               # separate for each class

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]


class Settings(metaclass=SingletonMeta):
    def __init__(self, city="Kyiv"):
        print(f"__init__({city!r})")              # runs once
        self.city = city


class TestSettings(Settings):
    pass


a, b = Settings("Kyiv"), Settings("Lviv")
t = TestSettings("test")
print(a is b, a.city, type(t).__name__, t is a)
```

```text
__init__('Kyiv')
__init__('test')
True Kyiv TestSettings False
```

Both traps are gone: `__init__` does not run again, and the subclass has its own instance. The "only one instance" logic lives in the metaclass, separate from the business logic of the class.

#### Borg (Monostate): different objects, shared state

This is an alternative from Alex Martelli: let there be as many objects as you like, but all of them share **one attribute dictionary**, `__dict__`. What matters is not that there is one object (`is`), but that there is one state.

```python
class Borg:
    _shared_state = {}

    def __new__(cls, *args, **kwargs):
        obj = super().__new__(cls)            # without *args: object.__new__ does not accept them
        obj.__dict__ = cls._shared_state      # one dictionary for all instances
        return obj


class Dispatcher(Borg):
    pass


b1, b2 = Borg(), Dispatcher()
b1.shift = "night"
print(b2.shift, b1 is b2)
```

```text
night False
```

#### A thread-safe singleton

The check `if cls._instance is None` followed by the creation is **check-then-act**. It is the same kind of race condition as the one with the last ticket in the chapter [on threads](https://nikoriak.dev/python-fundamentals/en/07_concurrency/02_threading/). Two threads can see `None` at the same time, and each will create its own "only" instance:

```python
import threading
import time


class Pool:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        if cls._instance is None:
            time.sleep(0.05)                  # opening a database connection
            cls._instance = super().__new__(cls)
        return cls._instance


class SafePool:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        if cls._instance is None:             # quick check without the lock
            with cls._lock:
                if cls._instance is None:     # second check, now under the lock
                    time.sleep(0.05)
                    cls._instance = super().__new__(cls)
        return cls._instance


for cls in (Pool, SafePool):
    ids = set()
    threads = [threading.Thread(target=lambda: ids.add(id(cls()))) for _ in range(5)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print(f"{cls.__name__}: {'one instance' if len(ids) == 1 else 'SEVERAL instances'}")
```

```text
Pool: SEVERAL instances
SafePool: one instance
```

The second check under the lock (**double-checked locking**) is needed because, while a thread was waiting for the lock, another one may have already created the instance. A module and `@cache` are simpler here: Python itself protects a module import with its own lock. For `@cache` this is not guaranteed: in a race the function may run twice, so heavy initialization from several threads also goes under a `Lock`.

#### The ways to do it in Python: which one to choose

| Way | How | Advantages | Disadvantages |
|---|---|---|---|
| **Module** | an object at the top level of the file `settings.py` | the simplest, idiomatic, the import is thread-safe | created during import, even if nobody needs it |
| **`@cache` on a function** | `get_settings()` | lazy; easy to replace in tests (`get_settings.cache_clear()`, DI) | a function, not a class |
| **`__new__`** | `_instance` in the class | the classic form, easy to recognize | the `__init__` and inheritance traps, a race between threads |
| **Metaclass** | `metaclass=SingletonMeta` | clean separation; a separate instance for each class | metaclasses are hard to read |
| **Borg** | a shared `__dict__` | you can inherit from it and create as many objects as you like | `is` returns `False`, which surprises the reader |

> [!WARNING]
> **Singletons and tests**
>
> A singleton carries state from one test to another: test A changed the tariff, and test B fails "all by itself". This is why FastAPI code gets its settings through `Depends(get_settings)`: a test can replace the dependency. This is **Dependency Injection**, the best cure for unnecessary singletons.

Refactoring from a singleton to a passed dependency is one change in the signature:

```python
from functools import cache


@cache
def get_settings():
    return {"km": 12}


def delivery_price_hidden(km):                # ❌ the dependency is hidden inside
    return km * get_settings()["km"]


def delivery_price(km, settings):             # ✅ the dependency is a parameter
    return km * settings["km"]


print(delivery_price_hidden(5))
print(delivery_price(5, get_settings()))      # in production
print(delivery_price(5, {"km": 20}))          # in a test, without any mocks
```

```text
60
60
100
```

### 4.6. Comparing the creational patterns

| | What it creates | Who decides which class | When it returns the result |
|---|---|---|---|
| **Simple factory** | one product | one function, by its parameter | immediately |
| **Factory Method** | one product | a subclass of the creator | immediately, inside the creator's algorithm |
| **Abstract Factory** | a family of compatible products | the chosen factory | immediately, each product through its own method |
| **Builder** | one complex product | the client, step by step | **only at the end**, in `build()` |
| **Prototype** | a copy of a sample | the sample copies itself | immediately |
| **Singleton** | the same single object | the class itself | immediately, always the same one |

#### Factory Method or Abstract Factory?

These two are confused most often. They differ in focus and in mechanism:

| Criterion | Factory Method | Abstract Factory |
|---|---|---|
| **What it creates** | **one** product | a **family** of compatible products |
| **Mechanism** | **inheritance**: a subclass of the creator overrides a method | **composition**: a factory object is passed to the client |
| **GoF classification** | a **class** pattern | an **object** pattern |
| **Factory interface** | one creation method | one method for each kind of product |
| **Where the other logic lives** | the creator contains a business algorithm (`plan()`) that uses the product | the factory only creates; the logic is in the client (`checkout()`) |
| **Easy to add** | a new product: a new subclass of the creator | a new **family**: a new factory |
| **Hard to add** | — | a new **kind** of product: the interface and all the factories change |

```mermaid
flowchart LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph FM ["Factory Method: inheritance"]
        direction TB
        D["Delivery.plan()"] -- "self.create_transport()" --> BD["BikeDelivery<br>overrode the method"]
    end
    subgraph AF ["Abstract Factory: composition"]
        direction TB
        CH["checkout(factory)"] -- "factory.create_payment()<br>factory.create_receipt()" --> MF["MonoFactory<br>the object passed in"]
    end
    FM ~~~ AF

    class D,CH step
    class BD,MF success
```

The patterns do not exclude each other: most often the methods of an abstract factory **are** factory methods in its subclasses (less often, they clone prototypes).

In real projects the design often evolves like this: **simple factory → Factory Method** (when a shared algorithm appears) **→ Abstract Factory** (when there are several products and they must fit together). An Abstract Factory is often implemented with factory methods, and the factories themselves are often singletons.

---

## 5. Structural patterns

**The shared idea:** how to combine classes and objects into a larger structure so that its parts can be replaced and recombined. Almost all structural patterns are a **wrapper** or a **composition**: one object holds another and forwards calls to it. The difference is *why* you wrap.

### 5.1. Adapter

| Card | |
|---|---|
| **Intent** | Convert the interface of someone else's class into the one our code expects |
| **Task in "Smachno + Taxi"** | Our code gets the distance through `distance_km(a, b)`. The new map service has only `route(origin, destination)` and returns **meters** in a dictionary. We cannot change someone else's code |
| **Participants** | `Target` (the interface the client expects); `Adaptee` (the external class with an inconvenient interface); `Adapter` (implements `Target`, calls `Adaptee` inside and translates the data) |
| **When to use it** | a third-party library, old code, an external API with different names or units; replacing a provider without changes in the rest of the code |
| **When not to use it** | you can change the interface yourself: then just change it |
| **The Pythonic way** | for one function, a wrapper function or a `lambda`; for a class, composition, as below |

**The canonical GoF structure:**

```mermaid
classDiagram
    direction LR
    class Client
    class Target {
        <<interface>>
        +request()
    }
    class Adapter {
        -Adaptee adaptee
        +request()
    }
    class Adaptee {
        +specific_request()
    }
    Client --> Target
    Target <|.. Adapter
    Adapter o-- Adaptee : delegates
```

**In "Smachno + Taxi":**

```mermaid
classDiagram
    direction LR
    class RouteService {
        <<interface>>
        +distance_km(a, b) float
    }
    class GeoMapsAdapter {
        -GeoMapsAPI api
        +distance_km(a, b) float
    }
    class GeoMapsAPI {
        +route(origin, destination) dict
    }
    class PriceCalculator {
        +price(a, b) int
    }
    PriceCalculator --> RouteService
    RouteService <|.. GeoMapsAdapter
    GeoMapsAdapter o-- GeoMapsAPI
```

```mermaid
sequenceDiagram
    participant P as PriceCalculator
    participant A as GeoMapsAdapter
    participant G as GeoMapsAPI
    P->>A: distance_km("Podil", "Obolon")
    A->>G: route(origin="Podil", destination="Obolon")
    G-->>A: {"meters": 7400, "seconds": 900}
    A-->>P: 7.4
```

```python
class GeoMapsAPI:                                   # external code: we do not touch it
    ROUTES = {("Podil", "Obolon"): 7400, ("Podil", "Center"): 2100}

    def route(self, origin, destination):
        return {"meters": self.ROUTES[(origin, destination)], "seconds": 900}


class GeoMapsAdapter:                               # our interface on top of theirs
    def __init__(self, api):
        self.api = api

    def distance_km(self, a, b):
        return self.api.route(origin=a, destination=b)["meters"] / 1000


class PriceCalculator:
    PER_KM = 12

    def __init__(self, routes):                     # expects anything with distance_km
        self.routes = routes

    def price(self, a, b):
        return round(self.routes.distance_km(a, b) * self.PER_KM)


calc = PriceCalculator(GeoMapsAdapter(GeoMapsAPI()))
print(calc.price("Podil", "Obolon"), calc.price("Podil", "Center"))
```

```text
89 25
```

`PriceCalculator` knows nothing about meters and dictionaries. If the provider changes tomorrow, we write a new adapter, and the calculator stays the same.

### 5.2. Bridge

| Card | |
|---|---|
| **Intent** | Split two independent axes of change into two hierarchies and connect them by composition |
| **Task in "Smachno + Taxi"** | There are different kinds of notifications (order ready, promo, driver arrived), and they go through different channels (Telegram, SMS, email). With inheritance you need 3 × 3 = 9 classes, and each new channel adds 3 more |
| **Participants** | `Abstraction` (a notification; holds a reference to the implementation); `RefinedAbstraction` (a particular kind); `Implementor` (the channel interface); `ConcreteImplementor` (Telegram, SMS) |
| **When to use it** | classes multiply along two axes ("kind × platform", "shape × renderer"); the implementation has to be switched at run time |
| **When not to use it** | there is only one axis of change |
| **The Pythonic way** | the same composition; the channel can even be a function `send(text)` |

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph BAD ["inheritance: 3 × 3 = 9 classes"]
        direction LR
        A1["ReadyTelegram"] ~~~ A2["ReadySMS"] ~~~ A3["ReadyEmail"]
        B1["PromoTelegram"] ~~~ B2["PromoSMS"] ~~~ B3["PromoEmail"]
    end
    subgraph GOOD ["bridge: 3 + 3 = 6 classes"]
        direction LR
        N["kinds of notifications<br>Ready · Promo · Arrived"] -- "has a channel" --> C["channels<br>Telegram · SMS · Email"]
    end
    BAD ~~~ GOOD

    class A1,A2,A3,B1,B2,B3 error
    class N,C success
```

**The canonical GoF structure:**

```mermaid
classDiagram
    direction LR
    class Abstraction {
        -Implementor impl
        +operation()
    }
    class Implementor {
        <<interface>>
        +operation_impl()
    }
    Abstraction <|-- RefinedAbstraction
    Abstraction o-- Implementor : bridge
    Implementor <|.. ConcreteImplementorA
    Implementor <|.. ConcreteImplementorB
```

**In "Smachno + Taxi":**

```mermaid
classDiagram
    direction LR
    class Notification {
        -Channel channel
        +send(customer)
        +text(customer)* str
    }
    class OrderReady
    class Promo
    class Channel {
        <<interface>>
        +deliver(customer, text) str
    }
    Notification <|-- OrderReady
    Notification <|-- Promo
    Notification o-- Channel
    Channel <|.. Telegram
    Channel <|.. SMS
```

```python
class Telegram:
    def deliver(self, customer, text):
        return f"telegram @{customer}: {text}"


class SMS:
    def deliver(self, customer, text):
        return f"sms {customer}: {text[:20]}…"      # SMS messages are shorter


class Notification:
    def __init__(self, channel):
        self.channel = channel                      # the bridge to the second hierarchy

    def send(self, customer):
        return self.channel.deliver(customer, self.text(customer))


class OrderReady(Notification):
    def text(self, customer):
        return f"{customer}, your order is on its way to you!"


class Promo(Notification):
    def text(self, customer):
        return "−20% on pizza until Sunday"


print(OrderReady(Telegram()).send("olena"))
print(OrderReady(SMS()).send("Olena"))
print(Promo(Telegram()).send("taras"))
```

```text
telegram @olena: olena, your order is on its way to you!
sms Olena: Olena, your order is…
telegram @taras: −20% on pizza until Sunday
```

### 5.3. Composite

| Card | |
|---|---|
| **Intent** | Work with a "part–whole" tree as if every node were a single object |
| **Task in "Smachno + Taxi"** | A restaurant menu ([Recursion](https://nikoriak.dev/python-fundamentals/en/03_functions/10_recursion/)): categories contain dishes and subcategories. We need the price and the number of dishes of any branch, and in the same way for a dish and for a category |
| **Participants** | `Component` (the shared interface: `price()`, `count()`); `Leaf` (a dish); `Composite` (a category: holds children, delegates to them and combines the results) |
| **When to use it** | the data is a tree: a menu, a file system, the structure of an organization, nested discounts, HTML |
| **When not to use it** | the structure is flat |
| **The Pythonic way** | a recursive function over nested `dict`/`list` objects (recursion) if there is little behavior; classes when the nodes have many operations |

**The canonical GoF structure:**

```mermaid
classDiagram
    direction LR
    class Component {
        <<interface>>
        +operation()
    }
    class Leaf {
        +operation()
    }
    class Composite {
        -list children
        +operation()
        +add(component)
    }
    Component <|.. Leaf
    Component <|.. Composite
    Composite o-- "0..*" Component : children
```

**In "Smachno + Taxi"** the structure is the same. Here is also an **object diagram** of a particular menu (in a UML object diagram, the labels are underlined and look like "name : Class"):

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    M["menu : Category<br>Borscht & Co"]
    F["first : Category<br>First courses"]
    D["drinks : Category<br>Drinks"]
    B["borsch : Dish<br>Borscht, 120"]
    S["soup : Dish<br>Yushka, 90"]
    U["uzvar : Dish<br>Uzvar, 35"]
    H["hot : Category<br>Hot drinks"]
    T["tea : Dish<br>Tea, 40"]
    M --> F
    M --> D
    F --> B
    F --> S
    D --> U
    D --> H
    H --> T

    class M,F,D,H decision
    class B,S,U,T success
```

```python
class Dish:                                     # Leaf
    def __init__(self, name, price):
        self.name, self._price = name, price

    def price(self):
        return self._price

    def count(self):
        return 1


class Category:                                 # Composite
    def __init__(self, name, *children):
        self.name = name
        self.children = list(children)

    def price(self):
        return sum(child.price() for child in self.children)

    def count(self):
        return sum(child.count() for child in self.children)


hot = Category("Hot drinks", Dish("Tea", 40))
drinks = Category("Drinks", Dish("Uzvar", 35), hot)
first = Category("First courses", Dish("Borscht", 120), Dish("Yushka", 90))
menu = Category("Borscht & Co", first, drinks)

for node in (menu, drinks, Dish("Borscht", 120)):  # the same call for all of them
    print(f"{node.name}: dishes: {node.count()}, price: {node.price()} UAH")
```

```text
Borscht & Co: dishes: 4, price: 285 UAH
Drinks: dishes: 2, price: 75 UAH
Borscht: dishes: 1, price: 120 UAH
```

The client loop does not check `isinstance`: both a dish and a category respond to `price()` and `count()`. The recursion is hidden inside `Category`.

### 5.4. Decorator

| Card | |
|---|---|
| **Intent** | Add responsibilities to an object dynamically by wrapping it in an object with **the same interface** |
| **Task in "Smachno + Taxi"** | The price of a ride: a base tariff, and on top of it a night surcharge, a child seat, "a pet in the car". There are dozens of combinations, and you cannot write a class for each one |
| **Participants** | `Component` (the interface: `cost()`, `describe()`); `ConcreteComponent` (the base ride); `Decorator` (holds another `Component` and has the same interface); `ConcreteDecorator` (an extra) |
| **When to use it** | behavior has to be added and combined at run time; inheritance would cause an explosion of classes |
| **When not to use it** | there is only one addition and it is permanent: put it in the class |
| **The Pythonic way** | for **functions**, `@` decorators ([Decorators](https://nikoriak.dev/python-fundamentals/en/03_functions/05_decorators/)): logging, caching, retries, access checks |

> [!NOTE]
> **Two kinds of "decorators"**
>
> The Decorator pattern wraps an **object** in an object with the same interface. The `@decorator` syntax in Python wraps a **function** in a function. The idea is the same (a wrapper that adds behavior and delegates the rest), but these are different mechanisms. You can also apply `@` to a class, and you can implement the pattern without `@`.

**The canonical GoF structure:**

```mermaid
classDiagram
    direction LR
    class Component {
        <<interface>>
        +operation()
    }
    class Decorator {
        -Component wrapped
        +operation()
    }
    Component <|.. ConcreteComponent
    Component <|.. Decorator
    Decorator o-- Component : wraps
    Decorator <|-- ConcreteDecoratorA
    Decorator <|-- ConcreteDecoratorB
```

**In "Smachno + Taxi":**

```mermaid
classDiagram
    direction LR
    class Ride {
        <<interface>>
        +cost() int
        +describe() str
    }
    class BaseRide {
        +int km
    }
    class Extra {
        -Ride ride
    }
    Ride <|.. BaseRide
    Ride <|.. Extra
    Extra o-- Ride
    Extra <|-- Night
    Extra <|-- ChildSeat
    Extra <|-- Pet
```

```mermaid
sequenceDiagram
    participant C as Client
    participant P as Pet
    participant N as Night
    participant B as BaseRide
    C->>P: cost()
    P->>N: cost()
    N->>B: cost()
    B-->>N: 120
    N-->>P: 180 (×1.5)
    P-->>C: 230 (+50)
```

```python
class BaseRide:
    def __init__(self, km):
        self.km = km

    def cost(self):
        return self.km * 12

    def describe(self):
        return f"ride {self.km} km"


class Extra:                                    # base decorator
    def __init__(self, ride):
        self.ride = ride                        # the same interface inside


class Night(Extra):
    def cost(self):
        return round(self.ride.cost() * 1.5)

    def describe(self):
        return self.ride.describe() + " + night"


class ChildSeat(Extra):
    def cost(self):
        return self.ride.cost() + 30

    def describe(self):
        return self.ride.describe() + " + seat"


class Pet(Extra):
    def cost(self):
        return self.ride.cost() + 50

    def describe(self):
        return self.ride.describe() + " + pet"


ride = Pet(Night(BaseRide(10)))                 # wrappers in any order
print(ride.describe(), "=", ride.cost())
print(ChildSeat(BaseRide(10)).cost())
```

```text
ride 10 km + night + pet = 230
150
```

**The Pythonic way:** a decorator function adds behavior to a **function**. Here it retries when an external API fails:

```python
from functools import wraps


def retry(times):
    def decorator(func):
        @wraps(func)                            # keep the name and the docstring
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except ConnectionError as error:
                    print(f"attempt {attempt}: {error}")
            raise RuntimeError("no attempts left")
        return wrapper
    return decorator


calls = iter([ConnectionError("timeout"), ConnectionError("timeout"), "7 drivers nearby"])


@retry(times=3)
def free_drivers():
    result = next(calls)
    if isinstance(result, Exception):
        raise result
    return result


print(free_drivers(), "|", free_drivers.__name__)
```

```text
attempt 1: timeout
attempt 2: timeout
7 drivers nearby | free_drivers
```

### 5.5. Facade

| Card | |
|---|---|
| **Intent** | Give one simple entrance to a complex subsystem |
| **Task in "Smachno + Taxi"** | Placing an order involves the restaurant's stock, the payment, the kitchen, the search for a driver and the notifications. The "Order" button, the bot and the API must all do it in the same way and know nothing about the five subsystems |
| **Participants** | `Facade` (knows whom to call and in what order); the subsystem classes (they work without the facade too); the client (knows only the facade) |
| **When to use it** | several clients repeat the same sequence of calls; you need to hide the complexity of a library |
| **When not to use it** | the facade is turning into a "god object" that does everything and knows everything: split it into several |
| **The Pythonic way** | a module or a function of the service layer: `place_order(...)` (section 7, Service Layer) |

**The canonical GoF structure:**

```mermaid
classDiagram
    direction LR
    class Client
    class Facade {
        +operation()
    }
    Client --> Facade
    Facade --> SubsystemA
    Facade --> SubsystemB
    Facade --> SubsystemC
```

**In "Smachno + Taxi":**

```mermaid
sequenceDiagram
    actor C as Client
    participant F as OrderFacade
    participant S as Stock
    participant P as Payments
    participant K as Kitchen
    participant D as Drivers
    C->>F: place_order("Olena", ["borscht"], 120)
    activate F
    F->>S: reserve(["borscht"])
    F->>P: charge("Olena", 120)
    F->>K: cook(["borscht"])
    F->>D: assign()
    D-->>F: "Taras"
    F-->>C: "order accepted, your driver is Taras"
    deactivate F
```

```python
class Stock:
    def reserve(self, dishes):
        print("stock: reserved", ", ".join(dishes))


class Payments:
    def charge(self, customer, amount):
        print(f"payment: {customer} −{amount} UAH")


class Kitchen:
    def cook(self, dishes):
        print("kitchen: cooking", len(dishes), "dishes")


class Drivers:
    def assign(self):
        return "Taras"


class OrderFacade:
    def __init__(self):
        self.stock, self.payments = Stock(), Payments()
        self.kitchen, self.drivers = Kitchen(), Drivers()

    def place_order(self, customer, dishes, amount):   # one entrance
        self.stock.reserve(dishes)
        self.payments.charge(customer, amount)
        self.kitchen.cook(dishes)
        driver = self.drivers.assign()
        return f"order accepted, your driver is {driver}"


print(OrderFacade().place_order("Olena", ["borscht", "uzvar"], 155))
```

```text
stock: reserved borscht, uzvar
payment: Olena −155 UAH
kitchen: cooking 2 dishes
order accepted, your driver is Taras
```

### 5.6. Flyweight

| Card | |
|---|---|
| **Intent** | Keep millions of small objects by sharing their **common immutable state** |
| **Task in "Smachno + Taxi"** | The city map shows 100,000 ride points for one day. Each point has coordinates (unique) and a "marker type": an icon, a color and a caption (there are only 3 kinds). Storing the icon in every point wastes memory |
| **Participants** | `Flyweight` (the intrinsic, shared, **immutable** state: the marker type); `FlyweightFactory` (returns an already created flyweight by its key); `Context` (the extrinsic, unique state: coordinates + a reference to the flyweight) |
| **When to use it** | there are very many objects, and most of their state is repeated |
| **When not to use it** | there are only hundreds of objects: the savings are not worth the complexity |
| **The Pythonic way** | a caching factory (`functools.cache`), `__slots__`, tuples; Python shares small integers and interned strings in the same way |

**The canonical GoF structure:**

```mermaid
classDiagram
    direction LR
    class FlyweightFactory {
        -dict cache
        +get(key) Flyweight
    }
    class Flyweight {
        -intrinsic_state
        +operation(extrinsic_state)
    }
    class Context {
        -extrinsic_state
        -Flyweight flyweight
    }
    FlyweightFactory o-- Flyweight
    Context --> Flyweight : shared
```

**In "Smachno + Taxi"**, as an object diagram: many points, few markers (two of the three kinds are shown):

```mermaid
flowchart LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    P1["point 1<br>50.46, 30.51"] --> T["taxi : MarkerType<br>🚕 yellow"]
    P2["point 2<br>50.45, 30.52"] --> T
    P3["point 3<br>50.44, 30.50"] --> F["food : MarkerType<br>🍲 green"]
    P4["… 99,997 more points"] --> T
    P4 --> F

    class P1,P2,P3,P4 step
    class T,F success
```

```python
from dataclasses import dataclass
from functools import cache


@dataclass(frozen=True)                       # immutable, so it can be shared
class MarkerType:
    icon: str
    color: str


@cache                                        # FlyweightFactory
def marker(icon, color):
    return MarkerType(icon, color)


class Point:
    __slots__ = ("lat", "lon", "kind")        # no __dict__, less memory

    def __init__(self, lat, lon, kind):
        self.lat, self.lon, self.kind = lat, lon, kind


points = [Point(50 + i / 1e5, 30.5, marker("🚕", "yellow") if i % 3 else marker("🍲", "green"))
          for i in range(100_000)]
kinds = {id(p.kind) for p in points}
print(len(points), "points,", len(kinds), "marker objects")
print(marker("🚕", "yellow") is points[1].kind)
```

```text
100000 points, 2 marker objects
True
```

### 5.7. Proxy

| Card | |
|---|---|
| **Intent** | Put a substitute with the same interface in front of an object in order to **control access** to it |
| **Task in "Smachno + Taxi"** | Restaurant menus come from a slow partner API (one second per request). The page asks for the same menu dozens of times a minute |
| **Participants** | `Subject` (the shared interface); `RealSubject` (the real, slow service); `Proxy` (the same interface; decides whether and when to call the real one) |
| **Kinds** | **caching** (remember the answer); **virtual** (lazy initialization: create a heavy object on first use); **protection** (check permissions); **remote** (a local object that goes over the network); **logging** |
| **When to use it** | access to an object has to be limited, delayed, cached or counted, and the client should not know about it |
| **When not to use it** | `functools.cache` on a function already does the same |
| **The Pythonic way** | `@cache` / `@lru_cache`, a lazily computed property (`functools.cached_property`), `__getattr__` to delegate the whole interface |

**The canonical GoF structure:**

```mermaid
classDiagram
    direction LR
    class Subject {
        <<interface>>
        +request()
    }
    class RealSubject {
        +request()
    }
    class Proxy {
        -RealSubject real
        +request()
    }
    Client --> Subject
    Subject <|.. RealSubject
    Subject <|.. Proxy
    Proxy --> RealSubject : controls access
```

**In "Smachno + Taxi":**

```mermaid
sequenceDiagram
    participant C as Page
    participant P as CachedMenu
    participant R as PartnerMenuAPI
    C->>P: menu("Pizza Podil")
    alt not in the cache
        P->>R: menu("Pizza Podil")
        R-->>P: ["Margherita", ...]
        P->>P: save to the cache
    else in the cache
        P->>P: take from the cache
    end
    P-->>C: ["Margherita", ...]
```

```python
class PartnerMenuAPI:                            # RealSubject: slow
    def __init__(self):
        self.requests = 0

    def menu(self, restaurant):
        self.requests += 1                       # imagine a second of network time
        return {"Pizza Podil": ["Margherita", "Pepperoni"]}[restaurant]


class CachedMenu:                                # Proxy: the same interface
    def __init__(self, real):
        self.real = real
        self.cache = {}

    def menu(self, restaurant):
        if restaurant not in self.cache:
            self.cache[restaurant] = self.real.menu(restaurant)
        return self.cache[restaurant]


class GuardedMenu:                               # protection proxy
    def __init__(self, real, allowed):
        self.real, self.allowed = real, allowed

    def menu(self, restaurant):
        if restaurant not in self.allowed:
            raise PermissionError(f"{restaurant}: no contract")
        return self.real.menu(restaurant)


api = PartnerMenuAPI()
menu = CachedMenu(api)
for _ in range(50):
    menu.menu("Pizza Podil")
print("requests to the API:", api.requests)

try:
    GuardedMenu(menu, allowed={"Borscht & Co"}).menu("Pizza Podil")
except PermissionError as error:
    print("PermissionError:", error)
```

```text
requests to the API: 1
PermissionError: Pizza Podil: no contract
```

Proxies can be stacked: `GuardedMenu(CachedMenu(PartnerMenuAPI()))` first checks permissions, then looks in the cache, and only then goes to the network.

### 5.8. Comparison: wrappers that look alike

Adapter, Decorator, Proxy and Facade have the same shape: an object holds another one and forwards calls. What makes them different is their **purpose**:

| Pattern | Interface of the wrapper | Why wrap | How many objects inside | Who creates the inner object |
|---|---|---|---|---|
| **Adapter** | **different** from the wrapped object's | to make incompatible interfaces work together | one | usually passed in from outside |
| **Decorator** | **the same** | to **add** behavior; wrappers form a chain | one (in a chain, one in each) | the client, at run time |
| **Proxy** | **the same** | to **control access**: cache, permissions, laziness | one | often the proxy itself |
| **Facade** | **new and simpler** | to hide complexity | **many** (a subsystem) | the facade itself |
| **Bridge** | — | to separate two axes of change | one (the implementation) | passed in from outside |
| **Composite** | the same as the children's | to work with a tree in a uniform way | many (the children) | the client builds the tree |

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    Q1{"wrapping<br>several classes?"}
    Q2{"does the interface<br>change?"}
    Q3{"adding behavior<br>or controlling access?"}
    FA["Facade"]
    AD["Adapter"]
    DE["Decorator"]
    PR["Proxy"]
    Q1 -- yes --> FA
    Q1 -- no --> Q2
    Q2 -- yes --> AD
    Q2 -- no --> Q3
    Q3 -- adding --> DE
    Q3 -- controlling --> PR

    class Q1,Q2,Q3 decision
    class FA,AD,DE,PR success
```

---

## 6. Behavioral patterns

**The shared idea:** divide the **responsibilities** between objects and organize their **communication** so that the participants know as little as possible about each other. This section has the most sequence and state diagrams: you see behavior over time, not in the structure.

### 6.1. Chain of Responsibility

| Card | |
|---|---|
| **Intent** | Pass a request along a chain of handlers; each one decides for itself whether to process it, reject it or pass it on |
| **Task in "Smachno + Taxi"** | Before an order is accepted: is the restaurant open? is the address in the delivery zone? did the payment go through? Checks get added and change places |
| **Participants** | `Handler` (the interface `handle(request)` + a reference to the next one); `ConcreteHandler` (one check); the client (knows only the first handler) |
| **When to use** | several independent processing steps whose order and set change: validation, middleware in Django/FastAPI, logging filters |
| **When not to use** | there are two steps and they do not change: plain `if` statements are enough |
| **Pythonic** | a list of functions and a loop; the first one that returns an error stops the chain |
| **Layer** | adapters (middleware) and use cases (validation) |

**The canonical GoF structure:**

```mermaid
classDiagram
    direction LR
    class Handler {
        <<abstract>>
        -Handler next
        +set_next(handler) Handler
        +handle(request)
    }
    Client --> Handler
    Handler --> Handler : next
    Handler <|-- ConcreteHandlerA
    Handler <|-- ConcreteHandlerB
```

**In "Smachno + Taxi":**

```mermaid
flowchart LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    R["order"] --> H1{"restaurant<br>open?"}
    H1 -- yes --> H2{"address<br>in the zone?"}
    H2 -- yes --> H3{"payment<br>went through?"}
    H3 -- yes --> OK["accepted"]
    H1 -- no --> X["rejected"]
    H2 -- no --> X
    H3 -- no --> X

    class R step
    class H1,H2,H3 decision
    class OK success
    class X error
```

```python
class Check:
    def __init__(self):
        self.next = None

    def then(self, handler):                  # build the chain: a.then(b).then(c)
        self.next = handler
        return handler

    def handle(self, order):
        problem = self.check(order)
        if problem:
            return f"rejected: {problem}"
        return self.next.handle(order) if self.next else "accepted"


class RestaurantOpen(Check):
    def check(self, order):
        return None if 10 <= order["hour"] < 22 else "the restaurant is closed"


class InZone(Check):
    def check(self, order):
        return None if order["km"] <= 15 else "the address is outside the zone"


class Paid(Check):
    def check(self, order):
        return None if order["paid"] else "the payment did not go through"


chain = RestaurantOpen()
chain.then(InZone()).then(Paid())

print(chain.handle({"hour": 13, "km": 4, "paid": True}))
print(chain.handle({"hour": 23, "km": 4, "paid": True}))
print(chain.handle({"hour": 13, "km": 30, "paid": False}))
```

```text
accepted
rejected: the restaurant is closed
rejected: the address is outside the zone
```

**Pythonic**: a list of functions:

```python
CHECKS = [
    lambda o: None if 10 <= o["hour"] < 22 else "the restaurant is closed",
    lambda o: None if o["km"] <= 15 else "the address is outside the zone",
]


def accept(order):
    for check in CHECKS:
        if problem := check(order):
            return f"rejected: {problem}"
    return "accepted"


print(accept({"hour": 13, "km": 30}))
```

```text
rejected: the address is outside the zone
```

### 6.2. Command

| Card | |
|---|---|
| **Intent** | Turn an action into an object: you can store it, put it in a queue, write it to a log, undo it |
| **Task in "Smachno + Taxi"** | A dispatcher changes an order (adds a dish, changes the address) and wants an "Undo the last action" button; every action must get into the log |
| **Participants** | `Command` (`execute()`, `undo()`); `ConcreteCommand` (knows the receiver and the parameters); `Receiver` (the order: the object that really changes); `Invoker` (the history: runs commands and remembers them) |
| **When to use** | undo/redo; task queues (a Celery task is a command); a log of operations; macros; buttons and menu items with the same action |
| **When not to use** | the action is simply called right away and is not stored anywhere |
| **Pythonic** | `functools.partial` or a closure is already a command without `undo`; for undo, use a class or a pair of functions |
| **Layer** | use cases (a command = "what the user wants"), queues in the adapters |

**The canonical GoF structure:**

```mermaid
classDiagram
    direction LR
    class Command {
        <<interface>>
        +execute()
        +undo()
    }
    class ConcreteCommand {
        -Receiver receiver
        -params
        +execute()
        +undo()
    }
    class Invoker {
        -list history
        +run(command)
        +undo_last()
    }
    Client ..> ConcreteCommand : creates
    Invoker o-- Command
    Command <|.. ConcreteCommand
    ConcreteCommand --> Receiver
```

**In "Smachno + Taxi":**

```mermaid
sequenceDiagram
    actor D as Dispatcher
    participant H as History
    participant C as AddDish
    participant O as Order
    D->>H: run(AddDish(order, "uzvar"))
    H->>C: execute()
    C->>O: items.append("uzvar")
    H->>H: history.append(command)
    D->>H: undo_last()
    H->>C: undo()
    C->>O: items.remove("uzvar")
```

```python
class Order:                                       # Receiver
    def __init__(self):
        self.items, self.address = ["borscht"], "5 Khoryva St"


class AddDish:
    def __init__(self, order, dish):
        self.order, self.dish = order, dish

    def execute(self):
        self.order.items.append(self.dish)

    def undo(self):
        self.order.items.remove(self.dish)

    def __str__(self):
        return f"add {self.dish}"


class ChangeAddress:
    def __init__(self, order, address):
        self.order, self.address, self.old = order, address, None

    def execute(self):
        self.old, self.order.address = self.order.address, self.address

    def undo(self):
        self.order.address = self.old

    def __str__(self):
        return f"address → {self.address}"


class History:                                     # Invoker
    def __init__(self):
        self.done = []

    def run(self, command):
        command.execute()
        self.done.append(command)
        print("log:", command)

    def undo_last(self):
        command = self.done.pop()
        command.undo()
        print("undone:", command)


order, history = Order(), History()
history.run(AddDish(order, "uzvar"))
history.run(ChangeAddress(order, "12 Obolonska St"))
print(order.items, order.address)
history.undo_last()
history.undo_last()
print(order.items, order.address)
```

```text
log: add uzvar
log: address → 12 Obolonska St
['borscht', 'uzvar'] 12 Obolonska St
undone: address → 12 Obolonska St
undone: add uzvar
['borscht'] 5 Khoryva St
```

**Pythonic**: a command without undo is just an object you can call. A task queue stores "postponed actions":

```python
from functools import partial


def notify(customer, text):
    print(f"{customer}: {text}")


queue = [partial(notify, "Olena", "the courier has left"),
         lambda: notify("Taras", "new order")]
for command in queue:                     # the runner does not know what is inside
    command()
```

```text
Olena: the courier has left
Taras: new order
```

### 6.3. Interpreter

| Card | |
|---|---|
| **Intent** | Describe the grammar of a small language with classes, and evaluate sentences of this language by walking a tree |
| **Task in "Smachno + Taxi"** | The marketing team writes the conditions of promotions itself: `night and (total > 500 or vip)`. We do not want to change the code for every promotion |
| **Participants** | `Expression` (the interface `evaluate(context)`); `TerminalExpression` (a leaf: a variable or a number); `NonterminalExpression` (`And`, `Or`, `Greater`: they contain other expressions); `Context` (the values of the variables) |
| **When to use** | a small, stable language: discount rules, search filters, spreadsheet formulas, queries |
| **When not to use** | the grammar is large: take a parser generator (`lark`) or a ready language (JSON rules, SQL) |
| **Pythonic** | the `ast` module already does this for Python; an expression tree is a Composite with an `evaluate` method |
| **Layer** | entities (rules) |

**The canonical GoF structure:**

```mermaid
classDiagram
    direction LR
    class Expression {
        <<interface>>
        +evaluate(context)
    }
    class TerminalExpression {
        +evaluate(context)
    }
    class NonterminalExpression {
        -list~Expression~ parts
        +evaluate(context)
    }
    Client ..> Context
    Client --> Expression
    Expression <|.. TerminalExpression
    Expression <|.. NonterminalExpression
    NonterminalExpression o-- Expression
```

The tree of the expression `night and (total > 500 or vip)`:

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    A["And"] --> N["Var night"]
    A --> O["Or"]
    O --> G["Greater"]
    O --> V["Var vip"]
    G --> S["Var total"]
    G --> C["Const 500"]

    class A,O,G decision
    class N,V,S,C success
```

```python
class Var:
    def __init__(self, name):
        self.name = name

    def evaluate(self, ctx):
        return ctx[self.name]


class Const:
    def __init__(self, value):
        self.value = value

    def evaluate(self, ctx):
        return self.value


class Greater:
    def __init__(self, left, right):
        self.left, self.right = left, right

    def evaluate(self, ctx):
        return self.left.evaluate(ctx) > self.right.evaluate(ctx)


class And:
    def __init__(self, *parts):
        self.parts = parts

    def evaluate(self, ctx):
        return all(p.evaluate(ctx) for p in self.parts)


class Or:
    def __init__(self, *parts):
        self.parts = parts

    def evaluate(self, ctx):
        return any(p.evaluate(ctx) for p in self.parts)


def parse(text):                          # a tiny parser: "a and b", "a or b", "x > n"
    if " and " in text:
        return And(*(parse(p) for p in text.split(" and ")))
    if " or " in text:
        return Or(*(parse(p) for p in text.split(" or ")))
    if " > " in text:
        left, right = text.split(" > ")
        return Greater(Var(left), Const(int(right)))
    return Var(text)


# unlike in Python, "or" binds tighter here: night and (total > 500 or vip)
rule = parse("night and total > 500 or vip")
for ctx in ({"night": True, "total": 620, "vip": False},
            {"night": True, "total": 200, "vip": True},
            {"night": False, "total": 900, "vip": True}):
    print(ctx, "→", rule.evaluate(ctx))
```

```text
{'night': True, 'total': 620, 'vip': False} → True
{'night': True, 'total': 200, 'vip': True} → True
{'night': False, 'total': 900, 'vip': True} → False
```

### 6.4. Iterator

| Card | |
|---|---|
| **Intent** | Give access to the items of a collection one after another, without showing how it is built inside |
| **Task in "Smachno + Taxi"** | The queue of drivers is stored as a dictionary "district → list". The dispatch office just needs to "go through all the free drivers one by one" |
| **Participants** | `Aggregate` (the collection, `__iter__`); `Iterator` (`__next__`, remembers the position); the client (a `for` loop) |
| **When to use** | your own collection with a complex structure; lazy reading of large data (files, API pages) |
| **When not to use** | the built-in `list`, `dict` and `set` are already iterable |
| **Pythonic** | **built into the language**: `for`, `__iter__`/`__next__`, generators with `yield` |
| **Layer** | any |

```mermaid
classDiagram
    direction LR
    class Iterable {
        <<interface>>
        +__iter__() Iterator
    }
    class Iterator {
        <<interface>>
        +__next__()
        +__iter__() Iterator
    }
    class DriverPool {
        -dict by_district
        +__iter__() Iterator
    }
    class DriverIterator {
        -list queue
        -int position
        +__next__() str
    }
    Iterable <|.. DriverPool
    Iterator <|.. DriverIterator
    DriverPool ..> DriverIterator : creates
```

```python
class DriverIterator:                          # the classic form
    def __init__(self, drivers):
        self.drivers, self.position = drivers, 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.position >= len(self.drivers):
            raise StopIteration
        driver = self.drivers[self.position]
        self.position += 1
        return driver


class DriverPool:
    def __init__(self):
        self.by_district = {"Podil": ["Taras"], "Obolon": ["Maria", "Oleksii"]}

    def __iter__(self):
        return DriverIterator([d for ds in self.by_district.values() for d in ds])


class LazyDriverPool(DriverPool):              # the Pythonic form: a generator
    def __iter__(self):
        for district, drivers in self.by_district.items():
            for driver in drivers:
                yield f"{driver} ({district})"


print(list(DriverPool()))
for driver in LazyDriverPool():
    print(driver)
```

```text
['Taras', 'Maria', 'Oleksii']
Taras (Podil)
Maria (Obolon)
Oleksii (Obolon)
```

### 6.5. Mediator

| Card | |
|---|---|
| **Intent** | Instead of calling each other directly ("everyone with everyone"), objects communicate through one coordinator |
| **Task in "Smachno + Taxi"** | The customer, the restaurant, the driver and the support team must react to each other's actions. If everyone knows everyone, 4 participants give 12 links, and a new participant breaks all of them |
| **Participants** | `Mediator` (the dispatch office: knows everyone and decides what to pass to whom); `Colleague` (a participant: knows only the mediator) |
| **When to use** | many objects with tangled calls to each other: a form whose fields depend on one another; a chat room; a dispatch office |
| **When not to use** | the mediator grows into a "god object": split it or move to events (Observer, Message Bus) |
| **Pythonic** | the same; often the mediator is a use case or a message bus |
| **Layer** | use cases |

A **communication** diagram (UML communication diagram) shows how the number of links goes down:

```mermaid
flowchart LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    subgraph BEFORE ["without a mediator"]
        K1["Customer"] <--> R1["Restaurant"]
        K1 <--> D1["Driver"]
        R1 <--> D1
        K1 <--> S1["Support"]
        R1 <--> S1
        D1 <--> S1
    end
    subgraph AFTER ["with a mediator"]
        M["Dispatch office"]
        K2["Customer"] <--> M
        R2["Restaurant"] <--> M
        D2["Driver"] <--> M
        S2["Support"] <--> M
    end
    BEFORE ~~~ AFTER

    class K1,R1,D1,S1 error
    class M warning
    class K2,R2,D2,S2 success
```

```mermaid
classDiagram
    direction LR
    class Dispatch {
        +register(participant)
        +notify(sender, event)
    }
    class Participant {
        +str name
        -Dispatch dispatch
        +receive(event)
    }
    Dispatch o-- "1..*" Participant
    Participant --> Dispatch
    Participant <|-- Restaurant
    Participant <|-- Driver
    Participant <|-- Customer
```

```python
class Dispatch:                                   # Mediator
    def __init__(self):
        self.parties = {}

    def register(self, party):
        self.parties[party.role] = party
        party.dispatch = self

    def notify(self, sender, event):              # all the logic of the links is here
        if event == "order":
            self.parties["restaurant"].receive("cook")
        elif event == "ready":
            self.parties["driver"].receive("pick up from the restaurant")
        elif event == "delivered":
            self.parties["customer"].receive("rate the ride")


class Party:                                      # Colleague
    def __init__(self, role):
        self.role, self.dispatch = role, None

    def send(self, event):
        print(f"{self.role} → dispatch office: {event}")
        self.dispatch.notify(self, event)

    def receive(self, event):
        print(f"   dispatch office → {self.role}: {event}")


dispatch = Dispatch()
customer, restaurant, driver = Party("customer"), Party("restaurant"), Party("driver")
for party in (customer, restaurant, driver):
    dispatch.register(party)

customer.send("order")
restaurant.send("ready")
driver.send("delivered")
```

```text
customer → dispatch office: order
   dispatch office → restaurant: cook
restaurant → dispatch office: ready
   dispatch office → driver: pick up from the restaurant
driver → dispatch office: delivered
   dispatch office → customer: rate the ride
```

The participants do not know about each other, only about the dispatch office. A new participant (the support team) changes only `Dispatch`.

### 6.6. Memento

| Card | |
|---|---|
| **Intent** | Save the state of an object so that you can restore it later, without exposing its internal fields |
| **Task in "Smachno + Taxi"** | A customer fills a cart and then "goes back": the cart must return to how it looked before. The history code should not know how the cart is built |
| **Participants** | `Originator` (the cart: creates a snapshot and restores itself from it); `Memento` (an immutable snapshot of the state); `Caretaker` (the history: keeps the snapshots but does not look inside) |
| **When to use** | undo without commands; drafts; rollback after an error (a transaction in memory); save points |
| **When not to use** | the state is huge: store the changes (Command), not full copies |
| **Pythonic** | a snapshot is a `@dataclass(frozen=True)` or a tuple; `copy.deepcopy` for a complex state |
| **Layer** | entities |

```mermaid
classDiagram
    direction LR
    class Cart {
        -list _items
        +add(dish)
        +save() Snapshot
        +restore(snapshot)
    }
    class Snapshot {
        <<frozen>>
        +tuple items
    }
    class CartHistory {
        -list~Snapshot~ stack
        +backup()
        +undo()
    }
    Cart ..> Snapshot : creates
    CartHistory o-- Snapshot : stores, does not read
    CartHistory --> Cart
```

```mermaid
stateDiagram-v2
    direction LR
    s0: [] empty
    s1: [borscht]
    s2: [borscht, uzvar]
    s0 --> s1 : backup, add borscht
    s1 --> s2 : backup, add uzvar
    s2 --> s1 : undo
    s1 --> s0 : undo
```

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Snapshot:                              # Memento: immutable
    items: tuple


class Cart:                                  # Originator
    def __init__(self):
        self._items = []

    def add(self, dish):
        self._items.append(dish)

    def save(self):
        return Snapshot(tuple(self._items))

    def restore(self, snapshot):
        self._items = list(snapshot.items)

    def __str__(self):
        return str(self._items)


class CartHistory:                           # Caretaker: does not know what a snapshot holds
    def __init__(self, cart):
        self.cart, self.stack = cart, []

    def backup(self):
        self.stack.append(self.cart.save())

    def undo(self):
        if self.stack:
            self.cart.restore(self.stack.pop())


cart = Cart()
history = CartHistory(cart)
for dish in ("borscht", "uzvar", "pampushky"):
    history.backup()
    cart.add(dish)
print(cart)
history.undo()
history.undo()
print(cart)
```

```text
['borscht', 'uzvar', 'pampushky']
['borscht']
```

**Command or Memento for undo?** Command remembers the *action* and knows how to reverse it. This saves memory, but every command must know its own `undo`. Memento remembers the *whole state*. This is simple and reliable, but it takes more memory.

### 6.7. Observer

| Card | |
|---|---|
| **Intent** | A "one to many" link: when one object (the publisher) changes, all its subscribers are notified automatically |
| **Task in "Smachno + Taxi"** | The status of an order changed to "on the way". We need to show it to the customer in the app, send an SMS, update the restaurant's board and record it in analytics. The order should not know about any of them |
| **Participants** | `Subject` / publisher (the list of subscribers, `attach`, `detach`, `notify`); `Observer` / subscriber (`update`); concrete publishers and subscribers |
| **When to use** | one event, many independent reactions, and the list of reactions changes; a UI that updates when the model changes; domain events |
| **When not to use** | there is one permanent reaction: just call it; chains of notifications where it is hard to see who changed what |
| **Pythonic** | a list of callback functions; Django signals (`post_save`); Message Bus (section 7) |
| **Layer** | entities produce events, adapters subscribe |

**The canonical GoF structure:**

```mermaid
classDiagram
    direction LR
    class Subject {
        -list~Observer~ observers
        +attach(observer)
        +detach(observer)
        +notify()
    }
    class Observer {
        <<interface>>
        +update(subject)
    }
    class ConcreteSubject {
        -state
        +get_state()
    }
    Subject <|-- ConcreteSubject
    Subject o-- "0..*" Observer
    Observer <|.. ConcreteObserverA
    Observer <|.. ConcreteObserverB
    ConcreteObserverA ..> ConcreteSubject : reads the state
```

**In "Smachno + Taxi":**

```mermaid
sequenceDiagram
    participant O as Order
    participant A as AppScreen
    participant S as SmsAlert
    participant B as Analytics
    Note over O: status = "on the way"
    O->>O: notify()
    loop every subscriber
        O->>A: update(order)
        A->>O: order.status
        O->>S: update(order)
        O->>B: update(order)
    end
```

**The classic OOP form**, with an interface and the **pull model** (a subscriber gets a reference to the publisher and reads what it needs):

```python
from abc import ABC, abstractmethod


class Observer(ABC):
    @abstractmethod
    def update(self, order): ...


class Subject:
    def __init__(self):
        self._observers = []

    def attach(self, observer):
        if observer not in self._observers:
            self._observers.append(observer)

    def detach(self, observer):
        if observer in self._observers:
            self._observers.remove(observer)

    def notify(self):
        for observer in self._observers:
            observer.update(self)


class Order(Subject):
    def __init__(self, customer):
        super().__init__()
        self.customer, self._status = customer, "new"

    @property
    def status(self):
        return self._status

    def set_status(self, status):
        self._status = status                # first update the state…
        self.notify()                        # …then notify


class AppScreen(Observer):
    def update(self, order):
        print(f"[app] {order.customer}: {order.status}")


class SmsAlert(Observer):
    def update(self, order):
        if order.status == "on the way":     # reacts only to its own case
            print(f"[sms] {order.customer}, the courier is on the way!")


order = Order("Olena")
screen, sms = AppScreen(), SmsAlert()
order.attach(screen)
order.attach(sms)
order.set_status("cooking")
order.set_status("on the way")
order.detach(sms)
order.set_status("delivered")
```

```text
[app] Olena: cooking
[app] Olena: on the way
[sms] Olena, the courier is on the way!
[app] Olena: delivered
```

**The Pythonic form**: subscribers are plain functions, events have names, and the data is passed as arguments (the **push model**):

```python
from collections import defaultdict
from typing import Callable

Handler = Callable[..., None]


class Events:
    def __init__(self):
        self._handlers: dict[str, list[Handler]] = defaultdict(list)

    def on(self, event, handler=None):
        if handler is None:                      # lets you write @events.on("...")
            return lambda func: self.on(event, func)
        self._handlers[event].append(handler)
        return handler

    def off(self, event, handler):
        self._handlers[event].remove(handler)

    def emit(self, event, **data):
        for handler in self._handlers[event]:
            handler(**data)


events = Events()


@events.on("order_shipped")
def to_app(customer, driver):
    print(f"[app] {customer}: {driver} is bringing the order")


@events.on("order_shipped")
def to_analytics(customer, driver):
    print(f"[analytics] +1 ride for driver {driver}")


events.emit("order_shipped", customer="Olena", driver="Taras")
events.off("order_shipped", to_analytics)
events.emit("order_shipped", customer="Marko", driver="Maria")
```

```text
[app] Olena: Taras is bringing the order
[analytics] +1 ride for driver Taras
[app] Marko: Maria is bringing the order
```

#### Three important details

**1. Push or pull.**

| Model | What the publisher passes | Plus | Minus |
|---|---|---|---|
| **Push** | all the event data as arguments: `emit("shipped", customer=..., driver=...)` | the subscriber does not know the publisher | a new field → the signature of every subscriber changes |
| **Pull** | only a reference to itself: `update(self)` | the subscriber takes only what it needs | the subscriber depends on the publisher's interface |

**2. Forgotten subscribers.** The publisher keeps its subscribers in a list, so the garbage collector will not delete them, even when the rest of the program has forgotten about them. This is a memory leak. The `weakref` module holds **weak references**, which do not prevent deletion:

```python
import gc
import weakref


class Screen:
    def update(self, status):
        print("screen:", status)


strong, weak = [], weakref.WeakSet()
screen1, screen2 = Screen(), Screen()
strong.append(screen1)
weak.add(screen2)

del screen1, screen2                       # the screens were closed
gc.collect()
print("a plain list holds:", len(strong))
print("WeakSet holds:", len(weak))
```

```text
a plain list holds: 1
WeakSet holds: 0
```

**3. Consistent state.** Call `notify()` **after** the state is fully updated (as in `set_status` above). If you notify in the middle of a change, a subscriber will read a half-updated object.

### 6.8. State

| Card | |
|---|---|
| **Intent** | An object changes its behavior together with its state, as if its class changed |
| **Task in "Smachno + Taxi"** | An order (the state diagram from section 2.5): `cancel()` is free in the state "new", has a fee in "cooking" and is forbidden in "on the way". Every method has an `if status == ...` with five branches |
| **Participants** | `Context` (the order: holds the current state and delegates to it); `State` (the interface of the actions); `ConcreteState` (the behavior in one state + the decision where to go next) |
| **When to use** | many methods with the same `if/elif` on the status; a life cycle with clear transitions |
| **When not to use** | there are 2–3 states and the behavior is almost the same: a dictionary of allowed transitions is simpler |
| **Pythonic** | a dictionary `{(state, event): new_state}` or an `Enum`; the `transitions` library |
| **Layer** | entities |

**The canonical GoF structure:**

```mermaid
classDiagram
    direction LR
    class Context {
        -State state
        +request()
        +transition_to(state)
    }
    class State {
        <<interface>>
        +handle(context)
    }
    Context o-- State
    State <|.. ConcreteStateA
    State <|.. ConcreteStateB
    ConcreteStateA ..> ConcreteStateB : transition
```

**In "Smachno + Taxi":**

```mermaid
stateDiagram-v2
    [*] --> New
    New --> Cooking : next()
    New --> Cancelled : cancel() free
    Cooking --> OnTheWay : next()
    Cooking --> Cancelled : cancel() 50% fee
    OnTheWay --> Delivered : next()
    OnTheWay --> OnTheWay : cancel() forbidden
    Delivered --> [*]
    Cancelled --> [*]
```

```python
class State:
    name = "?"

    def next(self, order):
        raise ValueError(f'there is no next step after "{self.name}"')

    def cancel(self, order):
        raise ValueError(f'cannot cancel in the state "{self.name}"')


class New(State):
    name = "new"

    def next(self, order):
        order.state = Cooking()

    def cancel(self, order):
        order.state = Cancelled()
        return 0


class Cooking(State):
    name = "cooking"

    def next(self, order):
        order.state = OnTheWay()

    def cancel(self, order):
        order.state = Cancelled()
        return order.total // 2


class OnTheWay(State):
    name = "on the way"

    def next(self, order):
        order.state = Delivered()


class Delivered(State):
    name = "delivered"


class Cancelled(State):
    name = "canceled"


class Order:                                 # Context: not a single if on the status
    def __init__(self, total):
        self.total, self.state = total, New()

    def next(self):
        self.state.next(self)

    def cancel(self):
        fee = self.state.cancel(self)
        return f"canceled, fee {fee} UAH"


a = Order(300)
a.next()
print(a.state.name, "|", a.cancel())

b = Order(300)
b.next()
b.next()
try:
    b.cancel()
except ValueError as error:
    print("ValueError:", error)
```

```text
cooking | canceled, fee 150 UAH
ValueError: cannot cancel in the state "on the way"
```

**Pythonic**: for simple rules, a table of transitions is enough:

```python
TRANSITIONS = {("new", "next"): "cooking", ("new", "cancel"): "canceled",
               ("cooking", "next"): "on the way", ("cooking", "cancel"): "canceled",
               ("on the way", "next"): "delivered"}


def move(status, event):
    try:
        return TRANSITIONS[(status, event)]
    except KeyError:
        raise ValueError(f'{event} is forbidden in the state "{status}"') from None


print(move("new", "next"))
try:
    move("on the way", "cancel")
except ValueError as error:
    print("ValueError:", error)
```

```text
cooking
ValueError: cancel is forbidden in the state "on the way"
```

### 6.9. Strategy

| Card | |
|---|---|
| **Intent** | A family of interchangeable algorithms behind one interface; the algorithm is chosen and replaced while the program runs |
| **Task in "Smachno + Taxi"** | The same task as in section 0: the delivery price by distance, a fixed one for partners, one with a night surcharge. A new tariff should not touch the order code |
| **Participants** | `Context` (the order: holds a strategy and delegates the calculation to it); `Strategy` (the interface `cost(km)`); `ConcreteStrategy` (a tariff) |
| **When to use** | several versions of one algorithm, chosen by a setting or by data; an `if/elif` that chooses a formula |
| **When not to use** | there is only one version: do not invent an interface in advance |
| **Pythonic** | **a function as an argument**: `key=` in `sorted`, `min`, `max` is a Strategy |
| **Layer** | entities (rules) |

**State or Strategy?** The structure is the same: the context delegates to an object. But **the client chooses the strategy**, and a strategy does not know about the others, while **a state changes itself** (`order.state = Cooking()`) and knows where to go next.

**The canonical GoF structure:**

```mermaid
classDiagram
    direction LR
    class Context {
        -Strategy strategy
        +set_strategy(strategy)
        +do_work()
    }
    class Strategy {
        <<interface>>
        +execute(data)
    }
    Client ..> Context
    Client ..> ConcreteStrategyA : chooses
    Context o-- Strategy
    Strategy <|.. ConcreteStrategyA
    Strategy <|.. ConcreteStrategyB
```

**In "Smachno + Taxi"**, classes and functions side by side:

```python
from typing import Protocol, Callable


class Tariff(Protocol):
    def cost(self, km: float) -> int: ...


class PerKm:
    def cost(self, km):
        return round(km * 12)


class Partner:
    def cost(self, km):
        return 40


class Night:
    def __init__(self, base: Tariff):         # a strategy can wrap another one
        self.base = base

    def cost(self, km):
        return round(self.base.cost(km) * 1.5)


class Delivery:
    def __init__(self, km, tariff: Tariff):
        self.km, self.tariff = km, tariff

    def price(self):
        return self.tariff.cost(self.km)


for tariff in (PerKm(), Partner(), Night(PerKm())):
    print(type(tariff).__name__, Delivery(7.5, tariff).price())

# Pythonic: a strategy = a function
Rule = Callable[[float], int]
weekend: Rule = lambda km: round(km * 10)
print("weekend", weekend(7.5))

drivers = [("Taras", 4.9, 3.1), ("Maria", 4.7, 1.2), ("Oleksii", 5.0, 6.0)]
print(min(drivers, key=lambda d: d[2])[0])      # the "nearest" strategy
print(max(drivers, key=lambda d: d[1])[0])      # the "best rating" strategy
```

```text
PerKm 90
Partner 40
Night 135
weekend 75
Maria
Oleksii
```

### 6.10. Template Method

| Card | |
|---|---|
| **Intent** | The base class sets the **skeleton of an algorithm**, and subclasses override separate steps without changing their order |
| **Task in "Smachno + Taxi"** | Daily reports for restaurants and for drivers: both "load → calculate → format → send", and only the data and the format differ |
| **Participants** | `AbstractClass` (the template method with the order of the steps; abstract steps; optional "hooks" with default behavior); `ConcreteClass` (implements the steps) |
| **When to use** | several algorithms with the same sequence and different details; frameworks (Django `View.dispatch` → `get`/`post`, `unittest.TestCase` → `setUp`/`test_*`/`tearDown`) |
| **When not to use** | the steps differ a lot: a composition of strategies is more flexible |
| **Pythonic** | a skeleton function that takes the steps as functions; context managers (`with`) are the template "prepare → act → clean up" |
| **Layer** | use cases, frameworks |

The Hollywood principle: **"don't call us, we'll call you"**. The subclass does not call the base class; the base class calls the steps of the subclass.

```mermaid
classDiagram
    direction LR
    class DailyReport {
        <<abstract>>
        +run() str
        +load()* list
        +summarize(rows)* str
        +header() str
    }
    class RestaurantReport {
        +load() list
        +summarize(rows) str
    }
    class DriverReport {
        +load() list
        +summarize(rows) str
        +header() str
    }
    DailyReport <|-- RestaurantReport
    DailyReport <|-- DriverReport
```

```mermaid
flowchart LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    R["run()<br>the order never changes"] --> L["load()<br>subclass"]
    L --> S["summarize()<br>subclass"]
    S --> H["header()<br>hook"]
    H --> OUT["report"]

    class R warning
    class L,S step
    class H decision
    class OUT success
```

```python
from abc import ABC, abstractmethod


class DailyReport(ABC):
    def run(self):                               # the template method: do not override it
        rows = self.load()
        return f"{self.header()}\n{self.summarize(rows)}"

    @abstractmethod
    def load(self): ...

    @abstractmethod
    def summarize(self, rows): ...

    def header(self):                            # a hook: it has default behavior
        return "=== Daily report ==="


class RestaurantReport(DailyReport):
    def load(self):
        return [("borscht", 14), ("varenyky", 9)]

    def summarize(self, rows):
        return ", ".join(f"{dish}: {n}" for dish, n in rows)


class DriverReport(DailyReport):
    def load(self):
        return [("Taras", 11), ("Maria", 15)]

    def summarize(self, rows):
        best = max(rows, key=lambda r: r[1])
        return f"most rides: {best[0]} ({best[1]})"

    def header(self):
        return "=== Drivers ==="


print(RestaurantReport().run())
print(DriverReport().run())
```

```text
=== Daily report ===
borscht: 14, varenyky: 9
=== Drivers ===
most rides: Maria (15)
```

### 6.11. Visitor

| Card | |
|---|---|
| **Intent** | Add new **operations** over a structure of objects without changing the classes of these objects |
| **Task in "Smachno + Taxi"** | Order lines come in three kinds: a dish, a drink, a delivery. Accounting needs the tax, the kitchen needs the cooking time, analytics needs the calories. Every new operation is a new method in all three classes |
| **Participants** | `Visitor` (a method for each kind of element: `visit_dish`, `visit_drink`…); `ConcreteVisitor` (one operation); `Element` (`accept(visitor)` → calls "its own" method of the visitor: **double dispatch**) |
| **When to use** | the hierarchy of elements is stable, but there are many operations over it and new ones get added: compilers (walking an AST), export to different formats, reports |
| **When not to use** | new kinds of elements appear often: each one will make you change all the visitors (this is the other side of Visitor) |
| **Pythonic** | `functools.singledispatch` or `match`/`case` on the type, without `accept` in the classes |
| **Layer** | entities, adapters (export) |

```mermaid
classDiagram
    direction LR
    class Visitor {
        <<interface>>
        +visit_dish(dish)
        +visit_drink(drink)
    }
    class Element {
        <<interface>>
        +accept(visitor)
    }
    Visitor <|.. TaxVisitor
    Visitor <|.. CookTimeVisitor
    Element <|.. Dish
    Element <|.. Drink
    Dish ..> Visitor : visitor.visit_dish(self)
    Drink ..> Visitor : visitor.visit_drink(self)
```

```mermaid
sequenceDiagram
    participant C as Client
    participant D as Dish
    participant V as TaxVisitor
    C->>D: accept(tax)
    D->>V: visit_dish(self)
    V-->>D: 24
    D-->>C: 24
```

```python
from dataclasses import dataclass
from functools import singledispatch


@dataclass
class Dish:
    name: str
    price: int

    def accept(self, visitor):
        return visitor.visit_dish(self)


@dataclass
class Drink:
    name: str
    price: int
    alcohol: bool = False

    def accept(self, visitor):
        return visitor.visit_drink(self)


class TaxVisitor:                              # operation 1: a separate class
    def visit_dish(self, dish):
        return round(dish.price * 0.2)

    def visit_drink(self, drink):
        return round(drink.price * (0.5 if drink.alcohol else 0.2))


class CookTimeVisitor:                         # operation 2: no changes in Dish/Drink
    def visit_dish(self, dish):
        return 15

    def visit_drink(self, drink):
        return 2


items = [Dish("borscht", 120), Drink("uzvar", 35), Drink("beer", 80, alcohol=True)]
print("tax:", sum(i.accept(TaxVisitor()) for i in items))
print("kitchen, min:", max(i.accept(CookTimeVisitor()) for i in items))


@singledispatch                                # Pythonic: an operation as a function
def label(item):
    raise TypeError(type(item).__name__)


@label.register
def _(item: Dish):
    return f"🍲 {item.name}"


@label.register
def _(item: Drink):
    return f"{'🍺' if item.alcohol else '🥤'} {item.name}"


print([label(i) for i in items])
```

```text
tax: 71
kitchen, min: 15
['🍲 borscht', '🥤 uzvar', '🍺 beer']
```

### 6.12. Behavioral patterns side by side

| Pattern | In one sentence | Similar to | Difference |
|---|---|---|---|
| **Chain of Responsibility** | pass it on if it is not yours | Decorator | a chain can stop; a decorator always passes the call on |
| **Command** | an action as an object | Strategy | a command is *what* to do (and undo); a strategy is *how* to calculate |
| **Interpreter** | a grammar as a tree of classes | Composite | the same Composite, but its goal is to evaluate a language |
| **Iterator** | going through items without knowing the structure | — | built into Python |
| **Mediator** | everyone talks through one object | Observer, Facade | a mediator *coordinates* in both directions; a facade only simplifies the entrance |
| **Memento** | a snapshot of the state for a rollback | Command | stores the state, not the action |
| **Observer** | notify all the subscribers | Mediator | the publisher does not know who will do what |
| **State** | the behavior depends on the state | Strategy | a state changes itself |
| **Strategy** | an interchangeable algorithm | State, Template Method | composition instead of inheritance (Template) |
| **Template Method** | the skeleton is in the parent, the steps are in the children | Strategy | inheritance; the steps change, not the whole algorithm |
| **Visitor** | a new operation without changing the classes | — | adding an operation is easy, adding a new kind of element is hard |

---

## 7. Architecture patterns: what clean architecture looks like in Python code

Section 1 drew the circles. This section has the patterns that fill these circles in Python. The main source is *Architecture Patterns with Python* by Harry Percival and Bob Gregory (2020, also known as "Cosmic Python"), which brings the ideas of DDD and clean architecture to Python with Flask, SQLAlchemy and pytest.

> Here you will see Layers, Service Layer, Repository, Unit of Work and DI in "Smachno + Taxi", in minimal code that you can run.

The patterns are divided into five groups:

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    A["Architecture patterns in Python"]
    G1["1 · Style and isolation<br>ports and adapters, FCIS"]
    G2["2 · Domain model<br>Entity, Value Object, Aggregate"]
    G3["3 · Data access<br>Repository, Unit of Work"]
    G4["4 · Application layer<br>Service Layer, CQRS"]
    G5["5 · Events<br>Domain Events, Message Bus, Handlers"]
    A --> G1
    A --> G2
    A --> G3
    A --> G4
    A --> G5

    class A warning
    class G1,G2,G3,G4,G5 step
```

### 7.1. Style and isolation

**Ports and adapters** (the hexagonal architecture of Alistair Cockburn, 2005) is the same idea as the clean architecture from section 1: the core declares **ports** (`abc.ABC` or `typing.Protocol`), and the outside world connects through **adapters** (a SQLAlchemy repository, a FastAPI route, a queue client).

**Functional Core, Imperative Shell** (Gary Bernhardt) is another view of the same boundary: in the center there are **pure functions** and immutable data (no `print`, no database, no clock), and all input and output is in a thin shell around them.

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Ride:
    km: float
    hour: int


def fare(ride: Ride) -> int:                    # core: a pure function
    base = 30 + ride.km * 12
    night = ride.hour >= 23 or ride.hour < 6
    return round(base * 1.5 if night else base)


def main(rows):                                 # shell: reads and prints
    for line in rows:                           # (in real life: a file, a database, HTTP)
        km, hour = line.split(";")
        print(f"{line:>8} → {fare(Ride(float(km), int(hour)))} UAH")


main(["5;14", "5;23", "12.5;9"])
assert fare(Ride(5, 14)) == 90                  # the core is tested without any fakes
```

```text
    5;14 → 90 UAH
    5;23 → 135 UAH
  12.5;9 → 180 UAH
```

### 7.2. The building blocks of DDD: Entity, Value Object, Aggregate

**DDD** (Domain-Driven Design, Eric Evans, 2003) is an approach in which the code speaks the language of the business. It has three basic blocks:

| Block | What defines identity | Mutability | In Python | In "Smachno + Taxi" |
|---|---|---|---|---|
| **Entity** | an **identifier**: two orders with the same dishes are different | changes during its life | a class with an `id`; `__eq__` by `id` | `Order`, `Driver` |
| **Value Object** | **all the attributes**: two amounts of "120 UAH" are the same | immutable; a "change" is a new object | `@dataclass(frozen=True)` | `Money`, `Address`, `Item` |
| **Aggregate** | the root entity | changes only through the root | a root class that holds the inner objects | `Order` with its items: you can add an item only through `order.add(...)` |

An **aggregate** is a consistency boundary: everything inside it changes together, in one transaction, and the root checks the rules (for example, "no more than 20 items", "a paid order does not change"). From the outside, an aggregate is loaded and saved **as a whole**, through a repository.

```mermaid
classDiagram
    direction LR
    class Order {
        <<aggregate root>>
        +str ref
        +str status
        -list~Item~ _items
        +list events
        +add(item)
        +pay()
        +total() Money
    }
    class Item {
        <<value object>>
        +str dish
        +Money price
    }
    class Money {
        <<value object>>
        +int amount
        +__add__(other) Money
    }
    Order "1" *-- "1..20" Item
    Item --> Money
```

```python
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Money:                                    # Value Object
    amount: int

    def __post_init__(self):
        if self.amount < 0:
            raise ValueError("the amount cannot be negative")

    def __add__(self, other):
        return Money(self.amount + other.amount)


@dataclass(frozen=True)
class Item:                                     # Value Object
    dish: str
    price: Money


@dataclass(eq=False)
class Order:                                    # Entity + aggregate root
    ref: str
    status: str = "new"
    _items: list = field(default_factory=list)

    MAX_ITEMS = 20

    def add(self, item):
        if self.status != "new":
            raise ValueError("a paid order cannot be changed")
        if len(self._items) >= self.MAX_ITEMS:
            raise ValueError("too many items")
        self._items.append(item)

    def pay(self):
        self.status = "paid"

    def total(self):
        return sum((i.price for i in self._items), Money(0))

    def __eq__(self, other):                    # identity is the ref
        return isinstance(other, Order) and self.ref == other.ref

    def __hash__(self):
        return hash(self.ref)


print(Money(120) == Money(120), Order("A-1") == Order("A-1"), Order("A-1") == Order("A-2"))
order = Order("A-1")
order.add(Item("borscht", Money(120)))
order.add(Item("uzvar", Money(35)))
order.pay()
print(order.total())
try:
    order.add(Item("garlic rolls", Money(40)))
except ValueError as error:
    print("ValueError:", error)
```

```text
True True False
Money(amount=155)
ValueError: a paid order cannot be changed
```

### 7.3. Repository

| Card | |
|---|---|
| **Intent** | The illusion of a collection of objects in memory: `add()` and `get()`, while *how* they are stored is hidden |
| **Problem** | Use cases should not know about SQL, an ORM or files; tests need a fast fake instead of a database |
| **Interface** | minimal: `add(order)`, `get(ref)`, sometimes `list()` |
| **Layer** | the port is in the use cases, the implementations are in the adapters |
| **Pythonic form** | a `Protocol` + a dictionary as a fake; in Django the manager `Order.objects` partly plays the role of a repository |

```mermaid
classDiagram
    direction LR
    class OrderRepository {
        <<interface>>
        +add(order)
        +get(ref) Order
    }
    class SqlOrderRepository {
        -session
        +add(order)
        +get(ref) Order
    }
    class FakeOrderRepository {
        -dict _orders
        +add(order)
        +get(ref) Order
    }
    OrderRepository <|.. SqlOrderRepository
    OrderRepository <|.. FakeOrderRepository
    PlaceOrder --> OrderRepository
```

### 7.4. Unit of Work

| Card | |
|---|---|
| **Intent** | Join all the changes of one use case into an **atomic operation**: either everything is saved (`commit`) or nothing is (`rollback`) |
| **Problem** | Paying for an order changes both the order and the driver's balance. If the second change fails, the first one must not stay half saved |
| **Participants** | the UoW (gives access to the repositories; `commit()`, `rollback()`); the use case (works inside `with uow:`) |
| **Pythonic form** | a **context manager** ([Context managers](https://nikoriak.dev/python-fundamentals/en/04_program/07_context_managers/)): `__exit__` does a `rollback` if there was no `commit` or if an exception happened |
| **Layer** | the port is in the use cases, the implementation (a SQLAlchemy session, `transaction.atomic` in Django) is in the adapters |

### 7.5. Service Layer

A **use case** as a function or a class: get the aggregate through the UoW or repository → check → call a method of the model → `commit`. The HTTP route only translates the request into a service call, and the result into a response. This is the same thing as circle 2 in section 1.

### 7.6. CQRS: commands separate from queries

**CQS** (Bertrand Meyer): a method either **changes** state (a command) or **returns** data (a query), but not both. **CQRS** (Command-Query Responsibility Segregation, Greg Young) applies this idea to the architecture: the write path goes through aggregates, the UoW and the rules; the read path is direct and fast (raw SQL, a ready projection, a cache) and does not load the heavy objects of the model.

```mermaid
flowchart LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    UI["client"] -- "command<br>PlaceOrder" --> W["service → aggregate<br>→ UoW.commit"]
    W --> DB[("storage")]
    DB --> V["read projection<br>orders_view"]
    UI -- "query<br>my orders" --> V

    class UI step
    class W warning
    class DB decision
    class V success
```

### 7.7. Domain events and the message bus

A **Domain Event** is an immutable object that records a **fact** that has already happened: `OrderPaid`, `DriverAssigned`. The aggregate only **writes** the event to its own list; it does not know who will react to it.

A **Message Bus** is a dispatcher: it receives a command or an event and calls the registered **handlers**, functions that work through the UoW. This is Observer (section 6.7) raised to the level of architecture: the processes "payment" and "notification" do not know about each other.

```mermaid
sequenceDiagram
    participant API as FastAPI route
    participant B as MessageBus
    participant H1 as pay_order
    participant U as UnitOfWork
    participant O as Order
    participant H2 as notify_customer
    API->>B: handle(PayOrder("A-1"))
    B->>H1: pay_order(cmd, uow)
    H1->>U: with uow
    H1->>O: order.pay()
    O->>O: events.append(OrderPaid)
    H1->>U: commit()
    B->>U: collect new events
    B->>H2: notify_customer(OrderPaid, uow)
```

### 7.8. All together: service + UoW + repository + events + CQRS

This is a minimal but complete version. It has no database, so that you can run it. In a real project only the adapters change: `FakeRepository` → SQLAlchemy, `FakeUnitOfWork` → a session with a transaction, `print` → Telegram.

```python
from dataclasses import dataclass, field


# ── domain: aggregate and events ─────────────────────────────────────────
@dataclass(frozen=True)
class OrderPaid:                              # event: a fact, in the past tense
    ref: str
    customer: str
    total: int


@dataclass(frozen=True)
class PayOrder:                               # command: an intention, in the imperative
    ref: str


@dataclass(eq=False)                          # entity: identity by object, not by fields
class Order:
    ref: str
    customer: str
    total: int
    status: str = "new"
    events: list = field(default_factory=list)

    def pay(self):
        if self.status != "new":
            raise ValueError(f"{self.ref}: already {self.status}")
        self.status = "paid"
        self.events.append(OrderPaid(self.ref, self.customer, self.total))


# ── adapters: repository and UoW (in-memory fakes) ───────────────────
class FakeRepository:
    def __init__(self, orders):
        self._orders = {o.ref: o for o in orders}
        self.seen = set()

    def get(self, ref):
        order = self._orders[ref]
        self.seen.add(order)                  # remember it to collect its events later
        return order


class FakeUnitOfWork:
    def __init__(self, orders):
        self.orders = FakeRepository(orders)
        self.committed = False

    def __enter__(self):
        self.committed = False                # every with starts from zero
        return self

    def __exit__(self, exc_type, exc, tb):
        if exc_type or not self.committed:
            self.rollback()

    def commit(self):
        self.committed = True

    def rollback(self):
        print("   ↩ rollback")

    def collect_events(self):
        for order in self.orders.seen:
            while order.events:
                yield order.events.pop(0)


# ── service layer: handlers ────────────────────────────────────────
def pay_order(cmd, uow):
    with uow:
        order = uow.orders.get(cmd.ref)
        order.pay()
        uow.commit()


def notify_customer(event, uow):
    print(f"   [telegram] {event.customer}, payment of {event.total} UAH received")


def add_to_revenue(event, uow):
    REVENUE[event.customer] = REVENUE.get(event.customer, 0) + event.total


REVENUE = {}                                  # CQRS: a simple read model

HANDLERS = {PayOrder: [pay_order],
            OrderPaid: [notify_customer, add_to_revenue]}


# ── message bus ─────────────────────────────────────────────────────
def handle(message, uow):
    queue = [message]
    while queue:
        message = queue.pop(0)
        for handler in HANDLERS[type(message)]:
            handler(message, uow)
            queue.extend(uow.collect_events())


# ── entrypoint: what a FastAPI route would do ─────────────────────
uow = FakeUnitOfWork([Order("A-1", "Olena", 155), Order("A-2", "Taras", 320)])
for ref in ("A-1", "A-2", "A-1"):
    print(f"POST /orders/{ref}/pay")
    try:
        handle(PayOrder(ref), uow)
    except ValueError as error:
        print("   409:", error)

print("query (a read without aggregates):", REVENUE)
```

```text
POST /orders/A-1/pay
   [telegram] Olena, payment of 155 UAH received
POST /orders/A-2/pay
   [telegram] Taras, payment of 320 UAH received
POST /orders/A-1/pay
   ↩ rollback
   409: A-1: already paid
query (a read without aggregates): {'Olena': 155, 'Taras': 320}
```

Which pattern each part comes from:

| Lines | Pattern |
|---|---|
| `OrderPaid`, `PayOrder`: `frozen` dataclasses | Domain Event, Command (Value Objects) |
| `Order.pay()` checks the status and records an event | Aggregate + Domain Event |
| `FakeRepository.get` | Repository |
| `with uow: … uow.commit()`; `__exit__` → `rollback` | Unit of Work (a context manager) |
| `pay_order`, `notify_customer` | Service Layer / Handlers |
| `HANDLERS` + `handle` | Message Bus (Observer + Command) |
| `REVENUE` is updated by an event and read directly | CQRS: a separate read model |

The second payment for `A-1` failed in the aggregate. The UoW did a `rollback`, and the event handlers were not called, because no event was created.

### 7.9. Composition Root: `bootstrap.py` and polymorphism at the level of architecture

In a large project, polymorphism is no longer "`describe()` in three subclasses" but a way to **replace a whole part of the system**. There are four such levels:

| Level | Mechanism | Example |
|---|---|---|
| **Classes** | inheritance, overriding methods | `TaxiDelivery.fare()` |
| **Structural** | `Protocol`: a shape without inheritance, checked by mypy/pyright in CI | `Notifier` with a method `send` |
| **Functional** | `Callable`, `partial`, closures | a tariff as a function, `send_mail` as a parameter |
| **Architectural** | ports and adapters + assembly in one place | `SqlRepository` in production, `FakeRepository` in tests |

The last level needs a place where the parts are **connected**: the **Composition Root**. In Cosmic Python this is the module `bootstrap.py`. The entry point (FastAPI, a CLI, a Celery worker) calls it, and it creates the adapters from the settings and builds them into the handlers with `partial`. The business code knows nothing about this.

```python
from functools import partial
from typing import Protocol, runtime_checkable


@runtime_checkable
class Notifier(Protocol):                         # port
    def send(self, recipient: str, message: str) -> bool: ...


class TelegramNotifier:                           # adapter for production
    def send(self, recipient, message):
        print(f"[telegram → {recipient}] {message}")
        return True


class FakeNotifier:                               # adapter for tests
    def __init__(self):
        self.sent = []

    def send(self, recipient, message):
        self.sent.append((recipient, message))
        return True


def driver_assigned(order_ref, driver, customer, notifier: Notifier):  # handler
    notifier.send(customer, f"{order_ref}: your driver is {driver}")


def bootstrap(env="prod", notifier=None):         # Composition Root
    notifier = notifier or (TelegramNotifier() if env == "prod" else FakeNotifier())
    assert isinstance(notifier, Notifier)         # @runtime_checkable: a check of the shape
    return {"driver_assigned": partial(driver_assigned, notifier=notifier)}


handlers = bootstrap("prod")
handlers["driver_assigned"]("A-1", "Taras", "Olena")

fake = FakeNotifier()
handlers = bootstrap("test", notifier=fake)       # the same code, another adapter
handlers["driver_assigned"]("A-2", "Maria", "Ihor")
print(fake.sent)
```

```text
[telegram → Olena] A-1: your driver is Taras
[('Ihor', 'A-2: your driver is Maria')]
```

`isinstance(x, Notifier)` with `@runtime_checkable` checks only that the methods **exist**, not their signatures. The full check is done by mypy. In FastAPI the role of the composition root is played by `Depends(...)`, with `app.dependency_overrides` in tests; in Django, by the settings in `settings.py`.

### 7.10. Patterns of distributed systems and APIs (an overview)

When "Smachno + Taxi" grows from one application into several services, patterns of another scale will appear. Here is only a map, so that you recognize the names; for details see the books in the section "Sources".

| Pattern | Problem | Idea |
|---|---|---|
| **API Gateway** | the client would have to know the addresses of ten services | one entrance: routing, authentication, rate limiting |
| **Backend for Frontend (BFF)** | the mobile app and the admin panel need different data | a separate thin backend for each type of client |
| **Strangler Fig** | an old monolith cannot be rewritten at once | new features go into a new service; requests are switched over step by step, and the old system "withers" |
| **Message queue** (Celery + Redis, RabbitMQ, Kafka) | heavy work blocks the HTTP response; services must live independently | a producer puts in a message, consumers process it at their own pace ([Introduction to concurrency](https://nikoriak.dev/python-fundamentals/en/07_concurrency/01_concurrency_intro/)) |
| **Transactional Outbox** | the data was written to the database, but the event did not reach the queue | the event is written to an `outbox` table in the same transaction, and a separate process sends it |
| **Saga** | a transaction covers several services | a sequence of local transactions with compensating actions if something fails |
| **Circuit Breaker** | a partner service is down, but we keep sending requests and waiting for timeouts | after N errors we "open the circuit" and stop the calls for a while, and answer at once |
| **Retry + Backoff** | the network sometimes fails | repeat with a growing pause (Decorator from section 5.4) |
| **Idempotency Key** | the client repeated a payment because of a timeout | a key for the request: a repeated request with the same key is not executed a second time |
| **Pagination** (offset / cursor) | 100,000 orders in one response | `?limit=20&cursor=...`: in portions; a cursor is more stable than an offset |
| **API versioning** | we changed the response and broke old clients | `/api/v1/…`, `/api/v2/…` or a version header |

### 7.11. User interface patterns (an overview)

There are patterns in the UI too: repeated solutions for screens.

| Pattern | When | In "Smachno + Taxi" |
|---|---|---|
| **Dashboard** | many figures that you need to take in at a glance | the dispatcher's panel: active orders, free drivers, average time |
| **Wizard** (step by step) | a long form with dependent steps | checkout: restaurant → dishes → address → payment (Builder on the backend) |
| **Tabs** | several independent sections of one object | a driver's card: profile / trips / payouts |
| **Grid / table** with filters | viewing and searching a large number of records | a list of orders with sorting and pagination (a CQRS read) |
| **Master–Detail** | a list next to the details of the selected element | orders on the left, the route on the right |
| **MVC / MVT / MVVM** | separate the data, the display logic and the handling of actions | Django is MVT: model, view, template |

On the backend, the same code patterns stand behind each UI pattern: Builder and State behind a Wizard; CQRS reads behind a Dashboard; pagination and Specification/Interpreter for the filters behind a Grid.

---

## 8. Refactoring: patterns on the code from earlier chapters

People rarely write patterns "from scratch". Usually there is working code in which some pain has appeared, and the pattern removes exactly this pain. **Refactoring** is a change to the internal structure of code **without a change in its behavior**. So each step below ends with the same check: the output before and after is the same.

The order of work is always the same:

```mermaid
flowchart LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    T["1 · a test records<br>the current behavior"] --> S["2 · find the smell<br>and name the pain"]
    S --> P["3 · choose a pattern<br>for this pain"]
    P --> R["4 · one small<br>refactoring step"]
    R --> C{"is the test<br>green?"}
    C -- yes --> S
    C -- no --> R

    class T,R step
    class S warning
    class P decision
    class C decision
```

### 8.1. The starting code: "Smachno + Taxi" from the chapters on classes and inheritance

This is what the system looked like at the end of the chapter [Inheritance and polymorphism](https://nikoriak.dev/python-fundamentals/en/05_oop/03_inheritance_polymorphism/) (shortened): a hierarchy of deliveries, a night mixin, and the service from the chapter [Classes and instances](https://nikoriak.dev/python-fundamentals/en/05_oop/01_classes/).

```python
class Delivery:
    kind = "Delivery"

    def __init__(self, order_id, district):
        self.order_id, self.district = order_id, district

    def fare(self):
        raise NotImplementedError

    def eta(self):
        return 30

    def describe(self):
        return f"{self.kind} #{self.order_id}: {self.district}, {self.fare()} UAH, ~{self.eta()} min"


class TaxiDelivery(Delivery):
    kind = "Taxi"
    FEES = {"Podil": 60, "Obolon": 80, "Pechersk": 90}

    def __init__(self, order_id, district, driver):
        super().__init__(order_id, district)
        self.driver = driver

    def fare(self):
        return self.FEES[self.district]

    def eta(self):
        return 25


class CourierDelivery(Delivery):
    kind = "Courier"

    def __init__(self, order_id, district):
        if district != "Podil":
            raise ValueError(f"the courier does not go to {district}")
        super().__init__(order_id, district)

    def fare(self):
        return 40

    def eta(self):
        return 45


class Pickup(Delivery):
    kind = "Pickup"

    def fare(self):
        return 0

    def eta(self):
        return 15


class NightMixin:
    def fare(self):
        return round(super().fare() * 1.3)

    def describe(self):
        return super().describe() + " (night)"


class NightTaxi(NightMixin, TaxiDelivery):
    pass


class DeliveryService:
    def __init__(self):
        self.deliveries = {}

    def add_delivery(self, kind, order_id, district, driver=None, night=False):
        if order_id in self.deliveries:
            raise ValueError(f"order #{order_id} already has a delivery")
        if kind == "taxi":
            delivery = NightTaxi(order_id, district, driver) if night \
                else TaxiDelivery(order_id, district, driver)
        elif kind == "courier":
            delivery = CourierDelivery(order_id, district)
        elif kind == "pickup":
            delivery = Pickup(order_id, district)
        else:
            raise ValueError(kind)
        self.deliveries[order_id] = delivery
        print(f"SMS: delivery #{order_id} created")          # the notification is here too
        return delivery

    def report(self):
        return sum(d.fare() for d in self.deliveries.values())


service = DeliveryService()
service.add_delivery("taxi", 1, "Obolon", "D-3")
service.add_delivery("courier", 2, "Podil")
service.add_delivery("taxi", 5, "Pechersk", "D-2", night=True)
for d in service.deliveries.values():
    print(d.describe())
print("Total:", service.report(), "UAH")
```

```text
SMS: delivery #1 created
SMS: delivery #2 created
SMS: delivery #5 created
Taxi #1: Obolon, 80 UAH, ~25 min
Courier #2: Podil, 40 UAH, ~45 min
Taxi #5: Pechersk, 117 UAH, ~25 min (night)
Total: 237 UAH
```

For a chapter on inheritance this is good code: it showed inheritance, `super()` and the MRO. Now the business has new requirements:

1. a promo code of −20% for any delivery, and a night tariff for the courier too;
2. a new way to deliver: a drone;
3. delivery statuses: created → on the way → delivered; a delivery can be cancelled only before departure;
4. notifications not only by SMS but also in Telegram, plus analytics;
5. store the deliveries in a database, but run the tests without a database.

### 8.2. Diagnosis: code smells

| Smell (Clean Code / Fowler) | Where | The pain with a new requirement | Pattern as a cure |
|---|---|---|---|
| **Class explosion** from combinations of features | `NightMixin` + `NightTaxi` | "a night courier with a promo code" = 3 more classes | **Strategy** for the price + **Decorator** for the extra charges |
| **Switch on type** (Clean Code G23) | `if kind == "taxi" … elif` in `add_delivery` | a drone = an edit in the service | **Factory** with a registry |
| **Magic data in a class** | `TaxiDelivery.FEES` | a new district = an edit in the class | move the data into the tariff (Strategy with parameters) |
| **A strengthened precondition** (LSP) | `CourierDelivery.__init__` raises `ValueError` for a district that `Delivery` accepts | a client of `Delivery` has to know about the courier | check the zone in the tariff or factory, not in the subclass constructor |
| **Status as a string without rules** | (will appear with requirement 3) | `if status == …` in every method | **State** |
| **SRP violation** | `DeliveryService` creates, stores, validates and sends SMS | Telegram = an edit in the service | **Repository**, **Observer** / events, **Service Layer** |
| **Dependency on concrete details** (DIP) | `self.deliveries = {}` and `print` right in the service | a test without a database is impossible | ports + adapters (section 1) |

### 8.3. Step 1: Strategy + Decorator instead of mixins

The price is the thing that **varies** (section 3.2). We move it out of the hierarchy into a **strategy function**, and turn the extra charges into **decorators** of strategies. Now a delivery **has** a tariff; it **is** not a night taxi.

```python
from dataclasses import dataclass
from typing import Callable

Tariff = Callable[[str], int]                      # district → price


def zones(fees: dict) -> Tariff:                   # a strategy with parameters
    def tariff(district):
        if district not in fees:
            raise ValueError(f"{district} is outside the zone")
        return fees[district]
    return tariff


def flat(price) -> Tariff:
    return lambda district: price


def night(tariff: Tariff) -> Tariff:               # a decorator of a strategy
    return lambda district: round(tariff(district) * 1.3)


def promo(tariff: Tariff, percent=20) -> Tariff:   # one more: they combine freely
    return lambda district: round(tariff(district) * (100 - percent) / 100)


taxi = zones({"Podil": 60, "Obolon": 80, "Pechersk": 90})
courier = zones({"Podil": 40})


@dataclass
class Delivery:                                    # one class instead of five
    kind: str
    order_id: int
    district: str
    tariff: Tariff
    eta: int
    note: str = ""

    def fare(self):
        return self.tariff(self.district)

    def describe(self):
        return (f"{self.kind} #{self.order_id}: {self.district}, "
                f"{self.fare()} UAH, ~{self.eta} min{self.note}")


print(Delivery("Taxi", 1, "Obolon", taxi, 25).describe())
print(Delivery("Courier", 2, "Podil", courier, 45).describe())
print(Delivery("Taxi", 5, "Pechersk", night(taxi), 25, " (night)").describe())
print(Delivery("Courier", 6, "Podil", promo(night(courier)), 45).describe())  # new
```

```text
Taxi #1: Obolon, 80 UAH, ~25 min
Courier #2: Podil, 40 UAH, ~45 min
Taxi #5: Pechersk, 117 UAH, ~25 min (night)
Courier #6: Podil, 42 UAH, ~45 min
```

The first three lines are the same as before the refactoring. The fourth is the new requirement, "a night courier with a promo code", **without a single new class**. The zone check moved from the courier's constructor into the tariff, and the LSP violation is gone: `Delivery` no longer has subclasses that strengthen preconditions.

```mermaid
classDiagram
    direction LR
    class Delivery {
        +str kind
        +int order_id
        +str district
        +Tariff tariff
        +fare() int
        +describe() str
    }
    class Tariff {
        <<Callable district → int>>
    }
    Delivery o-- Tariff : Strategy
    Tariff <|.. zones
    Tariff <|.. flat
    Tariff <|.. night : Decorator
    Tariff <|.. promo : Decorator
    night o-- Tariff : wraps
    promo o-- Tariff : wraps
```

### 8.4. Step 2: a Factory with a registry instead of `if kind == …`

We move the creation of deliveries by name into a **factory**. Each way to deliver **registers itself** with a decorator. A new way (the drone) is added as a new function, and the service does not change (the O in SOLID).

```python
from dataclasses import dataclass
from typing import Callable


@dataclass
class Delivery:
    kind: str
    order_id: int
    district: str
    tariff: Callable
    eta: int

    def fare(self):
        return self.tariff(self.district)


FACTORIES: dict[str, Callable] = {}


def register(kind):                                # a registry of factories
    def decorator(factory):
        FACTORIES[kind] = factory
        return factory
    return decorator


@register("taxi")
def make_taxi(order_id, district):
    return Delivery("Taxi", order_id, district, {"Podil": 60, "Obolon": 80}.get, 25)


@register("pickup")
def make_pickup(order_id, district):
    return Delivery("Pickup", order_id, district, lambda d: 0, 15)


@register("drone")                                 # a new requirement: a new block, not an edit
def make_drone(order_id, district):
    return Delivery("Drone", order_id, district, lambda d: 55, 12)


def create_delivery(kind, order_id, district):     # a simple factory
    try:
        return FACTORIES[kind](order_id, district)
    except KeyError:
        raise ValueError(f"unknown kind: {kind}; available: {sorted(FACTORIES)}") from None


for kind in ("taxi", "drone", "pickup"):
    d = create_delivery(kind, 1, "Obolon")
    print(d.kind, d.fare(), d.eta)
try:
    create_delivery("bike", 2, "Podil")
except ValueError as error:
    print("ValueError:", error)
```

```text
Taxi 80 25
Drone 55 12
Pickup 0 15
ValueError: unknown kind: bike; available: ['drone', 'pickup', 'taxi']
```

### 8.5. Step 3: State for the delivery statuses

The new requirement: statuses and the rule "a delivery can be cancelled only before departure". Instead of `if self.status == …` in every method, we use a transition table (the Pythonic form of State from section 6.8), and we draw it as a state diagram **before** the code:

```mermaid
stateDiagram-v2
    direction LR
    [*] --> created
    created --> on_the_way : depart
    created --> cancelled : cancel
    on_the_way --> delivered : arrive
    delivered --> [*]
    cancelled --> [*]
```

```python
from enum import Enum


class Status(Enum):
    CREATED = "created"
    ON_THE_WAY = "on the way"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"


TRANSITIONS = {
    (Status.CREATED, "depart"): Status.ON_THE_WAY,
    (Status.CREATED, "cancel"): Status.CANCELLED,
    (Status.ON_THE_WAY, "arrive"): Status.DELIVERED,
}


class Lifecycle:
    def __init__(self):
        self.status = Status.CREATED

    def apply(self, event):
        key = (self.status, event)
        if key not in TRANSITIONS:
            raise ValueError(f"'{event}' is not possible in the state '{self.status.value}'")
        self.status = TRANSITIONS[key]
        return self.status


trip = Lifecycle()
print(trip.apply("depart").value)
try:
    trip.apply("cancel")
except ValueError as error:
    print("ValueError:", error)
print(trip.apply("arrive").value)
```

```text
on the way
ValueError: 'cancel' is not possible in the state 'on the way'
delivered
```

The allowed transitions are now in **one** place, and they match the diagram line by line.

### 8.6. Step 4: splitting `DeliveryService` into Repository, Observer, Service Layer

`DeliveryService` did four things. We put them into the circles of clean architecture (section 1):

| It was in `DeliveryService` | It becomes | Circle | Pattern |
|---|---|---|---|
| `self.deliveries = {}` | `DeliveryRepository` (a port) + `InMemoryRepository` (an adapter) | the port: use cases; the adapter: adapters | Repository |
| `if kind == …` | `create_delivery` with a registry | assembly | Factory (step 2) |
| `print("SMS …")` | the event `DeliveryCreated` + subscribers | entities / adapters | Observer |
| the check "already has a delivery" + orchestration | `AssignDelivery` | use cases | Service Layer |

```mermaid
classDiagram
    direction LR
    class AssignDelivery {
        -DeliveryRepository repo
        -Events events
        +execute(kind, order_id, district) Delivery
    }
    class DeliveryRepository {
        <<interface>>
        +add(delivery)
        +get(order_id) Delivery
        +all() list
    }
    class InMemoryRepository
    class Events {
        +on(handler)
        +emit(event)
    }
    class Delivery {
        +fare() int
        +lifecycle Lifecycle
    }
    AssignDelivery --> DeliveryRepository
    AssignDelivery --> Events
    AssignDelivery ..> Delivery : create_delivery()
    DeliveryRepository <|.. InMemoryRepository
    Events ..> sms : notify
    Events ..> telegram : notify
    Events ..> analytics : notify
```

### 8.7. The result: all together

```python
from dataclasses import dataclass, field
from typing import Callable, Protocol


# ── domain ─────────────────────────────────────────────────────────
def zones(fees):
    def tariff(district):
        if district not in fees:
            raise ValueError(f"{district} is outside the zone")
        return fees[district]
    return tariff


def night(tariff):
    return lambda district: round(tariff(district) * 1.3)


TRANSITIONS = {("created", "depart"): "on the way", ("created", "cancel"): "cancelled",
               ("on the way", "arrive"): "delivered"}


@dataclass
class Delivery:
    kind: str
    order_id: int
    district: str
    tariff: Callable
    eta: int
    status: str = "created"

    def fare(self):
        return self.tariff(self.district)

    def apply(self, event):
        try:
            self.status = TRANSITIONS[(self.status, event)]
        except KeyError:
            raise ValueError(f"'{event}' is not possible in the state '{self.status}'") from None

    def describe(self):
        return f"{self.kind} #{self.order_id}: {self.district}, {self.fare()} UAH, ~{self.eta} min"


@dataclass(frozen=True)
class DeliveryCreated:
    order_id: int
    kind: str
    fare: int


# ── factory ────────────────────────────────────────────────────────
TAXI = zones({"Podil": 60, "Obolon": 80, "Pechersk": 90})
FACTORIES = {
    "taxi": lambda i, d, n: Delivery("Taxi", i, d, night(TAXI) if n else TAXI, 25),
    "courier": lambda i, d, n: Delivery("Courier", i, d, zones({"Podil": 40}), 45),
    "pickup": lambda i, d, n: Delivery("Pickup", i, d, lambda _: 0, 15),
}


def create_delivery(kind, order_id, district, night=False):
    return FACTORIES[kind](order_id, district, night)


# ── application: port + use case ───────────────────────────────────
class DeliveryRepository(Protocol):
    def add(self, delivery: Delivery) -> None: ...
    def get(self, order_id: int) -> Delivery | None: ...
    def all(self) -> list[Delivery]: ...


class Events:
    def __init__(self):
        self.handlers = []

    def on(self, handler):
        self.handlers.append(handler)
        return handler

    def emit(self, event):
        for handler in self.handlers:
            handler(event)


class AssignDelivery:
    def __init__(self, repo: DeliveryRepository, events: Events):
        self.repo, self.events = repo, events

    def execute(self, kind, order_id, district, night=False):
        if self.repo.get(order_id):
            raise ValueError(f"order #{order_id} already has a delivery")
        delivery = create_delivery(kind, order_id, district, night)
        self.repo.add(delivery)
        self.events.emit(DeliveryCreated(order_id, delivery.kind, delivery.fare()))
        return delivery


# ── adapters ───────────────────────────────────────────────────────
class InMemoryRepository:
    def __init__(self):
        self._items = {}

    def add(self, delivery):
        self._items[delivery.order_id] = delivery

    def get(self, order_id):
        return self._items.get(order_id)

    def all(self):
        return list(self._items.values())


# ── composition root ───────────────────────────────────────────────
repo, events = InMemoryRepository(), Events()
events.on(lambda e: print(f"SMS: delivery #{e.order_id} created"))
assign = AssignDelivery(repo, events)

assign.execute("taxi", 1, "Obolon")
assign.execute("courier", 2, "Podil")
assign.execute("taxi", 5, "Pechersk", night=True)
for d in repo.all():
    print(d.describe())
print("Total:", sum(d.fare() for d in repo.all()), "UAH")

# new requirements, with no changes in the code above:
events.on(lambda e: print(f"[telegram] {e.kind} #{e.order_id}: {e.fare} UAH"))
assign.execute("pickup", 7, "café")
repo.get(1).apply("depart")
for attempt in (lambda: repo.get(1).apply("cancel"), lambda: assign.execute("taxi", 1, "Podil")):
    try:
        attempt()
    except ValueError as error:
        print("ValueError:", error)
```

```text
SMS: delivery #1 created
SMS: delivery #2 created
SMS: delivery #5 created
Taxi #1: Obolon, 80 UAH, ~25 min
Courier #2: Podil, 40 UAH, ~45 min
Taxi #5: Pechersk, 117 UAH, ~25 min
Total: 237 UAH
SMS: delivery #7 created
[telegram] Pickup #7: 0 UAH
ValueError: 'cancel' is not possible in the state 'on the way'
ValueError: order #1 already has a delivery
```

The first seven lines match the output of the starting code (only the "(night)" mark is missing: if you need it, the description now adds it, not a mixin), so the behavior is preserved. After them come the new requirements, added **without changes** in the classes that were already written.

A test of the use case now needs neither a database nor SMS:

```python
# continued: the classes from 8.7 are already defined
def test_assign_emits_event():
    sent = []
    events = Events()
    events.on(sent.append)
    AssignDelivery(InMemoryRepository(), events).execute("taxi", 1, "Obolon")
    assert sent == [DeliveryCreated(1, "Taxi", 80)]
```

### 8.8. Before and after

| | Before (classes and inheritance) | After |
|---|---|---|
| Delivery classes | 5 (+ one class for each combination) | 1 `Delivery` + tariff functions |
| A night courier with a promo code | +2–3 classes | `promo(night(courier))` |
| A new way to deliver (drone) | an edit in `add_delivery` | a new entry in the factory registry |
| A new notification channel | an edit in `add_delivery` | `events.on(...)` in the composition root |
| Statuses | — | a transition table = the state diagram |
| A test without a database and SMS | impossible | fakes in the ports |
| Patterns | inheritance, mixin | Strategy, Decorator, Factory, State, Observer, Repository, Service Layer |

> [!WARNING]
> **Do not do everything at once**
>
> In a real project these steps are spread over time: each one is done **when the matching requirement arrives**. If there will never be a drone or promo codes, `NightTaxi` from the chapter on inheritance is perfectly normal code. Refactoring for imaginary requirements is already an antipattern (section 10, YAGNI).

### 8.9. A second example: the Titanic (the lab on classes)

In the lab [OOP on real data: the Titanic passengers](https://nikoriak.dev/python-fundamentals/en/05_oop/02_classes_titanic_lab/) the class `Passenger` was built from the rows of a table and used to analyze survival. A typical result of the first attempt:

```python
ROWS = """sex,age,pclass,fare,survived
male,22,3,7.25,0
female,38,1,71.28,1
female,26,3,7.92,1
male,35,1,53.10,0
male,,3,8.05,0
female,4,2,16.70,1"""


class Passenger:
    def __init__(self, sex, age, pclass, fare, survived):
        self.sex, self.age, self.pclass = sex, age, pclass
        self.fare, self.survived = fare, survived


passengers = []
for line in ROWS.splitlines()[1:]:                  # parsing, filtering and reporting are mixed
    sex, age, pclass, fare, survived = line.split(",")
    passengers.append(Passenger(sex, float(age) if age else None, int(pclass),
                                float(fare), survived == "1"))

women = [p for p in passengers if p.sex == "female"]
print("women:", sum(p.survived for p in women) / len(women))
first = [p for p in passengers if p.pclass == 1]
print("class 1:", sum(p.survived for p in first) / len(first))
```

```text
women: 1.0
class 1: 0.5
```

The pain: the parsing of a row lives outside the class; each new question ("children under 12 in class 3") is one more copied block "filter → compute the share". Together, these patterns remove both pains:

| Pain | Pattern | What we do |
|---|---|---|
| a row is parsed outside the class | **Factory Method** (an alternative constructor) | `Passenger.from_row(dict)`, a `@classmethod` |
| the file is read into memory as a whole | **Iterator** (a generator) | `read_passengers(lines)` gives passengers one by one |
| copied filters | **Specification** (a small **Interpreter** / Composite) | condition objects that combine through `&`, `\|`, `~` |
| different metrics | **Strategy** | a metric function as a parameter of the report |

```python
import csv
from dataclasses import dataclass

ROWS = """sex,age,pclass,fare,survived
male,22,3,7.25,0
female,38,1,71.28,1
female,26,3,7.92,1
male,35,1,53.10,0
male,,3,8.05,0
female,4,2,16.70,1"""


@dataclass(frozen=True)
class Passenger:
    sex: str
    age: float | None
    pclass: int
    fare: float
    survived: bool

    @classmethod
    def from_row(cls, row):                          # Factory Method
        return cls(row["sex"], float(row["age"]) if row["age"] else None,
                   int(row["pclass"]), float(row["fare"]), row["survived"] == "1")


def read_passengers(lines):                          # Iterator: a lazy generator
    for row in csv.DictReader(lines):
        yield Passenger.from_row(row)


class Spec:                                          # Specification
    def __init__(self, test, name):
        self.test, self.name = test, name

    def __call__(self, p):
        return self.test(p)

    def __and__(self, other):
        return Spec(lambda p: self(p) and other(p), f"{self.name} and {other.name}")

    def __or__(self, other):
        return Spec(lambda p: self(p) or other(p), f"{self.name} or {other.name}")

    def __invert__(self):
        return Spec(lambda p: not self(p), f"not {self.name}")


woman = Spec(lambda p: p.sex == "female", "women")
child = Spec(lambda p: p.age is not None and p.age < 12, "children")
first = Spec(lambda p: p.pclass == 1, "class 1")


def survival(group):                                 # strategies: metrics
    return round(sum(p.survived for p in group) / len(group), 2)


def avg_fare(group):
    return round(sum(p.fare for p in group) / len(group), 2)


def report(passengers, spec, metric=survival):
    group = [p for p in passengers if spec(p)]
    return f"{spec.name}: {metric.__name__} = {metric(group)} (n={len(group)})"


people = list(read_passengers(ROWS.splitlines()))
print(report(people, woman))
print(report(people, first))
print(report(people, woman | child))
print(report(people, ~woman & ~first, avg_fare))
```

```text
women: survival = 1.0 (n=3)
class 1: survival = 0.5 (n=2)
women or children: survival = 1.0 (n=3)
not women and not class 1: avg_fare = 7.65 (n=2)
```

The first two numbers match the starting code. A new question is now **one expression** made of specifications, not a copied block.

```mermaid
classDiagram
    direction LR
    class Passenger {
        <<dataclass frozen>>
        +str sex
        +float age
        +int pclass
        +bool survived
        +from_row(row)$ Passenger
    }
    class Spec {
        +test
        +str name
        +__call__(p) bool
        +__and__(other) Spec
        +__or__(other) Spec
        +__invert__() Spec
    }
    class report {
        <<function>>
    }
    report ..> Spec
    report ..> Passenger
    report ..> metric : Strategy
    Spec o-- Spec : combined from
```

### 8.10. A third example: cars (the labs on encapsulation and descriptors)

In the labs [Cars as objects](https://nikoriak.dev/python-fundamentals/en/05_oop/06_cars_lab/) and [Descriptors](https://nikoriak.dev/python-fundamentals/en/05_oop/08_descriptors_lab/) the class `Car` from the `mpg` dataset went all the way from `set_mpg()` to the descriptor `PositiveNumber`, and polymorphism was shown with subclasses for each type of engine. A shortened version:

```python
class Car:
    def __init__(self, name, mpg, weight, origin):
        if mpg <= 0:
            raise ValueError("mpg must be > 0")
        self.name, self._mpg, self.weight, self.origin = name, mpg, weight, origin

    def __lt__(self, other):
        return self.efficiency() < other.efficiency()


class GasolineCar(Car):
    def efficiency(self):
        return round(self._mpg * 1.0, 2)


class DieselCar(Car):
    def efficiency(self):
        return round(self._mpg * 1.2, 2)


class ElectricCar(Car):
    def efficiency(self):
        return round(self._mpg * 2.5, 2)


class CarFleet:
    def __init__(self, cars):
        self.cars = list(cars)

    def most_efficient(self):
        return max(self.cars)


fleet = CarFleet([GasolineCar("ford torino", 17.0, 3449, "usa"),
                  DieselCar("vw rabbit", 29.0, 1937, "europe"),
                  ElectricCar("nissan leaf", 30.0, 3300, "japan")])
for car in fleet.cars:
    print(car.name, car.efficiency())
print("most efficient:", fleet.most_efficient().name)
```

```text
ford torino 17.0
vw rabbit 34.8
nissan leaf 75.0
most efficient: nissan leaf
```

New requirements from the "Smachno + Taxi" car fleet:

1. a hybrid (×1.7), and a car can **change its engine** after a refit (gasoline → gas);
2. Europe counts **liters per 100 km**, but the dataset gives miles per gallon;
3. the fleet must be sorted by efficiency, by weight or by origin;
4. go through the fleet with `for` and filter it without copying lists.

| Pain | Pattern | What we do |
|---|---|---|
| a subclass for each engine; the engine of an object cannot be replaced | **Strategy** (composition) | `Engine` is a component of the car: `car.engine = HYBRID` |
| mpg ↔ L/100 km all over the code | **Adapter** | `EuroConsumption` gives the familiar interface `liters_per_100km()` |
| `most_efficient()`, `heaviest()`, `lightest()`…: a method for each question | **Strategy** through `key=` | `fleet.best(key=...)` |
| `fleet.cars` is exposed; loops over the inner list | **Iterator** | `__iter__` + a generator filter |
| the check `mpg > 0` in every class | a descriptor: a reusable validation **policy** | `mpg = PositiveNumber()` once |

```python
from dataclasses import dataclass


class PositiveNumber:                              # the descriptor from the chapter on descriptors
    def __set_name__(self, owner, name):
        self.name, self.storage = name, "_" + name

    def __get__(self, instance, owner):
        return self if instance is None else getattr(instance, self.storage)

    def __set__(self, instance, value):
        if value <= 0:
            raise ValueError(f"{self.name} must be > 0, got {value}")
        setattr(instance, self.storage, value)


@dataclass(frozen=True)
class Engine:                                      # Strategy: the engine is a rule
    kind: str
    factor: float

    def efficiency(self, mpg):
        return round(mpg * self.factor, 2)


GASOLINE, DIESEL = Engine("gasoline", 1.0), Engine("diesel", 1.2)
ELECTRIC, HYBRID = Engine("electric", 2.5), Engine("hybrid", 1.7)


class Car:
    mpg = PositiveNumber()
    weight = PositiveNumber()

    def __init__(self, name, mpg, weight, origin, engine):
        self.name, self.mpg, self.weight, self.origin = name, mpg, weight, origin
        self.engine = engine                       # it has an engine, it is not an engine

    def efficiency(self):
        return self.engine.efficiency(self.mpg)


class EuroConsumption:                             # Adapter: mpg → L/100 km
    def __init__(self, car):
        self.car = car

    def liters_per_100km(self):
        return round(235.2 / self.car.efficiency(), 1)


class CarFleet:
    def __init__(self, cars):
        self._cars = list(cars)

    def __iter__(self):                            # Iterator
        return iter(self._cars)

    def where(self, test):                         # a lazy filter: a generator
        return (car for car in self if test(car))

    def best(self, key):                           # Strategy through key=
        return max(self, key=key)


fleet = CarFleet([Car("ford torino", 17.0, 3449, "usa", GASOLINE),
                  Car("vw rabbit", 29.0, 1937, "europe", DIESEL),
                  Car("nissan leaf", 30.0, 3300, "japan", ELECTRIC)])
for car in fleet:
    print(car.name, car.efficiency())
print("most efficient:", fleet.best(key=Car.efficiency).name)

torino = next(fleet.where(lambda c: c.origin == "usa"))
torino.engine = HYBRID                             # refitted: still the same object
print(torino.name, torino.engine.kind, torino.efficiency())
print("L/100 km:", EuroConsumption(torino).liters_per_100km())
print("heaviest:", fleet.best(key=lambda c: c.weight).name)
try:
    torino.mpg = -5
except ValueError as error:
    print("ValueError:", error)
```

```text
ford torino 17.0
vw rabbit 34.8
nissan leaf 75.0
most efficient: nissan leaf
ford torino hybrid 28.9
L/100 km: 8.1
heaviest: ford torino
ValueError: mpg must be > 0, got -5
```

The first four lines match the starting code. The hybrid appeared as one line, `HYBRID = Engine("hybrid", 1.7)`, without a separate class `HybridCar`. Compare: in the starting code `ford torino` is a `GasolineCar` for as long as it exists, because replacing the class of a living object is not something you do in normal code, but an engine strategy is easy to replace.

```mermaid
classDiagram
    direction LR
    class Car {
        +str name
        +PositiveNumber mpg$
        +PositiveNumber weight$
        +Engine engine
        +efficiency() float
    }
    class Engine {
        <<frozen>>
        +str kind
        +float factor
        +efficiency(mpg) float
    }
    class CarFleet {
        -list _cars
        +__iter__() Iterator
        +where(test) Iterator
        +best(key) Car
    }
    class EuroConsumption {
        -Car car
        +liters_per_100km() float
    }
    class PositiveNumber {
        <<descriptor>>
        +__get__()
        +__set__()
    }
    Car o-- Engine : Strategy
    CarFleet o-- "0..*" Car : Iterator
    EuroConsumption --> Car : Adapter
    Car ..> PositiveNumber : validation
```

Try it yourself: the state of a car (in service → at maintenance → under repair → written off) as State; notifications to the dispatch office and the accounting department when a car goes to maintenance as Observer; a fleet report in CSV and in PDF as Strategy exporters.

---

## 9. How to choose a pattern

You choose a pattern **from the pain**, not from its name. First describe the problem in one sentence, and then look for it in the left column.

| Pain in the code | Pattern | Pythonic form |
|---|---|---|
| `if/elif` chooses a **formula** or an algorithm | Strategy | a function as an argument |
| `if/elif` on a **status** in every method | State | a transition table, `Enum` |
| `if/elif` chooses **which class to create** | Factory Method / a simple factory | a registry dictionary |
| you need to create **matching sets** of objects | Abstract Factory | a dictionary of factories |
| a constructor with 8+ parameters, integrity rules | Builder | `@dataclass` + `__post_init__` |
| you need a copy of a complex object | Prototype | `copy.deepcopy`, `dataclasses.replace` |
| one resource per process | Singleton | a module, `@cache` |
| someone else's interface does not fit | Adapter | a wrapper function |
| classes multiply along two axes | Bridge | composition |
| a "part–whole" tree | Composite | recursion |
| add behavior in combinations | Decorator | `@decorator` for functions |
| a complex subsystem, several clients | Facade | a service layer function |
| millions of similar objects | Flyweight | `@cache`, `__slots__` |
| caching, permissions, lazy access | Proxy | `@cache`, `cached_property` |
| several independent checks in turn | Chain of Responsibility | a list of functions |
| undo, a queue, a log of actions | Command | `partial`, a closure |
| a small language of rules | Interpreter | an expression tree, `ast` |
| going through your own collection | Iterator | a generator |
| everyone talks to everyone | Mediator | a use case, a bus |
| returning to an earlier state | Memento | a `frozen` dataclass |
| one event, many reactions | Observer | a list of callbacks, Message Bus |
| the same order of steps, different details | Template Method | a skeleton function, `with` |
| many operations on a stable hierarchy | Visitor | `singledispatch`, `match` |
| business logic mixed with SQL and HTTP | clean architecture | ports and adapters |

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    Q0{"is there a real pain<br>in the code?"}
    NO["do not use a pattern<br>YAGNI"]
    Q1{"is the problem<br>in creation?"}
    Q2{"is the problem in<br>combining objects?"}
    C["creational<br>section 4"]
    S["structural<br>section 5"]
    B["behavioral<br>section 6"]
    F{"is a function<br>enough?"}
    PY["Pythonic form"]
    CL["classic form"]
    Q0 -- no --> NO
    Q0 -- yes --> Q1
    Q1 -- yes --> C
    Q1 -- no --> Q2
    Q2 -- yes --> S
    Q2 -- no --> B
    C --> F
    S --> F
    B --> F
    F -- yes --> PY
    F -- no --> CL

    class Q0,Q1,Q2,F decision
    class NO error
    class C,S,B step
    class PY,CL success
```

**An example: start at the receipt.** "What changes when Iryna adds a bicycle courier?" asks Maksym. Anna lists the delivery price, the checkout screen and the member discount. Only the delivery price needs a new rule.

A member buys goods worth 200 UAH and pays 30 UAH for delivery. A 10% discount on the goods gives 210 UAH. The same discount on everything gives 207 UAH. Decide which receipt is correct before you name a pattern.

| Question | Design to try | Smallest useful test |
|---|---|---|
| Which price rule applies? | [Strategy](patterns/pattern_03_strategy.md) | The same basket, two rules |
| Can two decisions vary independently? | [Composition](patterns/pattern_03_composition.md) | Two discounts crossed with two delivery modes |
| Must every quote run the same checks? | [Template Method](patterns/pattern_01_template_method.md) | A negative distance in every implementation |
| Who can reject a repeated action? | [State machine](patterns/pattern_01_state_machine.md) | Collect the same order twice |
| How can a test avoid an external provider? | [Dependency injection](patterns/pattern_01_dependency_injection.md) | Record one outgoing request |

**Decide when to stop.** For a single fixed fee, write a function and a test. Add another abstraction when you can name the second behavior or the rule it protects. Now add bicycle delivery to your own code. Which existing files did you have to edit? More small examples to compare with are in [Patterns by problem](patterns/index.md).

---

## 10. Clean code: smells, antipatterns, and when a pattern is not needed

Patterns answer the question "how do I arrange this?". **Clean code** (Robert Martin, *Clean Code*, 2008) answers the question "how do I see that something is arranged badly?". Its list of **code smells** (marked G1–G36 in chapter 17 of the book) is the best detector of places that need a pattern.

### 10.1. What clean code is

Martin collected definitions from several authors. Bjarne Stroustrup: clean code is **elegant and efficient**, its logic is **straightforward**, so that it is hard for bugs to hide; dependencies are **minimal**; error handling is **complete**; and it **does one thing well**. Dave Thomas adds: code without tests cannot be clean.

Kent Beck's **four rules of simple design** (in order of importance):

1. it passes all the tests;
2. it contains no duplication;
3. it expresses the intent of the programmer;
4. it has as few classes and methods as possible.

The fourth rule directly forbids "patterns for the sake of patterns".

### 10.2. Smells that patterns cure

#### G23: "one switch per type"

For each kind of choice in a program there should be **no more than one** `switch`/`if-elif`, and it should create polymorphic objects that do everything else themselves. This is exactly step 2 of the refactoring (section 8.4): `if kind == …` was replaced by one choice, inside the factory.

#### G14: Feature Envy

A method uses the data of **another** object more often than its own: it "envies" that object. The cure is to move the method to where the data is.

```python
class Order:
    def __init__(self, items, discount):
        self.items, self.discount = items, discount


class ReceiptBad:
    def total(self, order):                    # ❌ everything comes from order
        s = sum(price for _, price in order.items)
        return s - s * order.discount // 100


class OrderGood:
    def __init__(self, items, discount):
        self.items, self.discount = items, discount

    def total(self):                           # ✅ the method lives next to its data
        s = sum(price for _, price in self.items)
        return s - s * self.discount // 100


items = [("borscht", 120), ("uzvar", 35)]
print(ReceiptBad().total(Order(items, 10)), OrderGood(items, 10).total())
```

```text
140 140
```

#### The Law of Demeter: "talk only to your friends"

A method may call the methods of its own object, of its parameters, of objects that it created itself, and of its own attributes. But it may **not** call the methods of objects that these "friends" returned. The chain `a.b().c().d()` is a "train wreck": the code knows the inner structure of three classes that are not its own.

```python
class Phone:
    def __init__(self, number):
        self.number = number


class Driver:
    def __init__(self, phone):
        self._phone = phone

    def contact(self):                         # ✅ the driver knows how to be contacted
        return self._phone.number


class Delivery:
    def __init__(self, driver):
        self.driver = driver


d = Delivery(Driver(Phone("+380671112233")))
print(d.driver._phone.number)                  # ❌ we know the structure of Driver and Phone
print(d.driver.contact())                      # ✅ we know only the interface of Driver
```

```text
+380671112233
+380671112233
```

Facade and Mediator are the Law of Demeter at the level of subsystems.

#### Command–Query Separation (CQS)

A method either **changes** state (a command, returns `None`) or **answers** a question (a query, changes nothing). `list.sort()` is a command, `sorted()` is a query. A method `set_status("x")` that returns `True`/`False` makes the reader guess: "is this a check or a change?". At the level of architecture CQS becomes CQRS (section 7.6).

#### Temporal Coupling

Methods must be called in a certain order, but the code does not show it: `builder.reset(); builder.load(); builder.run()`. The cure is to make the order explicit: the result of one step becomes an argument of the next one, or a Template Method fixes the order in one method.

#### The antisymmetry of data and objects

| | Objects (classes with behavior) | Data structures (dict, dataclass without methods) |
|---|---|---|
| Do they hide data? | yes, they show operations | no, they show data |
| Easy to add… | **a new type** (a new class, the same interface) | **a new operation** (a new function) |
| Hard to add… | a new operation (in all the classes) | a new type (in all the functions) |

Neither of them is the "right" one: choose by what will change more often. Visitor is an attempt to get the advantages of data structures in the world of objects (an operation is easy to add); State and Strategy are the opposite.

### 10.3. Antipatterns

| Antipattern | Sign | Cure |
|---|---|---|
| **God Object** | a class of 2000 lines that knows everything: `DeliveryService` from section 8 before the refactoring, if it keeps growing | SRP, Facade + services, Repository |
| **Singletonitis** | "it is handy to get it from anywhere" → global state everywhere | Dependency Injection, composition root |
| **Golden Hammer** | "I have just learned Visitor, so now it is everywhere" | the rule "start from the pain", section 9 |
| **Speculative Generality** | interfaces and factories "for the future" that have one implementation | YAGNI; add the abstraction when a second implementation appears |
| **Anemic Model** | entity classes are only fields, and all the logic is in "managers" | move the rules into the entities (the cure for Feature Envy) |
| **Lasagna** | more layers than content: controller → service → manager → repository → DAO for one `SELECT` | clean architecture "as needed" (section 1.9) |
| **Poltergeist** | a class that lives for a moment and only passes a call on | delete it, call directly |
| **Copy-paste** | identical blocks with small differences | Template Method, Strategy, a function |

Three short rules that hold back excess:

- **YAGNI** (You Aren't Gonna Need It): do not write what nobody has asked for yet;
- **KISS** (Keep It Simple): the simplest solution that works;
- **DRY** (Don't Repeat Yourself): one piece of knowledge in one place; but two similar lines are not yet duplicated knowledge.

### 10.4. Clean tests: F.I.R.S.T.

Patterns make code **testable** (ports, fakes, DI). The tests themselves must be clean too:

| Letter | Requirement | How patterns help |
|---|---|---|
| **F**: Fast | milliseconds | `FakeRepository` instead of a database |
| **I**: Independent | tests do not depend on each other | no singletons with state; each test builds its own objects |
| **R**: Repeatable | the same result anywhere | time, network, randomness go through ports |
| **S**: Self-validating | a "yes/no" result, without reading logs | `assert`, not `print` |
| **T**: Timely | written together with the code | TDD: test → code → refactoring |

---

## 11. Patterns in the Python standard library

You already use patterns every day:

| Where | Pattern |
|---|---|
| `sorted(key=...)`, `min/max(key=...)` | Strategy |
| `for`, `iter()`, `next()`, generators | Iterator |
| `@functools.wraps`, `@property`, `@staticmethod` | Decorator |
| `functools.cache`, `lru_cache`, `cached_property` | Proxy (caching), Flyweight |
| `functools.partial` | Command |
| `functools.singledispatch` | Visitor |
| `copy.copy`, `copy.deepcopy` | Prototype |
| importing a module, `logging.getLogger("name")` | Singleton (one logger per name) |
| the `logging.Handler` objects of a logger | Observer + Chain (records are passed to the parent loggers) |
| `with open(...)`, `contextlib.contextmanager` | Template Method ("prepare → act → clean up"), Unit of Work |
| `dict.fromkeys`, `datetime.fromtimestamp`, `int.from_bytes` | Factory Method (alternative constructors) |
| `io.TextIOWrapper` over a byte stream | Decorator / Adapter |
| `unittest.TestCase` (`setUp` → `test_*` → `tearDown`) | Template Method |
| `ast.NodeVisitor` | Visitor, Interpreter |
| `collections.abc.Mapping` (implement 3 methods and get the rest) | Template Method |
| `threading.Lock` in `with` | Proxy for a resource |
| Django signals (`post_save`) | Observer |
| Django middleware, FastAPI middleware | Chain of Responsibility |
| Django class-based views (`dispatch` → `get`/`post`) | Template Method |
| FastAPI `Depends`, `dependency_overrides` | Dependency Injection, composition root |
| SQLAlchemy `Session` | Unit of Work + Identity Map |

---

## 12. Check yourself

### 12.1. Short questions

1. What is the difference between a class diagram and a sequence diagram? Which of them will you draw to explain Observer?
2. How do you show in Mermaid: "a `Menu` is made of `Dish` objects, and a dish does not exist without a menu"? And "a restaurant has couriers, but a courier also lives without the restaurant"?
3. State the dependency rule of clean architecture. Why should `domain/order.py` not import `sqlite3`?
4. What are a port and an adapter? Give a pair from "Smachno + Taxi".
5. How does Factory Method differ from Abstract Factory in its mechanism (inheritance or composition)?
6. Name two traps of the classic singleton through `__new__` and two Pythonic ways to avoid them.
7. Adapter, Decorator and Proxy look the same. What makes each one different?
8. State or Strategy: who changes the current behavior object in each of them?
9. How does the push model of Observer differ from the pull model? What is `weakref.WeakSet` for?
10. Give an example that breaks the Liskov principle and explain how to fix it by splitting the contract.
11. What is a Unit of Work, and why is it convenient to make it a context manager in Python?
12. What is the smell "Feature Envy" (G14)? Which refactoring cures it?
13. What does the rule "one switch" (G23) mean? Which refactoring step in section 8 applies it?
14. What does F.I.R.S.T. stand for? How does `FakeRepository` help with two of these letters?
15. Name Kent Beck's four rules of simple design. Which of them holds back "patterns for the sake of patterns"?
16. Which four conditions must hold at the same time for a deadlock? (hint: [Introduction to concurrency](https://nikoriak.dev/python-fundamentals/en/07_concurrency/01_concurrency_intro/))

<details markdown="1">
<summary>Answers</summary>

1. A class diagram shows **structure** (who knows whom); a sequence diagram shows **behavior over time** (who calls whom). Observer needs both: the class diagram to show `Subject o-- Observer`, the sequence diagram to show the loop `notify → update`.
2. `Menu *-- Dish` (composition, a filled diamond) and `Restaurant o-- Courier` (aggregation, an empty diamond).
3. Dependencies in the code point only inward. If the domain imports `sqlite3`, any change of the database touches the business rules, and a test of the rules needs a database.
4. A port is an interface that the inner circle declares (`OrderRepository` with `add`); an adapter is an implementation in the outer circle (`SqliteOrderRepository`, `FakeRepo`).
5. Factory Method uses inheritance: a subclass of the creator overrides a method. Abstract Factory uses composition: a factory object is passed to the client, and it creates a whole family.
6. `__init__` is called on every `Settings()` and overwrites the state; a subclass inherits the parent's `_instance`. To avoid this: a module or a `@cache` function (and also a metaclass with a separate instance for each class).
7. Adapter **changes** the interface; Decorator has the same interface + **new behavior**; Proxy has the same interface + **access control** (cache, permissions, laziness).
8. In Strategy the **client** chooses the strategy and puts it in; in State the **state itself** decides which state is next (`order.state = Cooking()`).
9. Push: the publisher passes all the data as arguments; pull: it passes itself, and the subscriber reads what it needs. A `WeakSet` does not keep subscribers alive when the rest of the program has forgotten them, so there is no memory leak.
10. `ArchivedReceipt(Receipt)` raises an exception in `save()`. The fix: a base `ReadableReceipt` (only `show`), with `Receipt` and `ArchivedReceipt` as separate classes; `save_all` accepts only `Receipt`.
11. An atomic group of changes: either `commit` or `rollback`. `__exit__` is always called, even when there is an exception, so it is impossible to "forget the rollback".
12. A method works with the data of another object more than with its own. The cure is to move the method into the class whose data it uses (Move Method).
13. For each kind of choice, no more than one `switch`/`if-elif`, which creates polymorphic objects. In section 8 this is step 2, the factory with a registry.
14. Fast, Independent, Repeatable, Self-validating, Timely. A fake makes tests fast (F) and repeatable (R): no database and no network.
15. Passes the tests; no duplication; expresses intent; as few classes and methods as possible. The fourth one holds back unnecessary abstractions.
16. Mutual exclusion; hold and wait; no preemption; circular wait. It is enough to break one of them, for example by always taking the locks in the same order.

</details>

### 12.2. Practical tasks

1. **UML.** Draw a class diagram for `DeliveryService`, `Order` and `Delivery` from the chapter "Classes and instances", with multiplicities. Which relationships are composition, and which are association?
2. **Strategy.** Add a "weekend" tariff (−10%, a decorator) to section 8.3 and check that `promo(weekend(night(taxi)))` is calculated correctly.
3. **State.** Add the state "returned" after "delivered" (the event `return`) to the transition table in section 8.5. Update the state diagram so that it matches the code again.
4. **Observer.** Rewrite `Events` from section 8.7 so that the subscribers are stored in a `weakref.WeakSet` (hint: lambda functions will then disappear at once. Why? How can you get around it?).
5. **Clean architecture.** Split the code from section 1.1 into the packages `domain/`, `application/`, `adapters/` and `main.py`, and check with a search that there is no `import sqlite3` in `domain/`.
6. **Titanic.** Add a specification `Spec.between(attr, low, high)` and compute the survival of class 3 passengers aged from 18 to 40.

### 12.3. Essay topics (a longer answer)

1. **Quality debt.** How does neglecting code quality for the sake of fast releases make a team less productive? Describe the mechanism using `DeliveryService` from section 8: what will happen to it after ten new requirements without refactoring?
2. **Objects or data structures.** Using the antisymmetry (10.2), describe a situation in "Smachno + Taxi" where the procedural approach (dataclass + functions) is better than a class hierarchy, and the other way around.
3. **Tests as the freedom to change.** Argue for the claim "code without tests cannot be clean". How do the ports and fakes from section 1 make the refactoring from section 8 safe?
4. **Concurrency.** Why is clean concurrent code harder to write? How are the thread-safe singleton (4.5) and the readers–writers problem connected with the chapter on concurrency?
5. **Creation separate from use.** How do the composition root (7.9) and Dependency Injection let you avoid designing everything in advance (BDUF) and grow the architecture step by step?

---

## 13. Glossary

| Term | Meaning |
|---|---|
| **Aggregate** | a cluster of objects around a root entity that changes as a whole in one transaction |
| **Adapter** (in architecture) | an implementation of a port in the outer circle: a database repository, an API client, an HTTP route |
| **Antisymmetry of data and objects** | objects hide data and show operations (a type is easy to add); data structures show data (an operation is easy to add) |
| **AOP** (aspect-oriented programming) | separating cross-cutting concerns (logging, transactions) from business logic; in Python, mostly decorators |
| **BDUF** (Big Design Up Front) | detailed design of the whole architecture before any code is written; the opposite of evolutionary architecture |
| **Deadlock** | threads wait forever for resources held by each other |
| **Dependency Injection** (DI) | an object receives its dependencies from outside (as parameters) and does not create them itself |
| **Law of Demeter** | a method talks only to its "friends": itself, its parameters, its own attributes and the objects it created |
| **Code smell** | a sign in the code that points to a deeper problem in its structure |
| **Cohesion** | how much the methods of a class work with the same fields; high is good |
| **Coupling** | how much modules depend on each other; low is good |
| **Invariant** | a rule that is always true for an object (balance ≥ 0) |
| **Encapsulation** | hiding state and details behind an interface, so that an object cannot become invalid |
| **Composition Root** | the only place (`main.py`, `bootstrap.py`) where concrete adapters are put into the ports |
| **CQS / CQRS** | separating commands (they change) from queries (they read): at the level of a method / at the level of architecture |
| **DDD** | Domain-Driven Design: the code models the domain in the domain's own language |
| **Value Object** | an immutable object whose identity is the values of all its attributes (`Money(120)`) |
| **Entity** | an object with an identifier and a life cycle (`Order("A-1")`) |
| **F.I.R.S.T.** | requirements for tests: Fast, Independent, Repeatable, Self-validating, Timely |
| **Feature Envy** (G14) | a method uses the data of another class more often than its own |
| **Functional interface** | a contract with one operation; in Python, `Callable` or a `Protocol` with `__call__` |
| **Message Bus** | a dispatcher that delivers commands and events to the registered handlers |
| **Design pattern** | a named typical solution to a repeated design problem, with known consequences |
| **Port** | an interface that the inner circle declares to reach the outside world |
| **Dependency rule** | in clean architecture, dependencies in the code point only inward |
| **Protocol** (`typing.Protocol`) | a structural contract: any class with the required methods fits, without inheritance |
| **Refactoring** | a change to the internal structure of code without a change in its external behavior |
| **Repository** | an abstraction of storage as a collection in memory: `add`, `get` |
| **Service layer** | use cases that orchestrate the model, the repositories and the UoW |
| **SOLID** | five principles of object-oriented design: SRP, OCP, LSP, ISP, DIP |
| **Temporal coupling** | functions must be called in a certain order, but the code does not express it |
| **Unit of Work** | an atomic group of changes: `commit` everything or `rollback` everything |
| **UML 2** | a standard language of software diagrams: 14 types; the everyday ones are class, sequence, state and activity diagrams |
| **YAGNI / KISS / DRY** | do not do what is not needed / keep it simple / one piece of knowledge in one place |

---

## 14. Sources

**Books**

- E. Gamma, R. Helm, R. Johnson, J. Vlissides. *Design Patterns: Elements of Reusable Object-Oriented Software* (1994): the original source of the 23 GoF patterns.
- E. Freeman, E. Robson. *Head First Design Patterns* (2nd ed., 2020): the most accessible introduction; it also covers the simple factory.
- R. Martin. *Clean Code* (2008): smells G1–G36, F.I.R.S.T., the Law of Demeter, CQS.
- R. Martin. *Clean Architecture* (2017): the circles, the dependency rule, SOLID at the level of components.
- H. Percival, B. Gregory. *Architecture Patterns with Python* (2020): Repository, UoW, Service Layer, Message Bus, CQRS in Python; free to read at [cosmicpython.com](https://www.cosmicpython.com/).
- E. Evans. *Domain-Driven Design* (2003): Entity, Value Object, Aggregate.
- M. Fowler. *Patterns of Enterprise Application Architecture* (2002) and *Refactoring* (2nd ed., 2018).
- L. Ramalho. *Fluent Python* (2nd ed., 2022): the chapters on patterns with first-class functions.

**Online**

- [refactoring.guru/design-patterns](https://refactoring.guru/design-patterns): 22 of the 23 patterns (all except Interpreter), with diagrams and Python examples.
- [python-patterns.guide](https://python-patterns.guide/): Brandon Rhodes on which GoF patterns are not needed in Python and what to use instead.
- [Mermaid: Class diagrams](https://mermaid.js.org/syntax/classDiagram.html), [Sequence diagrams](https://mermaid.js.org/syntax/sequenceDiagram.html), [State diagrams](https://mermaid.js.org/syntax/stateDiagram.html).
- [UML 2.5.1, the OMG specification](https://www.omg.org/spec/UML/2.5.1/).
- [PEP 544: Protocols](https://peps.python.org/pep-0544/).
- A. Cockburn. [Hexagonal Architecture](https://alistair.cockburn.us/hexagonal-architecture/).

---

## Next

The next page in the menu is [How Python looks up an attribute](https://nikoriak.dev/python-fundamentals/en/05_oop/getattribute/): Anna already knows three sources of `obj.attr` (`__dict__`, `@property` and a descriptor), and Maksym joins them into one algorithm. After it comes the [map of the patterns in this book](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/), with small worked examples from Anna's café.
