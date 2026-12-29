# Delete Operation for Two Strings
# Platform: LeetCode
# Difficulty: Medium
# Topics: String, Dynamic Programming, Longest Common Subsequence

"""
This solution uses a bottom-up dynamic programming approach to find the minimum number of deletions required to make two strings identical, which is equivalent to finding their Longest Common Subsequence (LCS). The algorithm populates a 2D grid where each cell `dp[i][j]` represents the minimum deletions needed for prefixes of length `i` and `j`, incrementing the deletion count when characters mismatch and carrying over the optimal cost when they match. The time and space complexity are both $O(m \times n)$, where $m$ and $n$ are the lengths of the two strings.
"""

class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        
        for i in range(m + 1):
            dp[i][0] = i
        for j in range(n + 1):
            dp[0][j] = j
            
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if word1[i - 1] == word2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]
                else:
                    dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1])
                    
        return dp[m][n]