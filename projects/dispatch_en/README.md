# dispatch: the dispatch office "Smachno + Taxi"

The project of the book chapter [The package `dispatch`](https://nikoriak.dev/python-fundamentals/en/06_algorithms/17d_dispatch_package/). This is the English edition of [`projects/dispatch`](../dispatch/): the same code and the same tests, with English messages and Latin names.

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
tests/                   57 pytest tests
```

## Run it

```bash
cd projects/dispatch_en
python -m dispatch                 # the demo
pip install pytest pytest-cov      # in an activated environment
python -m pytest -v                # 57 tests
python -m pytest --cov=dispatch --cov-report=term-missing
```

## Try to break it

Change one of the structures and see which test fails:

- in `Stack.pop` replace `self._items.pop()` with `self._items.pop(0)`;
- in `MinHeap` replace `<` in `_less` with `<=` and with `>`: which of them breaks the heap?
- in `LRUCache.get` remove `move_to_end`: the cache becomes FIFO instead of LRU;
- in `Dispatcher.next_order` swap the checks of `_urgent` and `_regular`.
