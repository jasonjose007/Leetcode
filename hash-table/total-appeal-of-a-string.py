# Total Appeal of A String
# Platform: LeetCode
# Difficulty: Hard
# Topics: Hash Table, String, Dynamic Programming

"""
This solution calculates the total appeal by iterating through each character and counting how many substrings include that character for the first time. For each character at index `i`, its contribution to the total appeal is determined by multiplying the number of valid starting positions (`i - prev`) by the number of valid ending positions (`n - i`). The algorithm runs in **$O(n)$ time** and **$O(1)$ space** (bounded by the alphabet size), where $n$ is the length of the string.
"""

class Solution:
    def appealSum(self, s: str) -> int:
        ans = 0
        last = {}
        n = len(s)
        for i, char in enumerate(s):
            prev = last.get(char, -1)
            ans += (i - prev) * (n - i)
            last[char] = i
        return ans