# Sum of Unique Elements
# Platform: LeetCode
# Difficulty: Easy
# Topics: Array, Hash Table, Counting

"""
This Python solution uses the `Counter` class from the `collections` module to tally the frequency of each number in the input list. It then iterates through the unique elements, filtering for those with a count of exactly one, and returns their sum using a generator expression. The time complexity is $O(N)$ and the space complexity is $O(N)$ to store the frequency map, where $N$ is the number of elements in `nums`.
"""

from collections import Counter

class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        counts = Counter(nums)
        return sum(num for num, count in counts.items() if count == 1)