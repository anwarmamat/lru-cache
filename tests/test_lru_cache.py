import pytest
from lru_cache import LRUCache


def test_basic_put_get():
    cache = LRUCache(2)
    cache.put("a", 1)
    assert cache.get("a") == 1


def test_missing_key():
    cache = LRUCache(2)
    assert cache.get("missing") == -1


def test_invalid_capacity():
    with pytest.raises(ValueError):
        LRUCache(0)
    with pytest.raises(ValueError):
        LRUCache(-1)


def test_update_existing_key():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("a", 99)
    assert cache.get("a") == 99
    assert cache.size() == 1


def test_eviction_of_least_recently_used():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("c", 3)  # evicts "a" (least recently used)
    assert cache.get("a") == -1
    assert cache.get("b") == 2
    assert cache.get("c") == 3
    assert cache.size() == 2


def test_get_updates_recency():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.get("a")     # "a" is now most recently used
    cache.put("c", 3)  # evicts "b" instead of "a"
    assert cache.get("a") == 1
    assert cache.get("b") == -1
    assert cache.get("c") == 3


def test_update_does_not_evict():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("a", 10)  # update, not insert -> no eviction
    assert cache.size() == 2
    assert cache.get("a") == 10
    assert cache.get("b") == 2


def test_size():
    cache = LRUCache(3)
    assert cache.size() == 0
    cache.put("a", 1)
    assert cache.size() == 1
    cache.put("b", 2)
    assert cache.size() == 2


def test_contains():
    cache = LRUCache(2)
    cache.put("a", 1)
    assert "a" in cache
    assert "b" not in cache