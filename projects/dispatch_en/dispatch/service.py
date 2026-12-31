from dispatch.pricing import estimate_price
from dispatch.structures import EmptyError, LRUCache, MinHeap, Queue, Stack, Trie


class Dispatcher:
    """A dispatch office: takes orders, gives them to couriers, can undo an action.

    Every structure answers one question:
      Queue    is for ordinary orders: who came earlier is served earlier;
      MinHeap  is for urgent ones: the earliest deadline goes first;
      Stack    is the history of actions for "undo" (and returned orders);
      Trie     is for the autocompletion of addresses;
      LRUCache is for route prices, so as not to ask a slow service twice.
    """

    def __init__(self, addresses=(), price_function=estimate_price, cache_size=3):
        self._regular = Queue()
        self._urgent = MinHeap(key=lambda order: (order.deadline, order.order_id))
        self._returned = Stack()          # cancelled assignments are given out first
        self._history = Stack()
        self._addresses = Trie(addresses)
        self._price_function = price_function
        self._prices = LRUCache(cache_size)
        self._assigned = {}               # courier -> list of orders

    # --- orders -------------------------------------------------------

    def receive(self, order, urgent=False):
        if urgent:
            if order.deadline is None:
                raise ValueError(f"urgent order #{order.order_id} without a deadline")
            self._urgent.push(order)
        else:
            self._regular.enqueue(order)

    def next_order(self):
        """Who is next: a returned one → the most urgent → the oldest ordinary one."""
        if self._returned:
            return self._returned.pop()
        if self._urgent:
            return self._urgent.pop()
        if self._regular:
            return self._regular.dequeue()
        raise EmptyError("no orders")

    def assign(self, courier):
        order = self.next_order()
        self._assigned.setdefault(courier, []).append(order)
        self._history.push((courier, order))
        return order

    def undo(self):
        """Undo the last assignment: the order comes back and will be given out first."""
        courier, order = self._history.pop()
        self._assigned[courier].remove(order)
        self._returned.push(order)
        return courier, order

    def assigned_to(self, courier):
        return list(self._assigned.get(courier, []))

    def __len__(self):
        """How many orders are waiting for a courier."""
        return len(self._returned) + len(self._urgent) + len(self._regular)

    # --- addresses and prices ----------------------------------------------------

    def suggest(self, prefix, limit=5):
        return self._addresses.starts_with(prefix, limit)

    def route_price(self, origin, destination):
        key = (origin, destination)
        price = self._prices.get(key)
        if price is None:
            price = self._price_function(origin, destination)
            self._prices.put(key, price)
        return price

    @property
    def cache_stats(self):
        return {"hits": self._prices.hits, "misses": self._prices.misses, "size": len(self._prices)}

    def __repr__(self):
        return f"Dispatcher(waiting={len(self)}, addresses={len(self._addresses)})"
