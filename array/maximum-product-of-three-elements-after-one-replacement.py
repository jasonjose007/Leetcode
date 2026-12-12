# Maximum Product of Three Elements After One Replacement
# Platform: LeetCode
# Difficulty: Medium
# Topics: Array, Math, Greedy, Sorting

"""
This algorithm scans `nums` in a single pass to find the two elements with the largest absolute values (`m1` and `m2`), because any third element can be replaced with `+100000` or `-100000` to match the sign of their product and maximize the result. It then returns `m1 * m2 * 100000` directly without needing to track the signs of the original numbers. The time complexity is $O(n)$ for the single iteration over `nums`, and the space complexity is $O(1)$ since only a few scalar variables are stored.
"""

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        m1 = m2 = 0
        for x in nums:
            ax = abs(x)
            if ax >= m1:
                m2 = m1
                m1 = ax
            elif ax > m2:
                m2 = ax
        return m1 * m2 * 100000