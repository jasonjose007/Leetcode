# Valid Anagram
# Platform: LeetCode
# Difficulty: Easy
# Topics: Hash Table, String, Sorting

"""
This solution first checks if the lengths of both strings are equal, immediately returning `false` if they are not. It then uses Python's `Counter` to generate frequency maps of the characters in each string and compares them for equality. The time complexity is $O(N)$ and the space complexity is $O(1)$ (or $O(K)$, where $K$ is the number of unique characters, which is bounded by the fixed alphabet size).
"""

from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        return Counter(s) == Counter(t)