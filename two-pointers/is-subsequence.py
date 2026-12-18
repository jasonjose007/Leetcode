# Is Subsequence
# Platform: LeetCode
# Difficulty: Easy
# Topics: Two Pointers, String, Dynamic Programming

"""
This solution uses a **two-pointer greedy approach** via Python's built-in `iter()` and `all()` functions to check if string `s` appears as a subsequence of string `t`. The iterator `it` consumes characters of `t` one by one, ensuring that `all()` only returns `true` if the characters of `s` appear in `t` in the exact relative order. The time complexity is **$O(N)$** (where $N$ is the length of `t`), and the space complexity is **$O(1)$** because it uses an iterator without storing additional data structures.
"""

class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        it = iter(t)
        return all(c in it for c in s)