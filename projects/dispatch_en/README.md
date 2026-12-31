# dispatch: the dispatch office "Smachno + Taxi"

The project of the book chapter [The package `dispatch`](https://nikoriak.dev/python-fundamentals/en/06_algorithms/17d_dispatch_package/). This is the English edition of [`projects/dispatch`](../dispatch/): the same code and the same tests, with English messages and Latin names.

## One shift at Smachno

Anna promised Maksym a walk through the park once they handed the desk over to Iryna. All 57 original tests passed. Iryna handed them three urgent tickets in this order.

| Ticket | Deadline |
| --- | --- |
| 3 | 09:30 |
| 9 | 09:10 |
| 7 | 09:30 |

“Earliest deadline first. For equal times the lower number wins,” she reminded them.

The old heap keyed only by `order.deadline` returned 9, 7, 3.

“**The times are right and the queue is wrong. What can’t my test see?**”

<details>
<summary>Maksym’s hint</summary>

Cover numbers 3 and 7. What changes in the sequence of times if you swap those tickets?

</details>

“Nothing. I’ll check the numbers and give the heap a pair containing the deadline and number.”

“That’s a composite key. An arrival counter would preserve call order. Here the number breaks ties.”

**Your shift.** Reverse the calls. Now type `Park 1`. Can it be a complete address and the start of `Park 12`? With two cache slots, predict how many prices we compute for `A B A C A B`. Which ticket will Ostap get after assignment 425 is undone if urgent order 427 is waiting?

Run `python -m pytest tests/test_shift.py -v` from the project directory. The first test checks all six permutations through `Dispatcher`. The second combines address suggestions, pricing, undo and reassignment.

<details>
<summary>Check your prediction</summary>

9, 3, 7 in every arrival order. A trie node can end an address and have children. Expect four price calculations and two hits. Ostap gets 425, then 427 and regular ticket 426.

</details>

```text
dispatch/
├── __init__.py          Order, Dispatcher: the public interface of the package
├── __main__.py          a demo: python -m dispatch
├── models.py            Order, an immutable record (@dataclass(frozen=True))
├── pricing.py           estimate_price, a "slow" calculation of a route price
├── service.py           Dispatcher, collects all the structures in one service
└── structures/
    ├── errors.py        EmptyError(LookupError)
    ├── stack.py         Stack    LIFO: undoing actions
    ├── queue.py         Queue    FIFO on a deque: ordinary orders
    ├── heap.py          MinHeap  a heap: urgent orders by deadline
    ├── trie.py          Trie     a prefix tree: autocompletion of addresses
    └── lru.py           LRUCache a cache of route prices on OrderedDict
tests/                   59 pytest tests
```

## Run it

```bash
cd projects/dispatch_en
python -m dispatch                 # the demo
pip install pytest pytest-cov      # in an activated environment
python -m pytest -v                # 59 tests
python -m pytest --cov=dispatch --cov-report=term-missing
```

## Try to break it

Change one of the structures and see which test fails:

- in `Stack.pop` replace `self._items.pop()` with `self._items.pop(0)`;
- in `MinHeap` replace `<` in `_less` with `<=` and with `>`: which of them breaks the heap?
- in `LRUCache.get` remove `move_to_end`: the cache becomes FIFO instead of LRU;
- in `Dispatcher.next_order` swap the checks of `_urgent` and `_regular`.
