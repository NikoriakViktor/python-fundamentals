import pytest

from dispatch.structures import LRUCache, Trie


def test_trie_prefix_search_sorted(addresses):
    trie = Trie(addresses)
    assert trie.starts_with("Khr") == ["Khreshchatyk, 1", "Khreshchatyk, 22"]
    assert trie.starts_with("Ky") == []


def test_trie_contains_only_whole_words(addresses):
    trie = Trie(addresses)
    assert "Khoryva, 5" in trie
    assert "Khoryva" not in trie


def test_trie_counts_unique_words():
    trie = Trie(["Podil", "Podil", "Pozniaky"])
    assert len(trie) == 2
    assert list(trie) == ["Podil", "Pozniaky"]


def test_trie_limit(addresses):
    assert Trie(addresses).starts_with("", limit=2) == ["Khoryva, 5", "Khreshchatyk, 1"]


def test_lru_evicts_least_recently_used():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.get("a")          # a has just been used
    cache.put("c", 3)       # no room: we throw out b
    assert "b" not in cache
    assert cache.keys() == ["a", "c"]


def test_lru_counts_hits_and_misses():
    cache = LRUCache(1)
    cache.put("a", 1)
    assert cache.get("a") == 1
    assert cache.get("x", "none") == "none"
    assert (cache.hits, cache.misses) == (1, 1)


def test_lru_update_existing_key_keeps_size():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("a", 10)
    assert len(cache) == 1
    assert cache.get("a") == 10


def test_lru_capacity_must_be_positive():
    with pytest.raises(ValueError):
        LRUCache(0)
