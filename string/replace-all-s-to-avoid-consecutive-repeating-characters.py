# Replace All ?'s to Avoid Consecutive Repeating Characters
# Platform: LeetCode
# Difficulty: Easy
# Topics: String

"""
This algorithm converts the string into a list and iterates through it, replacing each `?` with the first available lowercase letter (`'a'`, `'b'`, or `'c'`) that does not match its immediate left or right neighbor. Since it scans the string of length $n$ once and checks at most 3 candidate characters for each `?`, the time complexity is $O(n)$. The space complexity is $O(n)$ to store the mutable list of characters for the output string.
"""

class Solution:
    def modifyString(self, s: str) -> str:
        res = list(s)
        n = len(res)
        for i in range(n):
            if res[i] == '?':
                for c in 'abc':
                    prev_char = res[i - 1] if i > 0 else ''
                    next_char = res[i + 1] if i < n - 1 else ''
                    if c != prev_char and c != next_char:
                        res[i] = c
                        break
        return "".join(res)