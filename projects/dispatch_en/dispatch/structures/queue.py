from collections import deque

from dispatch.structures.errors import EmptyError


class Queue:
    """A queue (FIFO): first come, first served.

    A deque is inside: adding to the end and taking from the start are O(1).
    In an ordinary list list.pop(0) shifts all the elements, O(n).
    """

    def __init__(self, items=()):
        self._items = deque(items)

    def enqueue(self, item):
        self._items.append(item)

    def dequeue(self):
        if not self._items:
            raise EmptyError("the queue is empty")
        return self._items.popleft()

    def peek(self):
        if not self._items:
            raise EmptyError("the queue is empty")
        return self._items[0]

    def __len__(self):
        return len(self._items)

    def __bool__(self):
        return bool(self._items)

    def __iter__(self):
        """From the head to the tail, in the order of serving."""
        return iter(self._items)

    def __repr__(self):
        return f"Queue({list(self._items)!r})"
