# Number of Good Pairs
# Platform: LeetCode
# Difficulty: Easy
# Topics: Array, Hash Table, Math, Counting

"""
This solution uses a frequency-counting approach by creating a hash map (via `Counter`) to tally the occurrences of each number in the list. It then calculates the number of "good pairs" for each unique number using the combination formula $c(c-1)/2$ and sums these values together. The algorithm runs in $O(n)$ time and $O(n)$ space, where $n$ is the number of elements in `nums`.
"""

class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        from collections import Counter
        counts = Counter(nums)
        return sum(c * (c - 1) // 2 for c in counts.values())