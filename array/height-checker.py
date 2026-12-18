# Height Checker
# Platform: LeetCode
# Difficulty: Easy
# Topics: Array, Sorting, Counting Sort, Bubble Sort

"""
This solution determines the number of indices where students are out of order by creating a sorted copy of the `heights` array and comparing it element-by-element with the original. It has a time complexity of $O(N \log N)$ due to the sorting step and a space complexity of $O(N)$ to store the sorted array.
"""

class Solution:
    def heightChecker(self, heights: list[int]) -> int:
        expected = sorted(heights)
        return sum(h != e for h, e in zip(heights, expected))