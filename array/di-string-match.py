# DI String Match
# Platform: LeetCode
# Difficulty: Easy
# Topics: Array, Two Pointers, String, Greedy

"""
This solution uses a greedy two-pointer approach, maintaining a range `[low, high]` initialized from `0` to `N`. As it iterates through the string, it appends the `low` pointer and increments it when encountering 'I' (since the next number must be larger), and appends the `high` pointer and decrements it when encountering 'D' (since the next number must be smaller). The algorithm operates with an optimal **$O(N)$ time complexity** and **$O(N)$ space complexity**, where $N$ is the length of the string `s`.
"""

class Solution:
    def diStringMatch(self, s: str) -> list[int]:
        low, high = 0, len(s)
        res = []
        for char in s:
            if char == 'I':
                res.append(low)
                low += 1
            else:
                res.append(high)
                high -= 1
        res.append(low)
        return res