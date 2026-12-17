# Design HashSet
# Platform: LeetCode
# Difficulty: Easy
# Topics: Array, Hash Table, Linked List, Design, Hash Function

"""
This solution uses separate chaining, a hash-based collision resolution technique, where keys are distributed into a fixed number of buckets (lists) using the modulo operator as a hash function. To `add`, `remove`, or check if the set `contains` a key, the algorithm computes the hash to find the correct bucket and then performs a linear scan on that specific list. The time complexity is $O(N/K)$ on average (where $N$ is the number of keys and $K$ is the number of buckets, $1000$) and $O(N)$ in the worst case, while the space complexity is $O(K + N)$ to store the buckets and elements.
"""

class MyHashSet:

    def __init__(self):
        self.buckets = 1000
        self.items = [[] for _ in range(self.buckets)]

    def _hash(self, key: int) -> int:
        return key % self.buckets

    def add(self, key: int) -> None:
        h = self._hash(key)
        if key not in self.items[h]:
            self.items[h].append(key)

    def remove(self, key: int) -> None:
        h = self._hash(key)
        if key in self.items[h]:
            self.items[h].remove(key)

    def contains(self, key: int) -> bool:
        h = self._hash(key)
        return key in self.items[h]