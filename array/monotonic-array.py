# Monotonic Array
# Platform: LeetCode
# Difficulty: Easy
# Topics: Array

"""
This solution iterates through the array once, maintaining two boolean flags (`increasing` and `decreasing`) to track whether the sequence can still be sorted in either direction. As it compares adjacent elements, it invalidates the respective flag if a violation of monotonicity is found, ultimately returning `True` if at least one flag remains valid. The algorithm runs in **$O(N)$ time** and **$O(1)$ space**, where $N$ is the length of the input array.
"""

class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        increasing = decreasing = True
        for i in range(len(nums) - 1):
            if nums[i] > nums[i + 1]:
                increasing = False
            if nums[i] < nums[i + 1]:
                decreasing = False
        return increasing or decreasing