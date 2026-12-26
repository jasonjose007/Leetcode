# First Bad Version
# Platform: LeetCode
# Difficulty: Easy
# Topics: Binary Search, Interactive

"""
This solution uses the **binary search** algorithm to efficiently find the first bad version by repeatedly dividing the search range in half. When a version is bad, the search narrows to the left half (including the current version), and when it is good, the search narrows to the right half. The algorithm runs in **$O(\log n)$ time** and **$O(1)$ space**.
"""

class Solution:
    def firstBadVersion(self, n: int) -> int:
        left, right = 1, n
        while left < right:
            mid = left + (right - left) // 2
            if isBadVersion(mid):
                right = mid
            else:
                left = mid + 1
        return left