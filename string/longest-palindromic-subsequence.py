# Longest Palindromic Subsequence
# Platform: LeetCode
# Difficulty: Medium
# Topics: String, Dynamic Programming

"""
This solution uses dynamic programming with space optimization to find the length of the longest palindromic subsequence. It iterates backwards through the string, maintaining a 1D array where each entry `dp[j]` represents the length of the palindromic subsequence from index `i` to `j`, using a temporary variable `prev` to track diagonal values from the previous state. The time complexity is $O(n^2)$ and the space complexity is $O(n)$, where $n$ is the length of the string.
"""

class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        n = len(s)
        dp = [1] * n
        for i in range(n - 2, -1, -1):
            prev = 0
            for j in range(i + 1, n):
                temp = dp[j]
                if s[i] == s[j]:
                    dp[j] = 2 + prev if j - i > 1 else 2
                else:
                    dp[j] = max(dp[j], dp[j - 1])
                prev = temp
        return dp[n - 1]