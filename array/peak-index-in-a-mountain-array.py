# Peak Index in a Mountain Array
# Platform: LeetCode
# Difficulty: Medium
# Topics: Array, Binary Search, Ternary Search

"""
This solution uses a **binary search** algorithm by maintaining two pointers, `left` and `right`, to repeatedly narrow down the search range based on whether the middle element is on the ascending or descending slope of the mountain. If the element at `mid` is smaller than its neighbor (`arr[mid] < arr[mid + 1]`), the peak must be to the right, so `left` is updated to `mid + 1`; otherwise, the peak is at `mid` or to the left, so `right` is updated to `mid`. The algorithm achieves an optimal **$O(\log n)$ time complexity** and an **$O(1)$ space complexity**.
"""

class Solution:
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        left, right = 0, len(arr) - 1
        while left < right:
            mid = (left + right) // 2
            if arr[mid] < arr[mid + 1]:
                left = mid + 1
            else:
                right = mid
        return left