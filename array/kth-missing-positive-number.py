# Kth Missing Positive Number
# Platform: LeetCode
# Difficulty: Easy
# Topics: Array, Binary Search

"""
This solution uses **binary search** to find the first index where the number of missing positive integers (calculated as `arr[mid] - (mid + 1)`) is greater than or equal to `k`. By narrowing down the search space, it efficiently pinpoints the correct position, after which the result is computed in $O(\log n)$ time and $O(1)$ space.
"""

class Solution:
    def findKthPositive(self, arr: list[int], k: int) -> int:
        left, right = 0, len(arr) - 1
        while left <= right:
            mid = (left + right) // 2
            missing = arr[mid] - (mid + 1)
            if missing < k:
                left = mid + 1
            else:
                right = mid - 1
        return left + k