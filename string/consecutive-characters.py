# Consecutive Characters
# Platform: LeetCode
# Difficulty: Easy
# Topics: String

"""
This solution uses a single-pass linear scan to track the streak of consecutive identical characters by comparing each character to the previous one, resetting the current streak to one when a mismatch occurs, and updating the maximum length found so far. The time complexity is $O(n)$ because it iterates through the string of length $n$ once, and the space complexity is $O(1)$ as it only uses a few variables for tracking state.
"""

class Solution:
    def maxPower(self, s: str) -> int:
        max_len = 0
        curr_len = 0
        prev = ""
        for char in s:
            if char == prev:
                curr_len += 1
            else:
                curr_len = 1
                prev = char
            if curr_len > max_len:
                max_len = curr_len
        return max_len