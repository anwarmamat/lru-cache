from collections import OrderedDict


class LRUCache:
    """
    Simple LRU (Least Recently Used) cache implementation.
    Supports get/put operations in O(1) average time.
    """

    def __init__(self, capacity: int):
        if capacity <= 0:
            raise ValueError("Capacity must be positive")

        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        """
        Return value if key exists, else return -1.
        Updates recency if key exists.
        """
        if key not in self.cache:
            return -1

        value = self.cache.pop(key)
        self.cache[key] = value  # re-insert as most recent
        return value

    def put(self, key, value):
        """
        Insert or update value.
        Evicts least recently used item if capacity exceeded.
        """
        if key in self.cache:
            self.cache.pop(key)

        elif len(self.cache) >= self.capacity:
            # Evict least recently used (first item)
            self.cache.popitem(last=False)

        self.cache[key] = value

    def size(self):
        """Return current number of items in cache."""
        return len(self.cache)

    def __contains__(self, key):
        return key in self.cache