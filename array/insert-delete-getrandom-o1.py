# Insert Delete GetRandom O(1)
# Platform: LeetCode
# Difficulty: Medium
# Topics: Array, Hash Table, Math, Design, Randomized

"""
This algorithm combines a dynamic array (for $O(1)$ random access by index) with a hash map that maps each value to its array index for $O(1)$ lookups. To remove an element in constant time, it swaps the target element with the last element in the array, updates the swapped element's index in the map, and pops the end of the array. Consequently, all operations (`insert`, `remove`, `getRandom`) achieve an average **$O(1)$ time complexity** with **$O(n)$ space complexity**, where $n$ is the number of elements stored.
"""

import random

class RandomizedSet:

    def __init__(self):
        self.val_to_index = {}
        self.vals = []

    def insert(self, val: int) -> bool:
        if val in self.val_to_index:
            return False
        self.val_to_index[val] = len(self.vals)
        self.vals.append(val)
        return True

    def remove(self, val: int) -> bool:
        if val not in self.val_to_index:
            return False
        idx = self.val_to_index[val]
        last_val = self.vals[-1]
        self.vals[idx] = last_val
        self.val_to_index[last_val] = idx
        self.vals.pop()
        del self.val_to_index[val]
        return True

    def getRandom(self) -> int:
        return random.choice(self.vals)