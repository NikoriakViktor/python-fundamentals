from collections import OrderedDict


class LRUCache:
    """A cache for capacity records; when there is no room, it throws out the least recently used one.

    OrderedDict remembers the order: the oldest is at the start, the freshest is at the end.
    get and put are O(1).
    """

    def __init__(self, capacity):
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self.capacity = capacity
        self._data = OrderedDict()
        self.hits = 0
        self.misses = 0

    def get(self, key, default=None):
        if key not in self._data:
            self.misses += 1
            return default
        self.hits += 1
        self._data.move_to_end(key)          # just used, so it goes to the end
        return self._data[key]

    def put(self, key, value):
        if key in self._data:
            self._data.move_to_end(key)
        self._data[key] = value
        if len(self._data) > self.capacity:
            self._data.popitem(last=False)   # the oldest, from the start

    def __contains__(self, key):
        """A check that changes neither the order nor the statistics."""
        return key in self._data

    def __len__(self):
        return len(self._data)

    def keys(self):
        """The keys from the oldest to the freshest."""
        return list(self._data)

    def __repr__(self):
        return f"LRUCache(capacity={self.capacity}, keys={self.keys()!r})"
