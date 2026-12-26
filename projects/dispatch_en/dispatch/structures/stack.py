from dispatch.structures.errors import EmptyError


class Stack:
    """A stack (LIFO): put last, taken first. All the operations are O(1)."""

    def __init__(self, items=()):
        self._items = list(items)       # the top of the stack is the end of the list

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if not self._items:
            raise EmptyError("the stack is empty")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise EmptyError("the stack is empty")
        return self._items[-1]

    def __len__(self):
        return len(self._items)

    def __bool__(self):
        return bool(self._items)

    def __iter__(self):
        """From the top to the bottom, in the order in which pop() will take them."""
        return reversed(self._items)

    def __repr__(self):
        return f"Stack({self._items!r})"
