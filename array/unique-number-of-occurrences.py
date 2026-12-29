# Unique Number of Occurrences
# Platform: LeetCode
# Difficulty: Easy
# Topics: Array, Hash Table

"""
This solution uses `Counter` to count the frequency of each number in the input array and extracts those frequencies into a list. It then compares the length of this frequency list to the length of its `set`, returning `true` if they are equal, which proves all occurrence counts are unique. The time and space complexity are both $O(n)$, where $n$ is the number of elements in the array, because storing and processing the counts and unique frequencies requires linear time and space relative to the input size.
"""

from collections import Counter

class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        counts = Counter(arr)
        freqs = list(counts.values())
        return len(freqs) == len(set(freqs))