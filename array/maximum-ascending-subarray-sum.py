# Maximum Ascending Subarray Sum
# Platform: LeetCode
# Difficulty: Easy
# Topics: Array

"""
This solution uses a single-pass greedy approach to iterate through the array, maintaining a running sum of the current strictly increasing subarray. If the current element is greater than the previous one, it adds to the `current_sum`; otherwise, it resets `current_sum` to the current element, continuously updating `max_sum` along the way. The algorithm operates in $O(n)$ time complexity and $O(1)$ space complexity, where $n$ is the number of elements in the input list.
"""

class Solution:
    def maxAscendingSum(self, nums: list[int]) -> int:
        max_sum = current_sum = nums[0]
        for i in range(1, len(nums)):
            if nums[i] > nums[i - 1]:
                current_sum += nums[i]
            else:
                current_sum = nums[i]
            if current_sum > max_sum:
                max_sum = current_sum
        return max_sum